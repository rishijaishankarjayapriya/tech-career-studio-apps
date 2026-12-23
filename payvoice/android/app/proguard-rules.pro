# PayVoice native: keep JS bridge + notification listener entry points.
-keepclassmembers class * {
    @android.webkit.JavascriptInterface <methods>;
}
-keep class com.rishijaishankarjayapriya.payvoice.MainActivity { *; }
-keep class com.rishijaishankarjayapriya.payvoice.PaymentNotificationListener { *; }
