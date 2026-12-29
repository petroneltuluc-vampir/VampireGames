package com.wizardtable.app;

import android.app.Activity;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.content.res.Configuration;
import android.graphics.Bitmap;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/**
 * Shows the game full screen and runs the small game server on this phone,
 * so friends on this phone's hotspot can join from their browser without internet.
 */
public class MainActivity extends Activity {

    private LocalServer server;
    private WebView web;
    private Updater updater;

    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);

        server = new LocalServer(BuildConfig.PORT, path -> getAssets().open("www/" + path));
        try {
            server.begin();
        } catch (Exception ignored) {
            // The page then says it cannot reach the game server.
        }

        // The chat of a card table makes itself small above the keyboard, so the page has to know how much room is left.
        if ("VampireCards".equals(BuildConfig.APK)) getWindow().setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE);

        web = new WebView(this);
        applyBarColors();
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true); // saved tables, your name, sound setting
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        updater = new Updater(this);
        web.addJavascriptInterface(new AppBridge(), "VGApp"); // only our own pages load in this view
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override
            public void onPageStarted(WebView view, String url, Bitmap favicon) {
                keepScreenOn(false); // until the new page asks for it
                turnSideways("VampireRacing".equals(BuildConfig.APK)); // Vampire Racing is always played with the phone on its side
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                if ("127.0.0.1".equals(u.getHost())) return false; // the game itself
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, u)); // other links open in the browser
                } catch (Exception ignored) {
                }
                return true;
            }
        });
        setContentView(web);
        if (saved != null) web.restoreState(saved);
        else web.loadUrl(home(getIntent()));
    }

    /** The start page; with saved games from the first app when that one has opened us. The page asks before it takes them. */
    private static String home(Intent i) {
        String u = "http://127.0.0.1:" + BuildConfig.PORT + "/index.html";
        Uri d = i != null && Intent.ACTION_VIEW.equals(i.getAction()) ? i.getData() : null;
        String take = d != null && "take".equals(d.getHost()) ? d.getQueryParameter("d") : null;
        return take == null ? u : u + "?t=" + System.currentTimeMillis() + "#take=" + Uri.encode(take);
    }

    @Override
    protected void onNewIntent(Intent i) {
        super.onNewIntent(i);
        if (web != null && Intent.ACTION_VIEW.equals(i.getAction())) web.loadUrl(home(i));
    }

    /** The screen goes dark as the phone's own settings say, except while somebody plays: then the page keeps it on. */
    private void keepScreenOn(boolean on) {
        if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }

    /** On its side, or both ways as the phone's own rotation setting says. A card table asks for its side while it is open. */
    private void turnSideways(boolean on) {
        setRequestedOrientation(on ? ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE : ActivityInfo.SCREEN_ORIENTATION_FULL_USER);
    }

    /** Status bar, navigation bar and page background in the same light or dark colour as theme.css. */
    private void applyBarColors() {
        boolean phoneNight = Build.VERSION.SDK_INT >= 29
                && (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
        // What the pages last showed (the light/dark button on the main page); the phone's setting before that.
        boolean night = getPreferences(MODE_PRIVATE).getBoolean("dark", phoneNight);
        int bg = Color.parseColor(night ? "#131314" : "#f0f1f3");
        boolean darkNavIcons = Build.VERSION.SDK_INT >= 26; // before that, navigation icons are always white
        getWindow().setStatusBarColor(bg);
        getWindow().setNavigationBarColor(night || darkNavIcons ? bg : Color.BLACK);
        int flags = 0;
        if (!night) {
            flags |= View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
            if (darkNavIcons) flags |= View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
        }
        getWindow().getDecorView().setSystemUiVisibility(flags);
        web.setBackgroundColor(bg);
    }

    @Override
    public void onConfigurationChanged(Configuration c) {
        super.onConfigurationChanged(c);
        if (web != null) applyBarColors();
    }

    /** What the pages can ask the app (window.VGApp). */
    class AppBridge {
        @JavascriptInterface
        public String version() {
            return "1." + updater.versionCode();
        }

        /** theme.js reports whether the pages are dark, so the bars match. */
        @JavascriptInterface
        public void setDark(boolean dark) {
            runOnUiThread(() -> {
                getPreferences(MODE_PRIVATE).edit().putBoolean("dark", dark).apply();
                if (web != null) applyBarColors();
            });
        }

        @JavascriptInterface
        public void screen(boolean on) {
            runOnUiThread(() -> keepScreenOn(on));
        }

        /** land.js: the card table opens (on its side) or closes. */
        @JavascriptInterface
        public void turn(boolean sideways) {
            if ("VampireCards".equals(BuildConfig.APK)) runOnUiThread(() -> turnSideways(sideways));
        }

        @JavascriptInterface
        public void update(boolean force) {
            updater.update(force);
        }
    }

    /** Runs a bit of JavaScript in the page. */
    void toPage(String js) {
        runOnUiThread(() -> {
            if (web != null) web.evaluateJavascript(js, null);
        });
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        if (web != null) web.saveState(out);
    }

    /** The page may use Back itself: at a card table a swipe from the edge goes to the other screen, not away from the table. */
    @Override
    public void onBackPressed() {
        if (web == null) {
            super.onBackPressed();
            return;
        }
        web.evaluateJavascript("!!(window.VGBack && VGBack())", used -> {
            if ("true".equals(used) || web == null) return;
            if (web.canGoBack()) web.goBack();
            else super.onBackPressed();
        });
    }

    @Override
    protected void onDestroy() {
        if (server != null) server.stop();
        if (web != null) web.destroy();
        super.onDestroy();
    }
}
