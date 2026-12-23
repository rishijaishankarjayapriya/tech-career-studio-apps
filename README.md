# TCS Apps Play Prep — Play Store closed-testing prep (20 apps)

Preparation only. Nothing here is uploaded to Play or pushed to GitHub yet.
17 business apps + 3 games (TowerStack, NeonSnake, BallDrop). English global brand names, no AI/Mate branding.

| App | Slug | Package | Category | Play title |
|---|---|---|---|---|
| HireSpark | `hirespark` | com.rishijaishankarjayapriya.hirespark | Business | HireSpark: Resume & Jobs |
| StudyNest | `studynest` | com.rishijaishankarjayapriya.studynest | Education | StudyNest: Notes to Quiz |
| ReelForge | `reelforge` | com.rishijaishankarjayapriya.reelforge | Business | ReelForge: Poster & Reels |
| CutStudio | `cutstudio` | com.rishijaishankarjayapriya.cutstudio | Video Players & Editors | CutStudio: Video Editor |
| TokenCare | `tokencare` | com.rishijaishankarjayapriya.tokencare | Medical | TokenCare: Clinic Queue |
| CropWise | `cropwise` | com.rishijaishankarjayapriya.cropwise | Business | CropWise: Farm Helper |
| CashBook | `cashbook` | com.rishijaishankarjayapriya.cashbook | Finance | CashBook: Expense Tracker |
| HomeFix | `homefix` | com.rishijaishankarjayapriya.homefix | House & Home | HomeFix: Home Services |
| GlowBook | `glowbook` | com.rishijaishankarjayapriya.glowbook | Beauty | GlowBook: Salon Booking |
| DineBill | `dinebill` | com.rishijaishankarjayapriya.dinebill | Business | DineBill: Restaurant POS |
| ClassBook | `classbook` | com.rishijaishankarjayapriya.classbook | Education | ClassBook: Fees & Class |
| GymTrack | `gymtrack` | com.rishijaishankarjayapriya.gymtrack | Health & Fitness | GymTrack: Gym Manager |
| RentNest | `rentnest` | com.rishijaishankarjayapriya.rentnest | House & Home | RentNest: Rent & Sale |
| VoyagePlan | `voyageplan` | com.rishijaishankarjayapriya.voyageplan | Travel & Local | VoyagePlan: Trip Planner |
| MediStock | `medistock` | com.rishijaishankarjayapriya.medistock | Medical | MediStock: Pharmacy Stock |
| WedPlan | `wedplan` | com.rishijaishankarjayapriya.wedplan | Lifestyle | WedPlan: Wedding Planner |
| TurfBook | `turfbook` | com.rishijaishankarjayapriya.turfbook | Sports | TurfBook: Turf Booking |
| TowerStack | `towerstack` | com.rishijaishankarjayapriya.towerstack | Casual | TowerStack: Stacking Game |
| NeonSnake | `neonsnake` | com.rishijaishankarjayapriya.neonsnake | Arcade | NeonSnake: Snake Arena |
| BallDrop | `balldrop` | com.rishijaishankarjayapriya.balldrop | Casual | BallDrop: Tower Game |

## Exact next steps (parent + Rishi)
1. Deploy web first: push `tech-career-studio/<slug>/` (index.html, privacy.html,
   manifest.webmanifest, icon-512.png) to the github.io repo so every
   https://rishijaishankarjayapriya.github.io/tech-career-studio/<slug>/ and .../privacy.html is live.
   Verify each URL + privacy URL loads before Play upload.
2. Create ONE new GitHub repo (suggested: `tech-career-studio-apps`),
   push the CONTENTS of this prep folder to its root, and place
   `android-release.yml` at `.github/workflows/android-release.yml`
   (workflow files may need creation via GitHub web UI if the connector
   lacks workflows permission — same issue as Neon Wars).
3. Rishi personally adds ONE repo secret: `ANDROID_KEYSTORE_PASSWORD`
   (new 12+ char password, different from other apps, saved in his password
   manager, never shared in chat). One shared upload key (alias tcs-upload)
   signs all 20 apps.
4. Run the workflow manually from main (workflow_dispatch). First run
   generates + commits only the encrypted keystore
   `keystore/tcs-upload.keystore.enc`, prints the upload-key SHA-256, and
   builds 20 signed AAB artifacts (`<slug>-release-aab`). Use `only_app`
   input to rebuild a single app later. Never change/delete the secret.
5. assetlinks: merge into https://rishijaishankarjayapriya.github.io/.well-known/assetlinks.json WITHOUT
   overwriting existing apps (Rishu/KadaiMate/Agent Bazaar/TCS/Neon Wars).
   For EACH of the 20 packages add an entry with BOTH fingerprints:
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

## Text-only repo / PNG assets
The GitHub repo stores TEXT ONLY (connector push is UTF-8): all PNGs are
gitignored and NOT committed. CI regenerates each app's PNGs (launcher/splash
icons, icon-512, feature graphic, screenshots) in every build job via
`python3 generate.py --assets-only --app <slug>` (Python + Pillow) before
gradle. CI commits only the encrypted keystore, never PNGs.

## Regenerate
`python3 generate.py` (full local mode) rebuilds all android projects,
privacy/manifest/icons, listings, promo assets and the workflow. It only
adds manifest/icon links to index.html heads if missing.
`python3 generate.py --assets-only [--app <slug>]` regenerates PNGs only,
into this folder, with no web folders needed (CI mode).
