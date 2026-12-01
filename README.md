# Forbidden Vid

*plug in the revolution*

A personal rebrand of [NuvioTV](https://github.com/NuvioMedia/NuvioTV) (GPL-3.0) for Android TV.

- Name, logo, launcher banner and toxic-green theme
- Sidebar: Home, Search, Movies, TV Series (+ Settings on the primary profile)
- Settings: Account and Profiles only
- Extra profiles always use the primary profile's addons and settings
- Kids profiles: only G / PG / PG-13 (TV-Y … TV-14); unrated titles hidden
- Update pop-up inside the app whenever a new build is published
- Sign in with your Nuvio email and password; manage addons on nuvio.tv

`patches/forbiddenvid.patch` holds all changes. GitHub Actions downloads NuvioTV at the pinned commit,
applies the patch and builds the APK into **Releases**.

**Download:** https://github.com/jaytatro/ForbiddenVOD/releases/latest/download/ForbiddenVid-arm64-v8a.apk

Optional repository secrets (Settings → Secrets and variables → Actions):
`TMDB_API_KEY` (free from themoviedb.org — needed for kids profile ratings).

Builds are always signed with `signing/forbiddenvid.jks`, so each new build installs over the previous one.

## Phone app

A matching Android phone/tablet app, a rebrand of [NuvioMobile](https://github.com/NuvioMedia/NuvioMobile) (GPL-3.0):

- Same name, toxic-green theme, logo, app icon and *plug in the revolution*
- Sign in with your Nuvio email and password only; addons are managed on nuvio.tv
- Extra profiles use the primary profile's addons, settings and API keys; PINs use a number pad
- Kids profiles (set by the primary profile when editing a profile) with age levels:
  0–4 (G / TV-Y), 4–6 (G / TV-Y, TV-G), 6–9 (G, PG / TV-Y, TV-Y7, TV-G) and Tweens (G, PG, PG-13 / up to TV-PG).
  No horror and nothing rated R; titles that can't be rated are hidden
- No peer-to-peer or uncached debrid streams
- Continue Watching split into Movies and TV Series, with new episodes first
- Watch Party, in-app updates from this repository's phone releases, audio always decoded to plain PCM

`patches/forbiddenvid-phone.patch` holds all phone changes over NuvioMobile commit
`3cfc311b494f25213f5b95a3afdfa619b83ceb50`. The **Build Forbidden Vid Phone** workflow builds it and publishes
`phone-v1.0.N` releases (not marked "latest", so the TV app's updates are unaffected), signed with the same key.

**Download (phone):** see the newest `phone-v…` release under **Releases** → `ForbiddenVid-Phone-arm64-v8a.apk`.

Licensed GPL-3.0, like NuvioTV and NuvioMobile.
