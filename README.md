<div align="center">

<img src="marketing/nazara-logo.png" alt="Nazara TV logo" width="140">

# Nazara TV

**Free live TV from around the world. No sign-up. Supported by ads.**

[![Website](https://img.shields.io/badge/Website-nazara--tv.netlify.app-00B4FF?style=for-the-badge)](https://nazara-tv.netlify.app)
[![Platform](https://img.shields.io/badge/Platform-Web%20%7C%20Android-9A5CFF?style=for-the-badge)](#build-the-android-apk)
[![Channels](https://img.shields.io/badge/Channels-4,200%2B-FF4F8B?style=for-the-badge)](#features)
[![License](https://img.shields.io/badge/License-MIT-black?style=for-the-badge)](LICENSE)

[Open the website](https://nazara-tv.netlify.app) · [Report an issue](../../issues) · [Star this repo](../../stargazers)

</div>

---

## About

Nazara TV is a free live-TV website and Android app with **4,200+ channels from 117 countries**, with a focus on Pakistani and Indian channels: news, drama, kids, sports, music and more. It has a Netflix-style black and red design and a custom player.

- Website: https://nazara-tv.netlify.app
- Android package: `com.nazara.tv`
- Created and designed by **Hasnain Hassni**

## Screenshots

<p align="center">
  <img src="marketing/nazara-tv-feature-graphic-1024x500.png" alt="Nazara TV: free live TV from 114 countries" width="100%">
</p>

<table>
  <tr>
    <td><img src="marketing/nazara-tv-2-live-player.png" alt="Live player" width="190"></td>
    <td><img src="marketing/nazara-tv-3-backup-streams.png" alt="Automatic backup streams" width="190"></td>
    <td><img src="marketing/nazara-tv-4-channel-grid.png" alt="Compact channel grid" width="190"></td>
    <td><img src="marketing/nazara-tv-5-search.png" alt="Search across all countries" width="190"></td>
    <td><img src="marketing/nazara-tv-6-countries.png" alt="114 countries by region" width="190"></td>
  </tr>
</table>

<p align="center">
  <img src="marketing/nazara-tv-8-desktop.png" alt="Nazara TV on desktop with a big player and keyboard shortcuts" width="100%">
</p>

## Features

- **Fast start.** Video plays after about a second of buffering. If a stream fails, the next backup stream (including YouTube) is tried automatically.
- **4,200+ channels, 117 countries.** Pakistan, India, Afghanistan, Iran, Saudi Arabia, UK, Germany and more, with flags and logos.
- **Kids section.** One tap shows kids and cartoon channels from every country in one place.
- **Compact channel grid.** Two-column cards on phones with logo tiles and a favorite heart.
- **Self-cleaning list.** Channels that fail on your device are hidden for 3 days. Backup streams are refreshed daily from public playlists.
- **Custom player.** Theater mode, zoom, picture-in-picture, full screen, landscape and keyboard shortcuts.
- **Favorites and recents.** Saved on the device, no account needed.
- **Search and deep links.** Search all countries at once, or share a channel with `?ch=pk:Channel Name`.
- **Built for phones.** Keeps the screen awake while watching and runs well on low-end devices.
- **Optional proxy.** A ready-made Cloudflare Worker in `worker/` lets http-only streams play on the https site.

## Tech stack

- Plain HTML, CSS and JavaScript in one self-contained `index.html` (channel data included)
- [hls.js](https://github.com/video-dev/hls.js) for HLS playback, with the native player as a fallback
- [Capacitor](https://capacitorjs.com) shell for the Android app
- Netlify for hosting, GitHub Actions for the APK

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

## Updating the site

The website is hosted on Netlify and updates automatically. The Android app loads the website, so it gets every update without a new APK.

## Build the Android APK

The APK is only built when you start it yourself: open the **Actions** tab, choose **Build Nazara TV APK**, then **Run workflow**. Download `Nazara-TV.apk` from the run or from **Releases**.

## Channel data

The source is in `source/v2/`. `prune.py` filters the raw channel data into `data.min.json`, which is inserted into `template.html` to produce `index.html`.

## Important notes

- Nazara TV does not host any video. It plays public streams provided by third parties, found in community lists such as [iptv-org](https://github.com/iptv-org/iptv) and [famelack-data](https://github.com/famelack/famelack-data).
- Free streams change often. Some channels may be offline or limited to certain countries.
- Channel owners who want a stream removed can open an issue in this repository.
- Streams that need a login, password or device token are not included.

## Support the project

Nazara TV is free and supported by banner ads.

- ⭐ **Star this repository** to help more people find it.
- Share it with a friend or family member.
- Use the **Support the developer** button in the app to send a gift.

## License

MIT License. See the [LICENSE](LICENSE) file. Channel streams and logos belong to their owners and are not covered by this license.
