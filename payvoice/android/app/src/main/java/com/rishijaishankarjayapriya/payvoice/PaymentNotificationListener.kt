package com.rishijaishankarjayapriya.payvoice

import android.app.Notification
import android.content.Context
import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification

/**
 * Automatic sound: when a UPI/bank app posts a payment-received notification
 * on this phone, announce the amount aloud. Processed on-device only;
 * notification text is never stored except amount/time/app in local history,
 * and never sent anywhere.
 */
class PaymentNotificationListener : NotificationListenerService() {
    override fun onNotificationPosted(sbn: StatusBarNotification?) {
        if (sbn == null || sbn.packageName == packageName) return
        val extras = sbn.notification?.extras ?: return
        val title = extras.getCharSequence(Notification.EXTRA_TITLE)?.toString() ?: ""
        val text = listOf(
            extras.getCharSequence(Notification.EXTRA_BIG_TEXT),
            extras.getCharSequence(Notification.EXTRA_TEXT),
            extras.getCharSequence(Notification.EXTRA_SUB_TEXT)
        ).firstOrNull { !it.isNullOrBlank() }?.toString() ?: ""
        val amount = PaymentParser.parseAmount(sbn.packageName, title, text) ?: return

        val prefs = getSharedPreferences(Prefs.NAME, Context.MODE_PRIVATE)
        val key = "${sbn.packageName}|$amount|${(title + text).hashCode()}"
        val now = System.currentTimeMillis()
        if (prefs.getString(Prefs.LAST_KEY, "") == key &&
            now - prefs.getLong(Prefs.LAST_TIME, 0L) < 60_000L) return // dedupe 60s

        val history = (prefs.getString(Prefs.HISTORY, "") ?: "")
            .split("\n").filter { it.isNotBlank() }.toMutableList()
        history.add(0, "$now|$amount|${sbn.packageName}")
        prefs.edit()
            .putString(Prefs.LAST_KEY, key)
            .putLong(Prefs.LAST_TIME, now)
            .putString(Prefs.LAST_PAYMENT, "$now|$amount|${sbn.packageName}")
            .putString(Prefs.HISTORY, history.take(50).joinToString("\n"))
            .apply()

        Announcer.announce(this, amount, prefs.getInt(Prefs.REPEAT, 2))
    }
}
