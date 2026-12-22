# 90/10

© 2026 C. McNeill. All rights reserved. See LICENSE: the code is visible here but may not be copied or reused without permission.

The party guessing game. Closest to ten percent wins.

This folder is a ready-to-publish static website. There is nothing to build or install.

## Put it on GitHub Pages
1. On github.com, create a new **public** repository (for example `9010`).
2. Upload everything in this folder (drag the files and the `icons` and `data` folders into the repo page), then commit.
3. In the repo, go to **Settings → Pages**. Under "Build and deployment", choose **Deploy from a branch**, branch **main**, folder **/ (root)**, and Save.
4. After a minute your game is live at `https://YOUR-NAME.github.io/9010/`.

## Use your own domain (later)
1. Buy the domain, then in **Settings → Pages → Custom domain** enter it and Save.
2. At the registrar, add the DNS records GitHub shows you (a CNAME for `www`, and the A records for the bare domain).
3. Tick **Enforce HTTPS** once it becomes available.

## What works in this version
- V4: about 2,180 sourced questions in 9 categories, a searchable question bank, packs, badges, achievements and prestige.
- Same-phone play for 1 to 10 players, with the loser-picks-next rule, penalties, vetoes, binning bad questions, and a full question bank.
- Installs to a phone home screen (Share → Add to Home Screen) and works offline.

## What is not in this version
- The shared league table, play across separate phones, account-saved progress and Claude-written questions. These only work in the Claude version. Here, progress is saved on each phone.

## Files
- `index.html` the whole game
- `bank.json` the question bank
- `manifest.webmanifest`, `sw.js`, `icons/` make it installable and offline
- `data/` the source logs behind each batch of questions

## Optional accounts
See `SETUP-ACCOUNTS.md` to let players sign in and share handicaps. Off by default (`config.js`).
