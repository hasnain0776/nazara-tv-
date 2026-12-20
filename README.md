# Nazara TV

**Free live TV from around the world. No ads, no sign-up.**

Nazara TV is a free live-TV website and Android app with 1,800+ channels from 31 countries, focused on Pakistani and Indian channels (news, drama, kids, sports, music and more).

- Website: https://nazara-tv.netlify.app
- Android package: `com.nazara.tv`
- Created and designed by **Hasnain Hassni**

## Features

- **Fast start.** Playback begins after about 3 seconds of video, then keeps filling the buffer in the background so it does not stop on slow internet.
- **Netflix-style design** in pure black and red with the three-triangle play logo, with a theater mode and a bigger player.
- **31 countries** (Pakistan, India, Afghanistan, Iran, Saudi Arabia, UK, Germany, France and more) with flags and channel logos.
- **Self-cleaning list:** channels that fail on your device are hidden for 3 days.
- **Channel links:** share any channel with `?ch=pk:Channel Name`.
- **Channels listed A to Z**, with category tabs (News, Drama & Entertainment, Kids, Sports, Music and more).
- **Favorites.** Tap the heart on any channel to keep it in your Favorites row. Saved on the device.
- **Search** and a **Random** button.
- **Custom player** with zoom (Fit, Fill, 1.5x, 2x, 3x, pinch and pan), full screen and landscape.
- **Slow-network friendly:** tries backup links automatically if a stream fails.
- **Works on phone and PC**, with a two-column layout and keyboard shortcuts on desktop (Space, F, M, Z, arrows, /).
- **Lightweight** opening screen and batched channel lists, so it runs on low-end phones.
- **Region-locked channels** are marked and listed last.

## How it works

The website is one self-contained `index.html` (HTML, CSS, JavaScript and the channel data inside). The editable source is in `source/v2/` (`template.html` plus `prune.py` and `data.min.json`). Video plays with [hls.js](https://github.com/video-dev/hls.js) and falls back to the browser's native player.

The Android app is a [Capacitor](https://capacitorjs.com) shell that loads the website. When the site is updated on Netlify, the app updates automatically. A new APK is only needed when native Android code changes.

## Update the website

1. Open the Netlify project, then **Deploys**.
2. Drag in the folder that holds the new `index.html`.
3. Open the app. It shows the new version.

## Build the Android APK

The APK is built online with GitHub Actions. No computer setup is needed.

1. Open the **Actions** tab, choose **Build Nazara TV APK**, then **Run workflow**.
2. When it finishes, download `Nazara-TV.apk` from the run or from **Releases**.

The workflow uses Ubuntu, Node 20 and Java 17. It creates the Android project from the `android-app` folder, generates icons, applies `android-app/tools/patch_android.py` (keep-screen-on, full screen, and media request handling), and builds the APK.

## Project layout

```
.github/workflows/build.yml   APK build workflow
android-app/                  Capacitor project (config, icons, native patch, bundled page)
site/                         The website to upload to Netlify (index.html + icon)
source/                       Source for the site (v2 = current design; older scripts kept for reference)
marketing/                    Store pictures and logo
tools/                        Stream checker script and public stream candidates
```

## Important notes

- Nazara TV does not host any video. It plays public streams provided by third parties, found in community lists such as [iptv-org](https://github.com/iptv-org/iptv) and [famelack-data](https://github.com/famelack/famelack-data).
- Free streams change often. Some channels may be offline or limited to certain countries.
- Channel owners who want a stream removed can open an issue in this repository.
- Streams that need a login, password or device token are not included.

## Credits

- Channel data: iptv-org and the community lists above
- Player: hls.js
- App shell: Capacitor

## Support the developer

The app is free with no ads. If you like it, you can support the developer from the **Support the developer** button at the top of the app.

## License

MIT License. See the `LICENSE` file. Channel streams and logos belong to their owners and are not covered by this license.
