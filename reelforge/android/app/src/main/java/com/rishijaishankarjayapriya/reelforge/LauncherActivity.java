package com.rishijaishankarjayapriya.reelforge;

import android.net.Uri;
import android.os.Bundle;

/** Trusted Web Activity launcher for ReelForge. Opens https://rishijaishankarjayapriya.github.io/tech-career-studio/reelforge/ fullscreen in Chrome
 * once Digital Asset Links verification passes (/.well-known/assetlinks.json). */
public class LauncherActivity extends com.google.androidbrowserhelper.trusted.LauncherActivity {
    @Override protected Uri getLaunchingUrl() {
        Uri uri = super.getLaunchingUrl();
        return uri == null ? Uri.parse("https://rishijaishankarjayapriya.github.io/tech-career-studio/reelforge/") : uri;
    }
    @Override protected void onCreate(Bundle savedInstanceState) { super.onCreate(savedInstanceState); }
}
