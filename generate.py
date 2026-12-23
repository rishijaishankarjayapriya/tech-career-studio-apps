#!/usr/bin/env python3
"""Generate Play Store closed-testing prep for 21 Tech Career Studio apps.
Preparation only: no upload, no push, no secrets. Re-run safe (idempotent).
Pattern mirrors Neon Wars AR TWA (androidbrowserhelper 2.6.2, AGP 8.13.0,
minSdk 23, target/compile 36, one ANDROID_KEYSTORE_PASSWORD secret).
"""
import json, os, shutil, textwrap
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
TCS = f"{HOME}/workspace/tech-career-studio"
OUT = f"{HOME}/workspace/mate-play"
HOST = "rishijaishankarjayapriya.github.io"
BASE = f"https://{HOST}/tech-career-studio"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# slug, name, title<=30, short<=80, category, dark, accent, initials, tagline, features, audience, pricing
APPS = [
 ("hirespark","HireSpark","HireSpark: Resume & Jobs","Resume, ATS score, mock interview & job tracker.","Business","#07182e","#22d3ee","HS","Resume. ATS. Interview. Job.","Resume builder with live preview and print/PDF; ATS keyword score against a job description; role-based mock interview with timer; job application tracker; HR email draft generator.","18+","Trial Rs.10.xx/1 day, Pilot Rs.299, Popular Rs.499, Pro Rs.999"),
 ("studynest","StudyNest","StudyNest: Notes to Quiz","Notes to summary, flashcards, quiz & Pomodoro study timer.","Education","#3b2f1e","#f59e0b","SN","Notes in. Quiz out.","Paste notes to get summary, flashcards, auto MCQ quiz and important questions; Pomodoro timer; syllabus tracker with progress.","13+","Trial Rs.10.xx/1 day, Pilot Rs.99/mo, Popular Rs.299/6mo, Pro Rs.499/yr"),
 ("reelforge","ReelForge","ReelForge: Poster & Reels","Shop poster, reel script, caption & content calendar.","Business","#2a0a3a","#fb7185","RF","Poster. Reel. Caption. Done.","Poster studio with PNG download; Reel script generator; caption and hashtag generator; 7-day content calendar for small businesses.","18+","Trial Rs.10.xx/1 day, Pilot Rs.149/mo, Popular Rs.299/mo, Pro Rs.799/3mo"),
 ("cutstudio","CutStudio","CutStudio: Video Editor","Trim, filters, text, captions & export video on your phone.","Video Players & Editors","#0a0f0a","#a3e635","CS","Edit video on your phone.","In-browser video editor: trim, speed, filters, text overlay, 9:16/1:1/16:9 frames, caption lines with SRT download, WebM export. Files never leave the device.","18+","Trial Rs.10.xx/1 day, Pilot Rs.199/mo, Popular Rs.399/mo, Pro Rs.999 lifetime"),
 ("tokencare","TokenCare","TokenCare: Clinic Queue","Clinic token queue, appointments, patient register & billing.","Medical","#06302b","#2dd4bf","TC","Token. Appointment. Bill.","Token queue with call-next; appointments; patient register search; billing with print; WhatsApp reminder links; day summary. No medical advice.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("cropwise","CropWise","CropWise: Farm Helper","Crop calendar, fertilizer calculator, mandi & farm ledger.","Business","#1c2b12","#84cc16","CW","Farming made easy.","Crop calendar by sowing date; fertilizer quantity calculator; mandi price table (demo until live feed); farm expense/income ledger; Salem weather.","18+","Free trial for now, paid plans coming soon"),
 ("cashbook","CashBook","CashBook: Expense Tracker","Expense tracker, EMI, savings goals & lending ledger.","Finance","#052e22","#fbbf24","CB","Control spending. Grow savings.","Income/expense tracker with monthly chart; EMI calculator; savings goals; lent/borrowed ledger; smart budget tips; CSV export.","18+","Trial Rs.10.xx/1 day, Pilot Rs.49/mo, Popular Rs.99/mo, Pro Rs.199/mo"),
 ("homefix","HomeFix","HomeFix: Home Services","Book plumber, electrician, AC & home services in Salem.","House & Home","#172554","#fb923c","HF","Home services, easy booking.","Salem home services with price estimator, booking with ID, WhatsApp booking link, my bookings. Demo partner profiles until real onboarding.","18+","Customer booking free; partner Trial Rs.10.xx, Pilot Rs.199/mo, Popular Rs.499/mo, Pro Rs.999/mo"),
 ("glowbook","GlowBook","GlowBook: Salon Booking","Salon appointments, packages, memberships & billing.","Beauty","#2b1220","#f9a8d4","GB","Appointment. Package. Bill.","Appointment slots, services/packages, stylist selection, customer register, membership discounts, billing with print, WhatsApp reminders.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("dinebill","DineBill","DineBill: Restaurant POS","Table orders, kitchen queue, GST billing for restaurants.","Business","#330d0d","#f59e0b","DB","Table. Order. Kitchen. Bill.","Table grid, menu categories, per-table orders, kitchen queue status, GST billing with print, day sales summary, QR menu.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("classbook","ClassBook","ClassBook: Fees & Class","Students, attendance, fees, homework & parent updates.","Education","#1e1b4b","#facc15","CL","Class. Fees. Attendance.","Student register, daily attendance, fees collection and due list with receipt, homework/notice board, parent WhatsApp updates.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("gymtrack","GymTrack","GymTrack: Gym Manager","Members, expiry, check-in, workout plans & fee dues.","Health & Fitness","#111111","#d9f99d","GT","Member. Workout. Fees.","Member register with expiry, daily check-in, workout plan generator, BMI/calorie calculator, fee due list, WhatsApp reminders.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("rentnest","RentNest","RentNest: Rent & Sale","Rent/sale listings, site visits, leads, EMI & receipts.","House & Home","#1e293b","#d4af37","RN","Find your next home.","Property listings with Salem area filters, site-visit booking, lead CRM with WhatsApp links, EMI calculator, rent receipt generator. Demo listings labelled.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("voyageplan","VoyagePlan","VoyagePlan: Trip Planner","Day-wise trip plan, budget, cab/hotel enquiry & checklist.","Travel & Local","#082f49","#38bdf8","VP","Trip plan ready.","Day-wise itinerary templates for popular trips, budget estimator, cab/hotel WhatsApp enquiry, packing checklist, expense tracker.","18+","Trial Rs.10.xx/1 day, Pilot Rs.299/mo, Popular Rs.599/mo, Pro Rs.999/mo"),
 ("medistock","MediStock","MediStock: Pharmacy Stock","Medicine stock, expiry alerts, billing & refill reminders.","Medical","#042f2e","#5eead4","MS","Stock. Expiry. Bill.","Medicine stock search, expiry and low-stock alerts, billing with prescription confirmation, refill WhatsApp reminders, supplier list. No medical advice.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo"),
 ("wedplan","WedPlan","WedPlan: Wedding Planner","Wedding budget, vendors, guest list & invitation maker.","Lifestyle","#3f1d2e","#fda4af","WP","Wedding planning, stress-free.","Budget planner by category, vendor checklist, guest list, invitation card maker with print, wedding countdown.","18+","Trial Rs.10.xx/1 day, Pilot Rs.499, Popular Rs.999, Pro Rs.1,999"),
 ("turfbook","TurfBook","TurfBook: Turf Booking","Book football & box cricket turfs, slots & cost splitter.","Sports","#052e16","#a3e635","TB","Every turf in one app.","All turfs in one app: search/filter, hourly slot booking with advance, team cost splitter, opponent/need-players finder, tournament enquiry, owner add-turf and day summary. Demo partners labelled.","18+","Players book free in pilot; owner Trial Rs.10.xx, Pilot Rs.499/mo, Popular Rs.999/mo, Pro Rs.1,499/mo + booking commission"),
 ("payvoice","PayVoice","PayVoice: UPI Soundbox","UPI soundbox voice announcements in 48 languages.","Business","#022c22","#34d399","PV","Hear every payment aloud.","Shop UPI ID setup, dynamic amount QR and static poster, loud voice announcement in 48 languages (English default), payment history and daily total, counter mode. Automatic announce: native Android notification listener hears UPI/bank payment-received notifications on the same phone and speaks the amount (on-device only).","18+","Free trial for now, paid plans coming soon"),
 ("towerstack","TowerStack","TowerStack: Stacking Game","Stack blocks perfectly, build the tallest tower, beat score.","Casual","#1e1b4b","#818cf8","TS","Stack it. Build it tall.","Tower stacking game: time your tap, slice the overhang, perfect drops grow the block back, combo streaks, best score saved on device. Guest play, no ads.","13+","Free guest play in closed testing; optional plans Trial Rs.10.xx, Pilot/Popular/Pro as shown in app"),
 ("neonsnake","NeonSnake","NeonSnake: Snake Arena","Neon snake arena: eat, grow long, survive the arena.","Arcade","#030712","#22d3ee","NS","Neon snake. Arena survival.","Neon snake arena game: smooth controls, grow by eating, avoid walls and rivals, speed boost, best score saved on device. Guest play, no ads.","13+","Free guest play in closed testing; optional plans Trial Rs.10.xx, Pilot/Popular/Pro as shown in app"),
 ("balldrop","BallDrop","BallDrop: Tower Game","Rotate the tower, drop the ball, avoid danger zones.","Casual","#2e1065","#f472b6","BD","Rotate. Drop. Score.","Ball-drop tower game: rotate the tower, fall through gaps, smash platforms on streaks, avoid danger zones, levels and best score on device. Guest play, no ads.","13+","Free guest play in closed testing; optional plans Trial Rs.10.xx, Pilot/Popular/Pro as shown in app"),
]
GAMES = {"towerstack","neonsnake","balldrop"}

def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def font(sz,bold=True): return ImageFont.truetype(FONT_B if bold else FONT_R, sz)
def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,"w",encoding="utf-8") as f: f.write(content)

def icon_img(app, size=512):
    slug,name,_,_,_,dark,accent,ini,tag,*_ = app
    img = Image.new("RGB",(size,size),hx(dark)); d=ImageDraw.Draw(img)
    # gradient-ish diagonal bands + ring + initials
    for i in range(size):
        t=i/size; col=tuple(int(hx(dark)[j]*(1-t*.35)+hx(accent)[j]*(t*.35)) for j in range(3))
        d.line([(0,i),(size,i)],fill=col)
    m=int(size*.14); d.ellipse([m,m,size-m,size-m],outline=hx(accent),width=max(4,size//64))
    f=font(int(size*.34)); bb=d.textbbox((0,0),ini,font=f)
    d.text(((size-(bb[2]-bb[0]))/2-bb[0],(size-(bb[3]-bb[1]))/2-bb[1]),ini,font=f,fill=(255,255,255))
    d.ellipse([size*.72,size*.18,size*.80,size*.26],fill=hx(accent))
    return img

def feature_img(app):
    slug,name,title,short,cat,dark,accent,ini,tag,*_ = app
    img=Image.new("RGB",(1024,500),hx(dark)); d=ImageDraw.Draw(img)
    for i in range(500):
        t=i/500; col=tuple(int(hx(dark)[j]*(1-t*.4)+hx(accent)[j]*(t*.4)) for j in range(3))
        d.line([(0,i),(1024,i)],fill=col)
    ic=icon_img(app,300); img.paste(ic,(60,100))
    d.text((400,120),name,font=font(64),fill=(255,255,255))
    d.text((402,205),tag,font=font(36,False),fill=hx(accent))
    d.text((402,285),"Product of Tech Career Studio",font=font(30,False),fill=(255,255,255))
    d.text((402,335),"Product of Tech Career Studio  •  Worldwide",font=font(28,False),fill=(230,230,230))
    return img

def shot_img(app, n):
    slug,name,title,short,cat,dark,accent,ini,tag,feats,*_ = app
    img=Image.new("RGB",(1080,1920),hx(dark)); d=ImageDraw.Draw(img)
    for i in range(1920):
        t=i/1920; col=tuple(int(hx(dark)[j]*(1-t*.35)+hx(accent)[j]*(t*.35)) for j in range(3))
        d.line([(0,i),(1080,i)],fill=col)
    ic=icon_img(app,360); img.paste(ic,(360,180))
    def center(y,text,f,fill=(255,255,255)):
        bb=d.textbbox((0,0),text,font=f); d.text(((1080-(bb[2]-bb[0]))/2,y),text,font=f,fill=fill)
    center(620,name,font(84)); center(730,tag,font(44,False),hx(accent))
    lines = textwrap.wrap(short,26) if n==1 else textwrap.wrap(feats,30)[:6]
    y=900
    for ln in lines: center(y,ln,font(42,False)); y+=62
    d.rounded_rectangle([240,1620,840,1760],radius=70,fill=hx(accent))
    center(1658,"Open App" if n==1 else "Try Demo",font(52),(10,10,10))
    center(1810,"Product of Tech Career Studio",font(34,False))
    return img

PRIVACY = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} Privacy Policy | Tech Career Studio</title>
<style>body{{font-family:system-ui,sans-serif;background:{dark};color:#f8fafc;margin:0;padding:32px 18px;line-height:1.65}}
main{{max-width:760px;margin:auto;background:rgba(255,255,255,.06);border:1px solid {accent};border-radius:20px;padding:28px}}
h1{{color:{accent}}}a{{color:{accent}}}footer{{opacity:.85;margin-top:28px}}</style></head><body><main>
<h1>{name} — Privacy Policy</h1><p>Last updated: 23 December 2026. {name} is a Product of Tech Career Studio, Salem, Tamil Nadu, India.</p>
<h2>Data stored on your device</h2><p>App records you create (entries, bookings, scores and settings) are stored locally on your device/browser. We do not sell your data. Clearing app/browser data deletes local records.</p>
<h2>Account and payment data</h2><p>If you create an account, your name, email and phone are used for sign-in and support. If you buy a plan, your email and payment UTR are used only to verify the exact amount + UTR match and unlock access. Never share payment screenshots as proof; verification is by amount and UTR only.</p>
<h2>Sharing</h2><p>We do not sell personal data and the app contains no ads and no advertising ID. WhatsApp links you tap open WhatsApp with a prefilled message you choose to send.</p>
<h2>Account deletion</h2><p>To delete your account and associated support records, email <a href="mailto:techcareerstudio.salem@gmail.com">techcareerstudio.salem@gmail.com</a> from your registered email. Local on-device data can be cleared anytime from your device settings.</p>
<h2>Contact</h2><p><a href="mailto:techcareerstudio.salem@gmail.com">techcareerstudio.salem@gmail.com</a></p>
<footer>© 2026 Tech Career Studio. Product of Tech Career Studio.</footer></main></body></html>
"""

LISTING = """# {name} — Play Store listing (closed testing prep)

- Package: `com.rishijaishankarjayapriya.{slug}`
- Version: 1 (1.0.0), minSdk 23, target/compile SDK 36
- Web app (TWA start URL): {url}
- Privacy policy: {url}privacy.html
- Category: {cat}
- Countries: Worldwide, all countries EXCEPT South Korea (177 targeted; South Korea excluded — do not add). FamPay UPI payment works in India; global users use guest/demo.
- Track: Closed testing - Alpha, tester list: **Rishu closed testers**
- Contact email: techcareerstudio.salem@gmail.com
- Assets: icon-512.png, feature-graphic.png (1024x500), screenshot-1.png, screenshot-2.png (1080x1920).
  Screenshots/feature graphic are generated PROMO mockups — replace with real device captures before production.

## Title (<=30 chars)
{title}

## Short description (<=80 chars)
{short}

## Full description
{name} by Tech Career Studio — {tag}

{feats}

Made for users worldwide. FamPay UPI checkout works in India; global users can continue as guest/demo. Sign in with email/password (no OTP) or continue as guest{guest}. Pricing: {pricing}. Payment is verified by exact amount + UTR match before access unlocks; screenshots are never accepted as proof.

Honest limits: this is a working on-device app/demo. Records are stored locally on your device (no cloud sync yet), demo/sample entries are labelled in the app, and real partner/backend features are pilot steps. No fake users, ratings or income claims.

© 2026 Tech Career Studio. Product of Tech Career Studio.

## Release notes (1.0.0)
First closed-testing release of {name}: {short}

## Declarations checklist
- Ads: No ads. Advertising ID: not used.
- Sign-in: {signin}
- Account deletion: users email techcareerstudio.salem@gmail.com from registered email; local data clearable on device. (Add Play account-deletion URL = privacy page anchor before production if required.)
- Target audience: {audience}
- Content rating questionnaire: no violence/sexual/gambling content{rating_extra}; user-generated local entries only; shares location: no; digital purchases: yes (plans shown in app).
- Data safety: collects email + phone (account/support) and purchase/UTR info (payment verification), encrypted in transit via HTTPS/mail, not sold, deletion on request. App activity/records stored locally on device only. No location, contacts, photos or files collected by us{files_note}.
- Government/financial/health declarations: not a government app; no loans/investment advice; no medical advice/diagnosis.
- Trader status: applies (paid plans) — same developer account as existing apps.
- Play automatic protection: if upload rejects minSdk 23, turn OFF automatic protection / installer check for this app (Neon Wars decision) instead of raising minSdk.
- PLAY BILLING RISK: in-app digital unlocks via FamPay UPI bypass Play Billing — closed-testing risk accepted for now; decide Play Billing vs web-only UPI before production. Do NOT declare "no in-app purchases" while the UPI buy flow is visible.
"""

def _fg_xml(accent):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!-- Text-only vector launcher foreground (no PNG needed in CI). Product of Tech Career Studio. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:strokeColor="{accent}" android:strokeWidth="5"
        android:fillColor="#00000000"
        android:pathData="M54,16 a38,38 0 1,0 0.01,0 Z" />
    <path android:fillColor="{accent}"
        android:pathData="M54,30 L60.5,47 L78,47.5 L64,58 L69,75 L54,65.5 L39,75 L44,58 L30,47.5 L47.5,47 Z" />
    <path android:fillColor="#ffffff"
        android:pathData="M54,46 a8,8 0 1,0 0.01,0 Z" />
</vector>
"""

def _icon_xml(dark, accent, round_=False):
    bg = (f'<path android:fillColor="{dark}" android:pathData="M54,2 a52,52 0 1,0 0.01,0 Z" />' if round_
          else f'<path android:fillColor="{dark}" android:pathData="M0,0h108v108h-108z" />')
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!-- Text-only vector launcher icon, works minSdk 23+. Product of Tech Career Studio. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    {bg}
    <path android:strokeColor="{accent}" android:strokeWidth="5"
        android:fillColor="#00000000"
        android:pathData="M54,16 a38,38 0 1,0 0.01,0 Z" />
    <path android:fillColor="{accent}"
        android:pathData="M54,30 L60.5,47 L78,47.5 L64,58 L69,75 L54,65.5 L39,75 L44,58 L30,47.5 L47.5,47 Z" />
    <path android:fillColor="#ffffff"
        android:pathData="M54,46 a8,8 0 1,0 0.01,0 Z" />
</vector>
"""

def _splash_xml(dark):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!-- Text-only splash (layer-list + vector), no PNG needed in CI. -->
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <solid android:color="{dark}" />
        </shape>
    </item>
    <item android:drawable="@drawable/ic_launcher_foreground"
        android:width="192dp" android:height="192dp"
        android:gravity="center" />
</layer-list>
"""

_ADAPT_XML = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
"""

def text_icon_resources(root, dark, accent):
    """Launcher/splash as TEXT resources only: the GitHub repo is a UTF-8
    snapshot, PNG mipmaps never reach CI (AAPT: mipmap/ic_launcher not found).
    Manifest points at @drawable/ic_launcher (vector, minSdk 23-safe);
    adaptive-icon XML is included for API 26+ launchers."""
    res = f"{root}/app/src/main/res"
    w(f"{res}/drawable/ic_launcher.xml", _icon_xml(dark, accent))
    w(f"{res}/drawable/ic_launcher_round.xml", _icon_xml(dark, accent, True))
    w(f"{res}/drawable/ic_launcher_foreground.xml", _fg_xml(accent))
    w(f"{res}/drawable/splash.xml", _splash_xml(dark))
    w(f"{res}/mipmap-anydpi-v26/ic_launcher.xml", _ADAPT_XML)
    w(f"{res}/mipmap-anydpi-v26/ic_launcher_round.xml", _ADAPT_XML)


def android_project(app):
    slug,name,title,short,cat,dark,accent,ini,tag,feats,aud,pricing = app
    pkg=f"com.rishijaishankarjayapriya.{slug}"; url=f"{BASE}/{slug}/"
    root=f"{OUT}/{slug}/android"
    w(f"{root}/build.gradle","// Top-level build file. Versions mirror Neon Wars AR / other Tech Career Studio apps.\nbuildscript {\n    repositories { google(); mavenCentral() }\n    dependencies { classpath 'com.android.tools.build:gradle:8.13.0' }\n}\nallprojects { repositories { google(); mavenCentral() } }\ntask clean(type: Delete) { delete rootProject.buildDir }\n")
    w(f"{root}/settings.gradle","include ':app'\n")
    w(f"{root}/gradle.properties","org.gradle.jvmargs=-Xmx2048m\nandroid.useAndroidX=true\nandroid.nonTransitiveRClass=true\n")
    w(f"{root}/app/proguard-rules.pro","# TWA launcher only; keep library entry points.\n-keep class com.google.androidbrowserhelper.** { *; }\n")
    appgradle=f'''apply plugin: 'com.android.application'

// {name} — Trusted Web Activity wrapping {url}
android {{
    namespace "{pkg}"
    compileSdk 36
    defaultConfig {{
        applicationId "{pkg}"
        minSdk 23
        targetSdk 36
        versionCode 1
        versionName "1.0.0"
    }}
    buildTypes {{
        release {{
            minifyEnabled true
            shrinkResources true
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }}
    }}
    compileOptions {{
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }}
    lint {{ checkReleaseBuilds false }}
}}

dependencies {{
    implementation 'com.google.androidbrowserhelper:androidbrowserhelper:2.6.2'
}}

// Release signing: CI secret / local env only. Never commit a keystore or passwords.
// Env: ANDROID_KEYSTORE_PATH, ANDROID_KEYSTORE_PASSWORD, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD
def releaseStoreFile = System.getenv("ANDROID_KEYSTORE_PATH")
def releaseStorePassword = System.getenv("ANDROID_KEYSTORE_PASSWORD")
def releaseKeyAlias = System.getenv("ANDROID_KEY_ALIAS")
def releaseKeyPassword = System.getenv("ANDROID_KEY_PASSWORD")
def hasReleaseSigning = releaseStoreFile && releaseStorePassword && releaseKeyAlias && releaseKeyPassword

android {{
    signingConfigs {{
        if (hasReleaseSigning) {{
            release {{
                storeFile file(releaseStoreFile)
                storePassword releaseStorePassword
                keyAlias releaseKeyAlias
                keyPassword releaseKeyPassword
            }}
        }}
    }}
    buildTypes {{
        release {{
            if (hasReleaseSigning) {{ signingConfig signingConfigs.release }}
        }}
    }}
}}

gradle.taskGraph.whenReady {{ graph ->
    if (!hasReleaseSigning && graph.allTasks.any {{ it.name in ['bundleRelease','assembleRelease'] }}) {{
        throw new GradleException('Release signing not configured: set ANDROID_KEYSTORE_* env/secrets (see android-release.yml)')
    }}
}}
'''
    w(f"{root}/app/build.gradle",appgradle)
    orient = "portrait"
    manifest=f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <application
        android:label="@string/app_name"
        android:icon="@drawable/ic_launcher"
        android:roundIcon="@drawable/ic_launcher_round"
        android:allowBackup="false"
        android:supportsRtl="true"
        android:theme="@style/AppTheme">
        <meta-data android:name="asset_statements" android:resource="@string/asset_statements" />
        <activity
            android:name=".LauncherActivity"
            android:exported="true"
            android:screenOrientation="{orient}"
            android:configChanges="orientation|screenSize|screenLayout|keyboardHidden|smallestScreenSize|density"
            android:launchMode="singleTask">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
            <intent-filter android:autoVerify="true">
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="https" android:host="{HOST}" android:pathPrefix="/tech-career-studio/{slug}" />
            </intent-filter>
            <meta-data android:name="android.support.customtabs.trusted.DEFAULT_URL" android:value="{url}" />
            <meta-data android:name="android.support.customtabs.trusted.STATUS_BAR_COLOR" android:resource="@color/statusBarColor" />
            <meta-data android:name="android.support.customtabs.trusted.NAVIGATION_BAR_COLOR" android:resource="@color/navigationBarColor" />
            <meta-data android:name="android.support.customtabs.trusted.SPLASH_IMAGE_DRAWABLE" android:resource="@drawable/splash" />
            <meta-data android:name="android.support.customtabs.trusted.SPLASH_SCREEN_BACKGROUND_COLOR" android:resource="@color/splashBackground" />
            <meta-data android:name="android.support.customtabs.trusted.SPLASH_SCREEN_FADE_OUT_DURATION" android:value="300" />
            <meta-data android:name="android.support.customtabs.trusted.FILE_PROVIDER_AUTHORITY" android:value="{pkg}.fileprovider" />
            <meta-data android:name="android.support.customtabs.trusted.FALLBACK_STRATEGY" android:value="customtabs" />
        </activity>
        <provider
            android:name="androidx.core.content.FileProvider"
            android:authorities="{pkg}.fileprovider"
            android:exported="false"
            android:grantUriPermissions="true">
            <meta-data android:name="android.support.FILE_PROVIDER_PATHS" android:resource="@xml/filepaths" />
        </provider>
    </application>
</manifest>
'''
    w(f"{root}/app/src/main/AndroidManifest.xml",manifest)
    java=f'''package {pkg};

import android.net.Uri;
import android.os.Bundle;

/** Trusted Web Activity launcher for {name}. Opens {url} fullscreen in Chrome
 * once Digital Asset Links verification passes (/.well-known/assetlinks.json). */
public class LauncherActivity extends com.google.androidbrowserhelper.trusted.LauncherActivity {{
    @Override protected Uri getLaunchingUrl() {{
        Uri uri = super.getLaunchingUrl();
        return uri == null ? Uri.parse("{url}") : uri;
    }}
    @Override protected void onCreate(Bundle savedInstanceState) {{ super.onCreate(savedInstanceState); }}
}}
'''
    w(f"{root}/app/src/main/java/com/rishijaishankarjayapriya/{slug}/LauncherActivity.java",java)
    w(f"{root}/app/src/main/res/values/strings.xml",f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">{name}</string>
    <string name="asset_statements">[{{"relation": ["delegate_permission/common.handle_all_urls"], "target": {{"namespace": "web", "site": "https://{HOST}"}}}}]</string>
</resources>
''')
    w(f"{root}/app/src/main/res/values/colors.xml",f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="statusBarColor">{dark}</color>
    <color name="navigationBarColor">{dark}</color>
    <color name="splashBackground">{dark}</color>
    <color name="ic_launcher_background">{dark}</color>
</resources>
''')
    w(f"{root}/app/src/main/res/values/styles.xml",f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="android:Theme.Material.NoActionBar">
        <item name="android:windowBackground">{dark}</item>
        <item name="android:statusBarColor">{dark}</item>
        <item name="android:navigationBarColor">{dark}</item>
    </style>
</resources>
''')
    w(f"{root}/app/src/main/res/xml/filepaths.xml",'<?xml version="1.0" encoding="utf-8"?>\n<paths><files-path name="files" path="." /></paths>\n')
    text_icon_resources(root, dark, accent)  # text-only; PNG icons are Play assets, not CI resources

def main():
    for app in APPS:
        slug,name,title,short,cat,dark,accent,ini,tag,feats,aud,pricing = app
        assert len(title)<=30,(slug,title,len(title)); assert len(short)<=80,(slug,short,len(short))
        url=f"{BASE}/{slug}/"; web=f"{TCS}/{slug}"; os.makedirs(web,exist_ok=True)
        if slug=="payvoice":
            pass  # payvoice is native Kotlin (notification listener); do not overwrite with TWA
        else:
            android_project(app)
        w(f"{web}/privacy.html",PRIVACY.format(name=name,dark=dark,accent=accent))
        manifest={"name":name,"short_name":name.replace(" AI",""),"start_url":url,"scope":url,
          "display":"standalone","orientation":"portrait","background_color":dark,"theme_color":dark,
          "icons":[{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]}
        w(f"{web}/manifest.webmanifest",json.dumps(manifest,indent=2)+"\n")
        icon_img(app).save(f"{web}/icon-512.png")
        idx=f"{web}/index.html"
        if os.path.exists(idx):
            html=open(idx,encoding="utf-8").read()
            if "manifest.webmanifest" not in html:
                inject='<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-512.png"><meta name="theme-color" content="'+dark+'">'
                html=html.replace("</head>",inject+"</head>",1) if "</head>" in html else inject+html
                open(idx,"w",encoding="utf-8").write(html)
        os.makedirs(f"{OUT}/{slug}",exist_ok=True)
        icon_img(app).save(f"{OUT}/{slug}/icon-512.png")
        feature_img(app).save(f"{OUT}/{slug}/feature-graphic.png")
        shot_img(app,1).save(f"{OUT}/{slug}/screenshot-1.png")
        shot_img(app,2).save(f"{OUT}/{slug}/screenshot-2.png")
        game = slug in GAMES
        w(f"{OUT}/{slug}/LISTING.md",LISTING.format(
            name=name,slug=slug,url=url,cat=cat,title=title,short=short,tag=tag,feats=feats,
            pricing=pricing,audience=aud,
            guest=" or play as guest" if game else " or try the guest demo",
            signin="email/password sign-in with guest play (no account needed to play)" if game else "email/password sign-in required for purchase; guest demo available",
            rating_extra="; cartoon game action only" if game else "",
            files_note="; user-selected video files stay on device" if slug=="cutstudio" else ""))
        print(slug,"ok",len(title),len(short))
    # matrix workflow (repo root = this prep folder contents)
    slugs="\n".join(f"          - {a[0]}" for a in APPS)
    workflow=f'''name: Android release AABs (TCS apps, 21 apps)

# ONE secret for all 21 apps: ANDROID_KEYSTORE_PASSWORD (12+ chars, new password,
# different from other apps, saved by Rishi in a password manager, never in chat).
# First manual run from main: the prepare-keystore job generates ONE upload
# keystore (alias tcs-upload, shared by all 21 apps), encrypts it with that
# password (AES-256-CBC/PBKDF2) and commits ONLY keystore/tcs-upload.keystore.enc.
# Later runs decrypt and reuse the same upload key. Never change/delete the
# secret after the first successful run or Play updates will be rejected.
# Repo layout assumed: this prep folder is the repo root, this file lives
# at .github/workflows/android-release.yml, apps at <slug>/android/.

on:
  workflow_dispatch:
    inputs:
      only_app:
        description: "Build only this slug (blank = all 21)"
        required: false
        type: string

permissions:
  contents: write

concurrency:
  group: tcs-android-release
  cancel-in-progress: false

env:
  KEY_ALIAS: tcs-upload
  KEYSTORE_ENC_PATH: keystore/tcs-upload.keystore.enc

jobs:
  prepare-keystore:
    name: Prepare shared upload keystore
    runs-on: ubuntu-latest
    outputs:
      sha256: ${{{{ steps.keystore.outputs.sha256 }}}}
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "21"
      - name: Generate once / decrypt upload keystore
        id: keystore
        env:
          ANDROID_KEYSTORE_PASSWORD: ${{{{ secrets.ANDROID_KEYSTORE_PASSWORD }}}}
        run: |
          set -euo pipefail
          if [ -z "${{ANDROID_KEYSTORE_PASSWORD:-}}" ]; then
            echo "::error::Missing secret ANDROID_KEYSTORE_PASSWORD. Add it: Settings > Secrets and variables > Actions. New 12+ char password, save it yourself."
            exit 1
          fi
          if [ "${{#ANDROID_KEYSTORE_PASSWORD}}" -lt 12 ]; then
            echo "::error::ANDROID_KEYSTORE_PASSWORD too short, use 12+ characters."
            exit 1
          fi
          KEYSTORE_PATH="$RUNNER_TEMP/tcs-upload.keystore"
          echo "generated=false" >> "$GITHUB_OUTPUT"
          if [ -f "$KEYSTORE_ENC_PATH" ]; then
            openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in "$KEYSTORE_ENC_PATH" -out "$KEYSTORE_PATH" -pass env:ANDROID_KEYSTORE_PASSWORD
          else
            keytool -genkeypair -v -keystore "$KEYSTORE_PATH" -alias "$KEY_ALIAS" -keyalg RSA -keysize 4096 -validity 10000 -storepass "$ANDROID_KEYSTORE_PASSWORD" -keypass "$ANDROID_KEYSTORE_PASSWORD" -dname "CN=Rishi Jaishankar Jayapriya, O=Tech Career Studio, L=Salem, ST=Tamil Nadu, C=IN"
            mkdir -p "$(dirname "$KEYSTORE_ENC_PATH")"
            openssl enc -aes-256-cbc -salt -pbkdf2 -iter 200000 -in "$KEYSTORE_PATH" -out "$KEYSTORE_ENC_PATH" -pass env:ANDROID_KEYSTORE_PASSWORD
            echo "generated=true" >> "$GITHUB_OUTPUT"
          fi
          SHA=$(keytool -list -v -keystore "$KEYSTORE_PATH" -alias "$KEY_ALIAS" -storepass "$ANDROID_KEYSTORE_PASSWORD" | grep -i "SHA256:" | head -1 | sed 's/.*SHA256: *//')
          echo "Upload-key SHA-256 (public, for assetlinks.json): $SHA"
          echo "sha256=$SHA" >> "$GITHUB_OUTPUT"
      - name: Commit encrypted keystore (first run only)
        if: steps.keystore.outputs.generated == 'true'
        run: |
          set -euo pipefail
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add "$KEYSTORE_ENC_PATH"
          git commit -m "Add encrypted TCS apps upload keystore [skip ci]"
          git push origin "HEAD:${{{{ github.ref_name }}}}"
      - uses: actions/upload-artifact@v4
        with:
          name: tcs-encrypted-keystore
          path: keystore/tcs-upload.keystore.enc
          if-no-files-found: error
          retention-days: 7

  build:
    name: Build ${{{{ matrix.slug }}}} AAB
    needs: prepare-keystore
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        slug:
{slugs}
    steps:
      - uses: actions/checkout@v4
      - name: Skip if only_app set and not matching
        id: gate
        run: |
          if [ -n "${{{{ inputs.only_app }}}}" ] && [ "${{{{ inputs.only_app }}}}" != "${{{{ matrix.slug }}}}" ]; then
            echo "skip=true" >> "$GITHUB_OUTPUT"
          else
            echo "skip=false" >> "$GITHUB_OUTPUT"
          fi
      - uses: actions/setup-java@v4
        if: steps.gate.outputs.skip == 'false'
        with:
          distribution: temurin
          java-version: "21"
      - name: Set up Android SDK (platform 36)
        if: steps.gate.outputs.skip == 'false'
        uses: android-actions/setup-android@v3
        with:
          packages: "platforms;android-36 build-tools;36.0.0 platform-tools"
      - uses: gradle/actions/setup-gradle@v4
        if: steps.gate.outputs.skip == 'false'
        with:
          gradle-version: "8.14.3"
      - uses: actions/download-artifact@v4
        if: steps.gate.outputs.skip == 'false'
        with:
          name: tcs-encrypted-keystore
          path: keystore-dl
      - name: Decrypt keystore + ensure wrapper
        if: steps.gate.outputs.skip == 'false'
        env:
          ANDROID_KEYSTORE_PASSWORD: ${{{{ secrets.ANDROID_KEYSTORE_PASSWORD }}}}
        run: |
          set -euo pipefail
          ENC=$(find keystore-dl -name '*.enc' | head -1)
          openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in "$ENC" -out "$RUNNER_TEMP/tcs-upload.keystore" -pass env:ANDROID_KEYSTORE_PASSWORD
          cd "${{{{ matrix.slug }}}}/android"
          if [ ! -f gradle/wrapper/gradle-wrapper.jar ]; then
            gradle wrapper --gradle-version 8.14.3 --distribution-type bin
          fi
      - name: Build signed release bundle
        if: steps.gate.outputs.skip == 'false'
        working-directory: ${{{{ matrix.slug }}}}/android
        env:
          ANDROID_KEYSTORE_PATH: ${{{{ runner.temp }}}}/tcs-upload.keystore
          ANDROID_KEYSTORE_PASSWORD: ${{{{ secrets.ANDROID_KEYSTORE_PASSWORD }}}}
          ANDROID_KEY_ALIAS: tcs-upload
          ANDROID_KEY_PASSWORD: ${{{{ secrets.ANDROID_KEYSTORE_PASSWORD }}}}
        run: ./gradlew bundleRelease --stacktrace
      - name: Verify + upload AAB artifact
        if: steps.gate.outputs.skip == 'false'
        run: |
          ls -lh "${{{{ matrix.slug }}}}/android/app/build/outputs/bundle/release/"
          sha256sum "${{{{ matrix.slug }}}}/android/app/build/outputs/bundle/release/"*.aab
      - uses: actions/upload-artifact@v4
        if: steps.gate.outputs.skip == 'false'
        with:
          name: ${{{{ matrix.slug }}}}-release-aab
          path: ${{{{ matrix.slug }}}}/android/app/build/outputs/bundle/release/*.aab
          if-no-files-found: error
          retention-days: 30
'''
    w(f"{OUT}/android-release.yml",workflow)
    rows="\n".join(f"| {a[1]} | `{a[0]}` | com.rishijaishankarjayapriya.{a[0]} | {a[4]} | {a[2]} |" for a in APPS)
    readme=f'''# TCS Apps Play Prep — Play Store closed-testing prep (21 apps)

Preparation only. Nothing here is uploaded to Play or pushed to GitHub yet.
17 business apps + 3 games (TowerStack, NeonSnake, BallDrop). English global brand names, no AI/Mate branding.

| App | Slug | Package | Category | Play title |
|---|---|---|---|---|
{rows}

## Exact next steps (parent + Rishi)
1. Deploy web first: push `tech-career-studio/<slug>/` (index.html, privacy.html,
   manifest.webmanifest, icon-512.png) to the github.io repo so every
   https://{HOST}/tech-career-studio/<slug>/ and .../privacy.html is live.
   Verify each URL + privacy URL loads before Play upload.
2. Create ONE new GitHub repo (suggested: `tech-career-studio-apps`),
   push the CONTENTS of this prep folder to its root, and place
   `android-release.yml` at `.github/workflows/android-release.yml`
   (workflow files may need creation via GitHub web UI if the connector
   lacks workflows permission — same issue as Neon Wars).
3. Rishi personally adds ONE repo secret: `ANDROID_KEYSTORE_PASSWORD`
   (new 12+ char password, different from other apps, saved in his password
   manager, never shared in chat). One shared upload key (alias tcs-upload)
   signs all 21 apps.
4. Run the workflow manually from main (workflow_dispatch). First run
   generates + commits only the encrypted keystore
   `keystore/tcs-upload.keystore.enc`, prints the upload-key SHA-256, and
   builds 21 signed AAB artifacts (`<slug>-release-aab`). Use `only_app`
   input to rebuild a single app later. Never change/delete the secret.
5. assetlinks: merge into https://{HOST}/.well-known/assetlinks.json WITHOUT
   overwriting existing apps (Rishu/KadaiMate/Agent Bazaar/TCS/Neon Wars).
   For EACH of the 21 packages add an entry with BOTH fingerprints:
   the shared upload-key SHA-256 from the workflow log AND that app's Play
   App Signing SHA-256 (Play Console > app > App integrity). Until merged,
   TWAs may show a URL bar.
6. Play Console per app (developer rishuapp.official@gmail.com): create app
   (name from LISTING.md, category, Free), Closed testing - Alpha, upload
   AAB 1 (1.0.0), countries **worldwide except South Korea** (177 targeted; South Korea excluded everywhere). FamPay UPI payment works in India; global users guest/demo,
   tester list **Rishu closed testers**, feedback email
   techcareerstudio.salem@gmail.com, store listing from LISTING.md
   (title/short/full, icon-512, feature-graphic, screenshots — promo
   mockups, replace with real captures before production), privacy policy
   URL, declarations per LISTING.md (no ads, no advertising ID, sign-in +
   guest, target audience, content rating, data safety, trader status).
   If minSdk 23 is rejected by Play automatic protection, turn automatic
   protection / installer check OFF for that app (Neon Wars decision).
7. Production gate per app: 12+ testers opted in continuously 14 days,
   then production-access application with truthful answers.

## Play Billing risk (decide before production)
Apps sell digital unlocks via FamPay UPI, bypassing Play Billing. This can
cause rejection/removal even in closed testing. Before production choose:
Play Billing in Android builds, UPI web-only with free Play build, or
knowingly accept the risk. Never declare "no in-app purchases" while the
UPI buy flow is visible.

## Regenerate
`python3 generate.py` rebuilds all android projects, privacy/manifest/icons,
listings, promo assets and the workflow. It only adds manifest/icon links to
index.html heads if missing.
'''
    w(f"{OUT}/README.md",readme)
    print("workflow+readme ok", len(APPS),"apps")

if __name__=="__main__":
    main()
