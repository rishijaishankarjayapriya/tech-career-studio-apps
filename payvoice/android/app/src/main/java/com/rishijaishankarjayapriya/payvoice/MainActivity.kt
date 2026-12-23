package com.rishijaishankarjayapriya.payvoice

import android.app.Activity
import android.content.Context
import android.content.Intent
import android.graphics.Color
import android.os.Bundle
import android.provider.Settings
import android.text.InputType
import android.view.Gravity
import android.view.ViewGroup
import android.webkit.JavascriptInterface
import android.webkit.WebChromeClient
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.Spinner
import android.widget.TextView
import android.widget.Toast
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * PayVoice native soundbox shell.
 * Automatic announce: NotificationListenerService hears UPI/bank payment
 * notifications on this phone and speaks the amount. QR/poster/history UI
 * loads the PayVoice web app in a WebView; settings sync via JS bridge.
 */
class MainActivity : Activity() {
    private lateinit var statusView: TextView
    private lateinit var lastView: TextView
    private lateinit var shopInput: EditText
    private lateinit var upiInput: EditText
    private lateinit var langSpinner: Spinner
    private lateinit var repeatSpinner: Spinner
    private lateinit var amountInput: EditText
    private lateinit var webView: WebView

    private val prefs get() = getSharedPreferences(Prefs.NAME, Context.MODE_PRIVATE)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val dark = Color.parseColor("#022c22")
        val green = Color.parseColor("#34d399")
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(dark)
            setPadding(48, 56, 48, 48)
        }
        fun label(text: String, size: Float, color: Int = Color.WHITE, bold: Boolean = false) =
            TextView(this).apply {
                this.text = text; textSize = size; setTextColor(color)
                if (bold) setTypeface(typeface, android.graphics.Typeface.BOLD)
                setPadding(0, 18, 0, 8)
            }
        fun input(hint: String, value: String, type: Int = InputType.TYPE_CLASS_TEXT) =
            EditText(this).apply {
                this.hint = hint; setText(value); inputType = type
                setTextColor(Color.WHITE); setHintTextColor(Color.parseColor("#9ca3af"))
                setBackgroundColor(Color.parseColor("#064e3b")); setPadding(28, 24, 28, 24)
            }
        fun button(text: String, bg: Int = green, fg: Int = Color.parseColor("#022c22")) =
            Button(this).apply {
                this.text = text; setBackgroundColor(bg); setTextColor(fg)
                textSize = 17f; setPadding(24, 28, 24, 28)
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
                ).apply { topMargin = 20 }
            }

        root.addView(label("PayVoice", 34f, green, true))
        root.addView(label("UPI Soundbox — automatic payment sound", 16f,
            Color.parseColor("#a7f3d0")))
        statusView = label("", 17f, Color.WHITE, true); root.addView(statusView)
        lastView = label("", 15f, Color.parseColor("#d1fae5")); root.addView(lastView)

        val enableBtn = button("Enable automatic sound (notification access)")
        enableBtn.setOnClickListener {
            saveSettings()
            Toast.makeText(this,
                "Turn ON PayVoice in notification access. Processed on this phone only.",
                Toast.LENGTH_LONG).show()
            try { startActivity(Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS)) }
            catch (e: Exception) { startActivity(Intent(Settings.ACTION_SETTINGS)) }
        }
        root.addView(enableBtn)
        root.addView(label(
            "How automatic sound works: customer scans your QR and pays. " +
            "When Google Pay / PhonePe / Paytm / FamPay / your bank app shows the " +
            "'payment received' notification on THIS phone, PayVoice announces the " +
            "amount aloud automatically. Notifications are read on-device only, " +
            "never sent anywhere. Keep payment notifications ON in your UPI/bank app.",
            14f, Color.parseColor("#d1fae5")))

        root.addView(label("Shop name", 15f, green, true))
        shopInput = input("e.g. Rishi Stores", prefs.getString(Prefs.SHOP, "") ?: "")
        root.addView(shopInput)
        root.addView(label("Your UPI ID", 15f, green, true))
        upiInput = input("e.g. 9047070597@fam", prefs.getString(Prefs.UPI, "") ?: "")
        root.addView(upiInput)

        root.addView(label("Announcement language (English default)", 15f, green, true))
        langSpinner = Spinner(this)
        langSpinner.adapter = ArrayAdapter(this, android.R.layout.simple_spinner_dropdown_item,
            Announcer.LANGUAGES.map { it.name })
        langSpinner.setBackgroundColor(Color.parseColor("#064e3b"))
        val savedLang = Announcer.langByCode(prefs.getString(Prefs.LANG, "en-IN"))
        langSpinner.setSelection(Announcer.LANGUAGES.indexOf(savedLang))
        root.addView(langSpinner)

        root.addView(label("Repeat announcement", 15f, green, true))
        repeatSpinner = Spinner(this)
        repeatSpinner.adapter = ArrayAdapter(this, android.R.layout.simple_spinner_dropdown_item,
            listOf("1 time", "2 times", "3 times"))
        repeatSpinner.setBackgroundColor(Color.parseColor("#064e3b"))
        repeatSpinner.setSelection((prefs.getInt(Prefs.REPEAT, 2) - 1).coerceIn(0, 2))
        root.addView(repeatSpinner)

        val saveBtn = button("Save settings")
        saveBtn.setOnClickListener { saveSettings(); refreshStatus()
            Toast.makeText(this, "Saved", Toast.LENGTH_SHORT).show() }
        root.addView(saveBtn)

        val testBtn = button("Test sound — announce 500 rupees")
        testBtn.setOnClickListener { saveSettings()
            Announcer.announce(this, 500.0, prefs.getInt(Prefs.REPEAT, 2)) }
        root.addView(testBtn)

        root.addView(label("Manual announce (fallback)", 15f, green, true))
        amountInput = input("Amount received", "",
            InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL)
        root.addView(amountInput)
        val manualBtn = button("Announce this amount")
        manualBtn.setOnClickListener {
            saveSettings()
            val amt = amountInput.text.toString().toDoubleOrNull()
            if (amt == null || amt <= 0) {
                Toast.makeText(this, "Enter a valid amount", Toast.LENGTH_SHORT).show()
            } else Announcer.announce(this, amt, prefs.getInt(Prefs.REPEAT, 2))
        }
        root.addView(manualBtn)

        root.addView(label("QR, poster and history", 15f, green, true))
        webView = WebView(this).apply {
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 1600)
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            webViewClient = WebViewClient()
            webChromeClient = WebChromeClient()
            addJavascriptInterface(Bridge(), "PayVoiceNative")
            loadUrl("https://rishijaishankarjayapriya.github.io/tech-career-studio/payvoice/")
        }
        root.addView(webView)
        root.addView(label("© 2026 Tech Career Studio. Product of Tech Career Studio.",
            13f, Color.parseColor("#9ca3af")).apply { gravity = Gravity.CENTER })

        setContentView(ScrollView(this).apply {
            setBackgroundColor(dark); addView(root)
        })
        refreshStatus()
    }

    override fun onResume() { super.onResume(); refreshStatus() }

    private fun saveSettings() {
        val lang = Announcer.LANGUAGES[langSpinner.selectedItemPosition.coerceIn(0, 47)]
        prefs.edit()
            .putString(Prefs.SHOP, shopInput.text.toString().trim())
            .putString(Prefs.UPI, upiInput.text.toString().trim())
            .putString(Prefs.LANG, lang.code)
            .putInt(Prefs.REPEAT, repeatSpinner.selectedItemPosition + 1)
            .apply()
    }

    private fun notificationAccessOn(): Boolean {
        val enabled = Settings.Secure.getString(contentResolver,
            "enabled_notification_listeners") ?: return false
        return enabled.contains(packageName)
    }

    private fun refreshStatus() {
        if (!::statusView.isInitialized) return
        statusView.text = if (notificationAccessOn())
            "● Automatic sound ON — listening for payments"
        else "○ Automatic sound OFF — tap Enable above"
        val last = prefs.getString(Prefs.LAST_PAYMENT, "") ?: ""
        lastView.text = if (last.isBlank()) "No automatic payment heard yet."
        else {
            val parts = last.split("|")
            val time = parts.getOrNull(0)?.toLongOrNull()
            val amt = parts.getOrNull(1) ?: ""
            val whenText = if (time != null)
                SimpleDateFormat("dd MMM, hh:mm a", Locale.ENGLISH).format(Date(time)) else ""
            "Last payment heard: ₹$amt · $whenText"
        }
    }

    inner class Bridge {
        @JavascriptInterface
        fun setSettings(shop: String, upi: String, langCode: String) {
            runOnUiThread {
                prefs.edit().putString(Prefs.SHOP, shop).putString(Prefs.UPI, upi)
                    .putString(Prefs.LANG, Announcer.langByCode(langCode).code).apply()
                shopInput.setText(shop); upiInput.setText(upi)
                langSpinner.setSelection(
                    Announcer.LANGUAGES.indexOf(Announcer.langByCode(langCode)))
            }
        }
        @JavascriptInterface
        fun getSettings(): String =
            (prefs.getString(Prefs.SHOP, "") ?: "") + "|" +
            (prefs.getString(Prefs.UPI, "") ?: "") + "|" +
            (prefs.getString(Prefs.LANG, "en-IN") ?: "en-IN")
        @JavascriptInterface
        fun announce(amount: Double) {
            Announcer.announce(this@MainActivity, amount, prefs.getInt(Prefs.REPEAT, 2))
        }
        @JavascriptInterface
        fun isAutomaticOn(): Boolean = notificationAccessOn()
    }
}
