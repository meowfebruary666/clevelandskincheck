package app.skincheck.tracker;

import android.app.Activity;
import android.os.Bundle;
import android.view.WindowInsets;
import android.view.View;
import android.webkit.*;
import android.widget.FrameLayout;
import java.io.*;

public final class MainActivity extends Activity {
    private WebView view;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(0xff252527);
        if (android.os.Build.VERSION.SDK_INT >= 35) {
            root.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
                @Override public WindowInsets onApplyWindowInsets(View v, WindowInsets insets) {
                    android.graphics.Insets edges = insets.getInsets(
                        WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
                    v.setPadding(edges.left, edges.top, edges.right, edges.bottom);
                    return insets;
                }
            });
        }
        view = new WebView(this);
        root.addView(view);
        setContentView(root);
        view.setBackgroundColor(0xff252527);
        WebSettings settings = view.getSettings();
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        CookieManager.getInstance().setAcceptCookie(false);
        view.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView w, WebResourceRequest request) {
                return true;
            }
        });
        try (InputStream input = getAssets().open("index.html");
             ByteArrayOutputStream data = new ByteArrayOutputStream()) {
            byte[] buffer = new byte[16384];
            int n;
            while ((n = input.read(buffer)) != -1) data.write(buffer, 0, n);
            view.loadDataWithBaseURL("https://appassets.androidplatform.net/",
                data.toString("UTF-8"), "text/html", "UTF-8", null);
        } catch (IOException error) {
            finish();
        }
    }

    @Override public void onDestroy() {
        ((FrameLayout)view.getParent()).removeView(view);
        view.destroy();
        super.onDestroy();
    }
}
