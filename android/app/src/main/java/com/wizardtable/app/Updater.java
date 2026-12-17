package com.wizardtable.app;

import android.app.PendingIntent;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.content.pm.PackageInstaller;
import android.os.Build;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Updates the app to the newest APK on the GitHub release "android".
 *
 * The release title ends with the version ("Vampire Games for Android 1.57"). If that is newer
 * than this app, the APK is downloaded straight into an Android install session, and Android
 * then asks the user to confirm the update. The update is signed with the same key, so saved
 * tables and scores stay.
 *
 * Progress goes to the page as window.VGUpdate.on({state, ...}).
 */
class Updater {

    static final String ACTION_INSTALL_RESULT = "com.wizardtable.app.INSTALL_RESULT";
    private static final String RELEASE_API =
            "https://api.github.com/repos/petroneltuluc-vampir/VampireGames/releases/tags/android";
    private static final String APK_URL =
            "https://github.com/petroneltuluc-vampir/VampireGames/releases/download/android/VampireGames.apk";

    private final MainActivity act;
    private volatile boolean busy;

    Updater(MainActivity act) {
        this.act = act;
    }

    int versionCode() {
        try {
            PackageInfo p = act.getPackageManager().getPackageInfo(act.getPackageName(), 0);
            return Build.VERSION.SDK_INT >= 28 ? (int) p.getLongVersionCode() : p.versionCode;
        } catch (Exception e) {
            return 0;
        }
    }

    /** Checks for a newer version; installs it when there is one, or always when force is true. */
    void update(boolean force) {
        if (busy) return;
        busy = true;
        new Thread(() -> {
            try {
                report("checking", null);
                int current = versionCode();
                int latest = -1;
                String url = APK_URL;
                long size = -1;
                try {
                    JSONObject rel = new JSONObject(readText(RELEASE_API));
                    Matcher m = Pattern.compile("(\\d+)\\.(\\d+)\\s*$").matcher(rel.optString("name", ""));
                    if (m.find()) latest = Integer.parseInt(m.group(2));
                    JSONArray assets = rel.optJSONArray("assets");
                    if (assets != null && assets.length() > 0) {
                        url = assets.getJSONObject(0).optString("browser_download_url", url);
                        size = assets.getJSONObject(0).optLong("size", -1);
                    }
                } catch (Exception e) {
                    // GitHub's API can refuse when asked too often; the APK link itself still works.
                }
                if (!force && latest > 0 && latest <= current) {
                    report("latest", new JSONObject().put("version", "1." + current));
                    return;
                }
                install(url, size, latest > 0 ? "1." + latest : "");
            } catch (Exception e) {
                String msg = e instanceof java.net.UnknownHostException || e instanceof java.net.ConnectException
                        || e instanceof java.net.SocketTimeoutException
                        ? "No internet connection. Connect to the internet and try again."
                        : "The update did not work: " + e.getMessage();
                report("error", errorInfo(msg));
            } finally {
                busy = false;
            }
        }).start();
    }

    private void install(String url, long size, String version) throws Exception {
        PackageInstaller pi = act.getPackageManager().getPackageInstaller();
        PackageInstaller.SessionParams sp = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
        sp.setAppPackageName(act.getPackageName());
        if (size > 0) sp.setSize(size);
        int id = pi.createSession(sp);
        PackageInstaller.Session s = pi.openSession(id);
        try {
            HttpURLConnection c = open(url);
            long total = c.getContentLengthLong();
            if (total <= 0) total = size;
            try (InputStream in = c.getInputStream(); OutputStream out = s.openWrite("VampireGames.apk", 0, total > 0 ? total : -1)) {
                byte[] buf = new byte[64 * 1024];
                long done = 0;
                int lastPct = -1, n;
                while ((n = in.read(buf)) > 0) {
                    out.write(buf, 0, n);
                    done += n;
                    int pct = total > 0 ? (int) (done * 100 / total) : -1;
                    if (pct != lastPct) {
                        lastPct = pct;
                        report("downloading", new JSONObject().put("pct", pct).put("version", version));
                    }
                }
                s.fsync(out);
            }
            report("installing", new JSONObject().put("version", version));
            Intent i = new Intent(act, MainActivity.class).setAction(ACTION_INSTALL_RESULT)
                    .addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
            int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0);
            PendingIntent done = PendingIntent.getActivity(act, 7, i, flags);
            s.commit(done.getIntentSender());
            s.close();
        } catch (Exception e) {
            s.abandon();
            throw e;
        }
    }

    /** Android's answer to the install session (delivered to MainActivity.onNewIntent). */
    void onInstallResult(Intent intent) {
        int status = intent.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
        if (status == PackageInstaller.STATUS_PENDING_USER_ACTION) {
            Intent confirm = intent.getParcelableExtra(Intent.EXTRA_INTENT);
            if (confirm != null) {
                confirm.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                act.startActivity(confirm);
            }
            return;
        }
        if (status == PackageInstaller.STATUS_SUCCESS) { report("done", null); return; }
        if (status == PackageInstaller.STATUS_FAILURE_ABORTED) { report("cancelled", null); return; }
        String msg = intent.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE);
        report("error", errorInfo("Android did not install the update" + (msg != null ? ": " + msg : ".")));
    }

    private static JSONObject errorInfo(String msg) {
        try { return new JSONObject().put("msg", msg); } catch (Exception e) { return new JSONObject(); }
    }

    private void report(String state, JSONObject extra) {
        try {
            JSONObject o = extra != null ? extra : new JSONObject();
            o.put("state", state);
            act.toPage("window.VGUpdate && window.VGUpdate.on(" + o + ")");
        } catch (Exception ignored) {
        }
    }

    private static HttpURLConnection open(String url) throws Exception {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setInstanceFollowRedirects(true);
        c.setConnectTimeout(15000);
        c.setReadTimeout(30000);
        c.setRequestProperty("User-Agent", "VampireGames-app");
        c.setRequestProperty("Accept", "application/vnd.github+json, application/octet-stream, */*");
        int code = c.getResponseCode();
        if (code >= 400) throw new Exception("server answered " + code);
        return c;
    }

    private static String readText(String url) throws Exception {
        HttpURLConnection c = open(url);
        try (InputStream in = c.getInputStream()) {
            ByteArrayOutputStream b = new ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) b.write(buf, 0, n);
            return b.toString("UTF-8");
        }
    }
}
