<div align="center">

<img src="marketing/nazara-logo.png" alt="Nazara TV logo" width="140">

# Nazara TV

**Free live TV from around the world. No sign-up. Supported by ads.**

[![Website](https://img.shields.io/badge/Website-nazara--tv.netlify.app-00B4FF?style=for-the-badge)](https://nazara-tv.netlify.app)
[![Platform](https://img.shields.io/badge/Platform-Web%20%7C%20Android-9A5CFF?style=for-the-badge)](#build-the-android-apk)
[![Channels](https://img.shields.io/badge/Channels-3,100%2B-FF4F8B?style=for-the-badge)](#features)
[![License](https://img.shields.io/badge/License-MIT-black?style=for-the-badge)](LICENSE)

[Open the website](https://nazara-tv.netlify.app) · [Report an issue](../../issues) · [Star this repo](../../stargazers)

</div>

---

## About

Nazara TV is a free live-TV website and Android app with **3,100+ channels from 114 countries**, with a focus on Pakistani and Indian channels: news, drama, kids, sports, music and more. It has a Netflix-style black and red design, a big custom player and runs well on low-end phones.

- Website: https://nazara-tv.netlify.app
- Android package: `com.nazara.tv`
- Created and designed by **Hasnain Hassni**

## Screenshots

<p align="center">
  <img src="marketing/nazara-tv-feature-graphic-1024x500.png" alt="Nazara TV: free live TV from 114 countries" width="100%">
</p>

<table>
  <tr>
    <td><img src="marketing/nazara-tv-1-intro.png" alt="Nazara TV intro screen" width="190"></td>
    <td><img src="marketing/nazara-tv-2-channel-grid.png" alt="Compact two-column channel grid" width="190"></td>
    <td><img src="marketing/nazara-tv-3-search.png" alt="Search across all countries" width="190"></td>
    <td><img src="marketing/nazara-tv-4-countries.png" alt="114 countries by region" width="190"></td>
    <td><img src="marketing/nazara-tv-5-support.png" alt="Support the developer section" width="190"></td>
  </tr>
</table>

<p align="center">
  <img src="marketing/nazara-tv-6-desktop.png" alt="Nazara TV on desktop with a big player and keyboard shortcuts" width="100%">
</p>

> Screenshots show channel names with initials where logos load from the internet.

## Interesting things about Nazara TV

- **The whole site is one file.** About 950 KB of HTML, CSS, JavaScript and all 3,595 channels, with no backend and no sign-up.
- **It starts fast.** Video plays after roughly a second of buffer, and if a stream fails it quietly tries the channel's backup streams, including YouTube ones, before giving up. Hundreds of channels carry two or more sources.
- **It cleans itself.** A channel that fails on your device is hidden for 3 days, so you stop tapping dead links.
- **It keeps stocking itself.** Once a day the app quietly pulls public playlists and adds extra backup streams to channels it already has, and picks up new kids and cartoon channels that have a logo. The last stream that worked is tried first next time, and hidden channels are re-checked daily.
- **Optional proxy.** A ready-made Cloudflare Worker in `worker/` lets http-only streams play on the https site.
- **Every channel has a link.** Share `?ch=pk:Channel Name` and it opens straight on that channel.
- **One search, 114 countries.** Search all countries at once, or only the country you are in.
- **Built for phones.** It keeps the screen awake while you watch, pre-connects to a channel's server the moment you touch it, and handles pull-to-refresh so it does not interrupt a stream.
- **The app updates itself.** The Android app loads the website, so every site update reaches it without a new APK.
- **Honest design.** Free and ad-supported (small banner ads, never over the video), and the Support section includes a rotating set of blunt quotes about why small free projects need help to survive.
- **Accessible.** Keyboard navigation, screen-reader labels and a reduced-motion mode that shortens the intro.

## Features

| | |
|---|---|
| **Fast start** | Playback begins after about a second of video and keeps buffering in the background. Backup streams are tried automatically. |
| **Compact channel grid** | Two-column cards on phones with logo tiles and a favorite heart on every channel. |
| **114 countries** | Pakistan, India, Afghanistan, Iran, Saudi Arabia, UK, Germany and more across Asia, Africa and Europe, with flags and logos. |
| **Self-cleaning list** | Channels that fail on your device are hidden for 3 days. Offline channels show a friendly message. |
| **Custom player** | Theater mode, zoom (Fit, Fill, 1.5x, 2x, 3x), picture-in-picture, full screen and landscape. |
| **Favorites and recents** | Saved on the device, no account needed. |
| **Search, Random and deep links** | Share any channel with `?ch=pk:Channel Name`. |
| **Keyboard shortcuts** | Space, F, M, Z, arrow keys and `/` on desktop. |
| **Android friendly** | Keeps the screen awake while playing, large tap targets and light on memory. |

## Tech stack

- Plain HTML, CSS and JavaScript in one self-contained `index.html` (channel data included)
- [hls.js](https://github.com/video-dev/hls.js) for HLS playback, with the native player as a fallback
- [Capacitor](https://capacitorjs.com) shell for the Android app
- Netlify for hosting and GitHub Actions for APK builds

## Project layout

```
.github/workflows/build.yml   APK build workflow
android-app/                  Capacitor project (config, icons, native patch, bundled page)
site/                         The website to upload to Netlify (index.html + icon)
source/v2/                    Source for the current design (template, data, prune script)
marketing/                    Logo and store pictures
tools/                        Stream checker script and public stream candidates
worker/                       Optional Cloudflare Worker proxy for http-only streams
```

## Update the website

1. Open the Netlify project, then **Deploys**.
2. Drag in the folder that holds the new `index.html`.
3. Open the app. It loads the new version.

The Android app loads the website, so it updates automatically. A new APK is only needed when native Android code changes.

## Build the Android APK

The APK is built online with GitHub Actions. No computer setup is needed.

1. Open the **Actions** tab, choose **Build Nazara TV APK**, then **Run workflow**.
2. When it finishes, download `Nazara-TV.apk` from the run or from **Releases**.

The workflow uses Ubuntu, Node 20 and Java 17. It creates the Android project from `android-app/`, generates icons and the splash, applies `android-app/tools/patch_android.py` (keep-screen-on, full screen, media requests) and builds the APK.

## Editing the channel list

The editable source is in `source/v2/`. `prune.py` filters the raw channel data (removes region-locked, duplicate and logo-less channels) into `data.min.json`, and the build step inserts it into `template.html` to produce `index.html`.

## Important notes

- Nazara TV does not host any video. It plays public streams provided by third parties, found in community lists such as [iptv-org](https://github.com/iptv-org/iptv) and [famelack-data](https://github.com/famelack/famelack-data).
- Free streams change often. Some channels may be offline or limited to certain countries.
- Channel owners who want a stream removed can open an issue in this repository.
- Streams that need a login, password or device token are not included.

## Support the project

Nazara TV is free to use and supported by small banner ads (Adsterra). It never asks you to sign up.

- ⭐ **Star this repository** to help more people find it.
- Share it with a friend or family member.
- Use the **Support the developer** button in the app to send a gift.

## Credits

Channel data from iptv-org and the community lists above. Player by hls.js. App shell by Capacitor.

## License

MIT License. See the [LICENSE](LICENSE) file. Channel streams and logos belong to their owners and are not covered by this license.
