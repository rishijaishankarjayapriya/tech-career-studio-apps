package com.rishijaishankarjayapriya.payvoice

import android.content.Context
import android.media.AudioAttributes
import android.media.AudioManager
import android.media.ToneGenerator
import android.os.Build
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import android.speech.tts.TextToSpeech
import java.util.Locale

data class Lang(val code: String, val name: String, val template: String)

/** Loud on-device voice announcement. No data leaves the phone. */
object Announcer {
    val LANGUAGES: List<Lang> = listOf(
        Lang("en-IN","English","Received {amount} rupees"),
        Lang("hi-IN","Hindi","{amount} rupaye prapt hue"),
        Lang("ta-IN","Tamil","{amount} rubaai petrukkollappattadhu"),
        Lang("te-IN","Telugu","{amount} rupaayalu andinavi"),
        Lang("kn-IN","Kannada","{amount} rupaayi sweekarisalaagide"),
        Lang("ml-IN","Malayalam","{amount} roopa labhichu"),
        Lang("mr-IN","Marathi","{amount} rupaye milale"),
        Lang("bn-IN","Bengali","{amount} taka pawa geche"),
        Lang("gu-IN","Gujarati","{amount} rupiya malya"),
        Lang("pa-IN","Punjabi","{amount} rupaye mile"),
        Lang("or-IN","Odia","{amount} tanka milila"),
        Lang("as-IN","Assamese","{amount} toka powa gol"),
        Lang("ur-IN","Urdu","{amount} rupay wasool hue"),
        Lang("es-ES","Spanish","Recibidas {amount} rupias"),
        Lang("fr-FR","French","Reçu {amount} roupies"),
        Lang("de-DE","German","{amount} Rupien erhalten"),
        Lang("pt-PT","Portuguese","Recebidas {amount} rúpias"),
        Lang("ru-RU","Russian","Polucheno {amount} rupiy"),
        Lang("ja-JP","Japanese","{amount} rupii wo uketorimashita"),
        Lang("ko-KR","Korean","{amount} rupi reul badatseumnida"),
        Lang("zh-CN","Chinese","Shou dao {amount} lubi"),
        Lang("ar-SA","Arabic","Tamma istilam {amount} rubiya"),
        Lang("id-ID","Indonesian","Diterima {amount} rupee"),
        Lang("ms-MY","Malay","Diterima {amount} rupee"),
        Lang("th-TH","Thai","Dai rap {amount} rupee"),
        Lang("vi-VN","Vietnamese","Da nhan {amount} rupee"),
        Lang("tr-TR","Turkish","{amount} rupi alindi"),
        Lang("it-IT","Italian","Ricevute {amount} rupie"),
        Lang("nl-NL","Dutch","{amount} roepies ontvangen"),
        Lang("pl-PL","Polish","Otrzymano {amount} rupii"),
        Lang("uk-UA","Ukrainian","Otrymano {amount} rupiy"),
        Lang("fa-IR","Persian","{amount} rupiye daryaft shod"),
        Lang("sw-KE","Swahili","Imepokelewa rupia {amount}"),
        Lang("fil-PH","Filipino","Natanggap ang {amount} rupees"),
        Lang("si-LK","Sinhala","{amount} rupiyal labuna"),
        Lang("ne-NP","Nepali","{amount} rupaiya prapta bhayo"),
        Lang("my-MM","Burmese","{amount} rupee ya shi par pyi"),
        Lang("km-KH","Khmer","Ban tor tuol {amount} rupee"),
        Lang("lo-LA","Lao","Dai hap {amount} rupee"),
        Lang("he-IL","Hebrew","Hitkabel {amount} rupi"),
        Lang("el-GR","Greek","Elifthikan {amount} roupies"),
        Lang("cs-CZ","Czech","Prijato {amount} rupii"),
        Lang("ro-RO","Romanian","S-au primit {amount} rupii"),
        Lang("hu-HU","Hungarian","{amount} rupia erkezett"),
        Lang("sv-SE","Swedish","{amount} rupier mottagna"),
        Lang("nb-NO","Norwegian","{amount} rupier mottatt"),
        Lang("da-DK","Danish","{amount} rupier modtaget"),
        Lang("fi-FI","Finnish","Vastaanotettu {amount} rupiaa")
    )

    private var tts: TextToSpeech? = null
    private var ready = false
    private var pending: Triple<Context, Double, Int>? = null

    fun langByCode(code: String?): Lang =
        LANGUAGES.firstOrNull { it.code == code } ?: LANGUAGES[0]

    @Synchronized
    fun announce(context: Context, amount: Double, repeat: Int) {
        val app = context.applicationContext
        if (tts == null) {
            tts = TextToSpeech(app) { status ->
                ready = status == TextToSpeech.SUCCESS
                val p = pending; pending = null
                if (ready && p != null) speak(p.first, p.second, p.third)
            }
            pending = Triple(app, amount, repeat)
            return
        }
        if (!ready) { pending = Triple(app, amount, repeat); return }
        speak(app, amount, repeat)
    }

    private fun speak(context: Context, amount: Double, repeat: Int) {
        val prefs = context.getSharedPreferences(Prefs.NAME, Context.MODE_PRIVATE)
        val lang = langByCode(prefs.getString(Prefs.LANG, "en-IN"))
        val amountText = if (amount == amount.toLong().toDouble()) amount.toLong().toString()
            else String.format(Locale.US, "%.2f", amount)
        val phrase = lang.template.replace("{amount}", amountText)
        // Soundbox must be heard across the shop: raise media volume to max.
        try {
            val am = context.getSystemService(Context.AUDIO_SERVICE) as AudioManager
            am.setStreamVolume(AudioManager.STREAM_MUSIC,
                am.getStreamMaxVolume(AudioManager.STREAM_MUSIC), 0)
        } catch (e: Exception) { /* volume is best-effort */ }
        try {
            val tone = ToneGenerator(AudioManager.STREAM_MUSIC, 100)
            tone.startTone(ToneGenerator.TONE_PROP_ACK, 220)
        } catch (e: Exception) { }
        vibrate(context)
        val engine = tts ?: return
        val locale = Locale.forLanguageTag(lang.code)
        val result = engine.setLanguage(locale)
        if (result == TextToSpeech.LANG_MISSING_DATA || result == TextToSpeech.LANG_NOT_SUPPORTED) {
            engine.language = Locale("en", "IN")
        }
        engine.setSpeechRate(0.95f)
        engine.setPitch(1.0f)
        val attrs = AudioAttributes.Builder()
            .setUsage(AudioAttributes.USAGE_MEDIA)
            .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
            .build()
        engine.setAudioAttributes(attrs)
        val times = repeat.coerceIn(1, 3)
        for (i in 0 until times) {
            val mode = if (i == 0) TextToSpeech.QUEUE_FLUSH else TextToSpeech.QUEUE_ADD
            engine.speak(phrase, mode, null, "payvoice-$i-${System.currentTimeMillis()}")
            if (i < times - 1) engine.playSilentUtterance(450, TextToSpeech.QUEUE_ADD, "payvoice-gap-$i")
        }
    }

    private fun vibrate(context: Context) {
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                val vm = context.getSystemService(Context.VIBRATOR_MANAGER_SERVICE) as VibratorManager
                vm.defaultVibrator.vibrate(
                    VibrationEffect.createOneShot(180, VibrationEffect.DEFAULT_AMPLITUDE))
            } else {
                @Suppress("DEPRECATION")
                val v = context.getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                    v.vibrate(VibrationEffect.createOneShot(180, VibrationEffect.DEFAULT_AMPLITUDE))
                } else {
                    @Suppress("DEPRECATION") v.vibrate(180)
                }
            }
        } catch (e: Exception) { }
    }
}
