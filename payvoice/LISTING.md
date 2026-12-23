# PayVoice — Play Store listing (closed testing prep)

- Package: `com.rishijaishankarjayapriya.payvoice`
- Version: 1 (1.0.0), minSdk 23, target/compile SDK 36
- Web app (TWA start URL): https://rishijaishankarjayapriya.github.io/tech-career-studio/payvoice/
- Privacy policy: https://rishijaishankarjayapriya.github.io/tech-career-studio/payvoice/privacy.html
- Category: Business
- Countries: Worldwide, all countries EXCEPT South Korea (177 targeted; South Korea excluded — do not add). FamPay UPI payment works in India; global users use guest/demo.
- Track: Closed testing - Alpha, tester list: **Rishu closed testers**
- Contact email: techcareerstudio.salem@gmail.com
- Assets: icon-512.png, feature-graphic.png (1024x500), screenshot-1.png, screenshot-2.png (1080x1920).
  Screenshots/feature graphic are generated PROMO mockups — replace with real device captures before production.

## Title (<=30 chars)
PayVoice: UPI Soundbox

## Short description (<=80 chars)
UPI soundbox voice announcements in 48 languages.

## Full description
PayVoice by Tech Career Studio — Hear every payment aloud.

Shop UPI ID setup, dynamic amount QR and static poster, loud voice announcement in 48 languages (English default), payment history and daily total, counter mode. Manual confirm: plain UPI ID has no webhook, automatic detection needs bank/provider API.

Made for users worldwide. FamPay UPI checkout works in India; global users can continue as guest/demo. Sign in with email/password (no OTP) or continue as guest or try the guest demo. Pricing: Trial Rs.10.xx/1 day, Pilot Rs.199/mo, Popular Rs.499/mo, Pro Rs.999/mo. Payment is verified by exact amount + UTR match before access unlocks; screenshots are never accepted as proof.

Honest limits: this is a working on-device app/demo. Records are stored locally on your device (no cloud sync yet), demo/sample entries are labelled in the app, and real partner/backend features are pilot steps. No fake users, ratings or income claims.

© 2026 Tech Career Studio. Product of Tech Career Studio.

## Release notes (1.0.0)
First closed-testing release of PayVoice: UPI soundbox voice announcements in 48 languages.

## Declarations checklist
- Ads: No ads. Advertising ID: not used.
- Sign-in: email/password sign-in required for purchase; guest demo available
- Account deletion: users email techcareerstudio.salem@gmail.com from registered email; local data clearable on device. (Add Play account-deletion URL = privacy page anchor before production if required.)
- Target audience: 18+
- Content rating questionnaire: no violence/sexual/gambling content; user-generated local entries only; shares location: no; digital purchases: yes (plans shown in app).
- Data safety: collects email + phone (account/support) and purchase/UTR info (payment verification), encrypted in transit via HTTPS/mail, not sold, deletion on request. App activity/records stored locally on device only. No location, contacts, photos or files collected by us.
- Government/financial/health declarations: not a government app; no loans/investment advice; no medical advice/diagnosis.
- Trader status: applies (paid plans) — same developer account as existing apps.
- Play automatic protection: if upload rejects minSdk 23, turn OFF automatic protection / installer check for this app (Neon Wars decision) instead of raising minSdk.
- PLAY BILLING RISK: in-app digital unlocks via FamPay UPI bypass Play Billing — closed-testing risk accepted for now; decide Play Billing vs web-only UPI before production. Do NOT declare "no in-app purchases" while the UPI buy flow is visible.
