package com.rishijaishankarjayapriya.payvoice

/** Parses UPI/bank payment-received notifications. Pure logic, on-device only. */
object PaymentParser {
    val KNOWN_PACKAGES = setOf(
        "com.google.android.apps.nbu.paisa.user", // Google Pay
        "com.phonepe.app",                        // PhonePe
        "net.one97.paytm",                        // Paytm
        "in.famapp", "com.famapp",                // FamPay
        "in.org.npci.upiapp",                     // BHIM
        "com.amazon.mShop.android.shopping",      // Amazon Pay
        "in.amazon.mShop.android.shopping",
        "com.whatsapp",                           // WhatsApp Pay notifications
        "com.sbi.lotusintouch", "com.sbi.SBIFreedomPlus",
        "com.csam.icici.bank.imobile", "com.icicibank.imobile",
        "com.hdfcbank.mobilebanking", "com.axis.mobile",
        "com.kotak811mobilebankingapp.instantsavingsupiscanandpay",
        "com.bankofbaroda.mconnect", "com.pnb.pnbone",
        "com.canarabank.mobility", "com.unionbank.ecommerce.mobilebanking"
    )

    private val EXCLUDE = listOf(
        "sent", "debited", "you paid", "payment successful to", "paid to",
        "failed", "declined", "unsuccessful", "request", "collect",
        "pending", "otp", "will be credited",
        "cashback", "offer", "reward", "scratch"
    )
    private val RECEIVED = listOf(
        "received", "credited", "paid you", "sent you", "added to your",
        "deposited", "money received", "payment received", "refund"
    )
    private val AMOUNT = Regex(
        "(?:\u20B9|Rs\\.?|INR)\\s*([0-9][0-9,]*(?:\\.[0-9]{1,2})?)",
        RegexOption.IGNORE_CASE)
    private val AMOUNT_WORD = Regex(
        "([0-9][0-9,]*(?:\\.[0-9]{1,2})?)\\s*(?:rupees|rs\\.?|inr)",
        RegexOption.IGNORE_CASE)

    /** Returns received amount, or null if not a payment-received notification. */
    fun parseAmount(packageName: String, title: String, text: String): Double? {
        val all = "$title $text".trim()
        if (all.isEmpty()) return null
        val lower = all.lowercase()
        val known = packageName in KNOWN_PACKAGES
        if (!known && !lower.contains("upi") && !lower.contains("credited")) return null
        if (EXCLUDE.any { lower.contains(it) } &&
            !lower.contains("paid you") && !lower.contains("sent you")) return null
        if (RECEIVED.none { lower.contains(it) }) return null
        val m = AMOUNT.find(all) ?: AMOUNT_WORD.find(all) ?: return null
        val value = m.groupValues[1].replace(",", "").toDoubleOrNull() ?: return null
        return if (value > 0) value else null
    }
}
