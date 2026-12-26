package com.wizardtable.app;

import android.content.Intent;
import android.content.pm.PackageInfo;
import android.net.Uri;
import android.os.Build;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Checks GitHub for a newer version of the app and, if there is one, opens the download in the
 * browser. The user then taps the downloaded file to install it, so the app itself never needs
 * the permission to install apps.
 *
 * Every app has its own release, which only changes when that app changes. Its title ends with the version ("Vampire Racing for Android 1.57").
 * Progress goes to the page as window.VGUpdate.on({state, ...}).
 */
class Updater {

    private static final String RELEASE_API =
            "https://api.github.com/repos/petroneltuluc-vampir/VampireGames/releases/tags/" + BuildConfig.APK;
    static final String APK_URL =
            "https://github.com/petroneltuluc-vampir/VampireGames/releases/download/" + BuildConfig.APK + "/" + BuildConfig.APK + ".apk";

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

    /** Looks for a newer version; opens its download when there is one, or always when force is true. */
    void update(boolean force) {
        if (busy) return;
        busy = true;
        new Thread(() -> {
            try {
                report("checking", null);
                int current = versionCode();
                int latest = -1;
                try {
                    JSONObject rel = new JSONObject(readText(RELEASE_API));
                    Matcher m = Pattern.compile("(\\d+)\\.(\\d+)\\s*$").matcher(rel.optString("name", ""));
                    if (m.find()) latest = Integer.parseInt(m.group(2));
                } catch (java.net.UnknownHostException | java.net.ConnectException | java.net.SocketTimeoutException e) {
                    throw e;
                } catch (Exception e) {
                    // GitHub's API can refuse when asked too often; the download link itself still works.
                }
                if (!force && latest > 0 && latest <= current) {
                    report("latest", new JSONObject().put("version", "1." + current));
                    return;
                }
                act.runOnUiThread(() -> {
                    try {
                        act.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(APK_URL)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
                    } catch (Exception e) {
                        report("error", errorInfo("No browser found to download the update."));
                    }
                });
                report("opened", new JSONObject().put("version", latest > 0 ? "1." + latest : ""));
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

    private static String readText(String url) throws Exception {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setConnectTimeout(15000);
        c.setReadTimeout(20000);
        c.setRequestProperty("User-Agent", "VampireGames-app");
        c.setRequestProperty("Accept", "application/vnd.github+json");
        if (c.getResponseCode() >= 400) throw new Exception("server answered " + c.getResponseCode());
        try (InputStream in = c.getInputStream()) {
            ByteArrayOutputStream b = new ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) > 0) b.write(buf, 0, n);
            return b.toString("UTF-8");
        }
    }
}
