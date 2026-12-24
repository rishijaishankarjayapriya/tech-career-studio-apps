# ClassBook — Play Store listing (closed testing prep)

- Package: `com.rishijaishankarjayapriya.classbook`
- Version: 2 (1.1.0), minSdk 23, target/compile SDK 36
- Web app (TWA start URL): https://rishijaishankarjayapriya.github.io/virelion-technologies/classbook/?v=azfix5
- Privacy policy: https://rishijaishankarjayapriya.github.io/virelion-technologies/classbook/privacy.html
- Category: Education
- Countries: Worldwide, all countries EXCEPT South Korea (177 targeted; South Korea excluded — do not add). FamPay UPI payment works in India; login is mandatory (Continue with Google, no guest/demo).
- Track: Closed testing - Alpha, tester list: **Rishu closed testers**
- Contact email: vireliontechnologies@gmail.com
- Assets: icon-512.png, feature-graphic.png (1024x500), screenshot-1.png, screenshot-2.png (1080x1920).
  Screenshots/feature graphic are generated PROMO mockups — replace with real device captures before production.

## Title (<=30 chars)
ClassBook: Fees & Class

## Short description (<=80 chars)
Students, attendance, fees, homework & parent updates for classes.

## Full description
ClassBook by Virelion Technologies — Class. Fees. Attendance.

Student register, daily attendance, fees collection and due list with receipt PDF, homework/notice board, parent WhatsApp updates.

Made for users worldwide. Login is mandatory: Continue with Google (no guest/demo). FamPay UPI checkout works in India. Pricing: Trial Rs.10/1 day, with Pilot, Popular and Pro plans shown in the app. Payment is verified by exact amount + UTR match before access unlocks; screenshots are never accepted as proof.

Honest limits: records sync to the signed-in account; real partner/backend features are pilot steps. No fake users, ratings or income claims.

© 2026 Virelion Technologies. Product of Virelion Technologies.

## Release notes (1.1.0)
ClassBook azfix5: fee receipt PDF, attendance/fees fixes, access-code and search fixes, overlap and memory fixes.

## Declarations checklist
- Ads: No ads. Advertising ID: not used.
- Sign-in: login mandatory (Continue with Google); no guest/demo
- Account deletion: users email vireliontechnologies@gmail.com from registered email; local data clearable on device. (Add Play account-deletion URL = privacy page anchor before production if required.)
- Target audience: 18+
- Content rating questionnaire: no violence/sexual/gambling content; user-generated local entries only; shares location: no; digital purchases: yes (plans shown in app).
- Data safety: collects email + phone (account/support) and purchase/UTR info (payment verification), encrypted in transit via HTTPS/mail, not sold, deletion on request. No location, contacts, photos or files collected by us.
- Government/financial/health declarations: not a government app; no loans/investment advice; no medical advice/diagnosis.
- Trader status: applies (paid plans) — same developer account as existing apps.
- Play automatic protection: if upload rejects minSdk 23, turn OFF automatic protection / installer check for this app (Neon Wars decision) instead of raising minSdk.
- PLAY BILLING RISK: in-app digital unlocks via FamPay UPI bypass Play Billing — closed-testing risk accepted for now; decide Play Billing vs web-only UPI before production. Do NOT declare "no in-app purchases" while the UPI buy flow is visible.
