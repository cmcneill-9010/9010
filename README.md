# 90/10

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
- Same-phone play for 1 to 10 players, with the loser-picks-next rule, penalties, vetoes, binning bad questions, and a full question bank.
- Players type each figure themselves; the **Look up** button opens a web search to help.
- Installs to a phone home screen (Share → Add to Home Screen) and works offline.

## What is not in this version
- Automatic checking of figures, Claude question rewriting, and online play on separate phones. These need a server and are planned for later.

## Files
- `index.html` the whole game
- `manifest.webmanifest`, `sw.js`, `icons/` make it installable and offline
- `data/question_bank_labelled.*` the labelled question list, for the next stage
