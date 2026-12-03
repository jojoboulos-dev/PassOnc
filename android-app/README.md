# PassOnc Android app

A Capacitor wrapper around the PassOnc web app (`../index.html`) that adds:

- **Daily reminders** (local notifications) at the time set in *Today ▸ Settings*, saying how many cards are due.
- **Announcements**: anything added to `../notices.json` is shown as a notification the next time the app opens or resumes.
- Offline use: the whole question bank ships inside the APK.

## Get the APK
Every push to `main` builds it with GitHub Actions and publishes it to the release **android-latest**:
`https://github.com/jojoboulos-dev/passonc/releases/latest/download/PassOnc.apk`

## Signing
Without secrets the workflow builds a debug-signed APK (installable, but each build has a different key, so updating needs an uninstall).
For a stable key add two repository secrets (Settings ▸ Secrets and variables ▸ Actions):
- `PASSONC_KEYSTORE_B64`: base64 of the keystore file (`base64 -w0 passonc.jks`)
- `PASSONC_KEY_PASSWORD`: its password (alias `passonc`)

## Send an announcement
Add an entry with a new `id` to `notices.json` and push:
```json
{"id":"2027-01-exam","title":"Mock exam on Friday","body":"40 MCQs on leukaemia, 7 pm."}
```
True server push (Firebase Cloud Messaging) can be added later; it needs a Firebase project and its `google-services.json`.

