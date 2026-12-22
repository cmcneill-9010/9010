# Build source for 90/10

The live site's index.html is generated. These are the files it is built from, so the game can be changed and rebuilt without starting from the compiled page.

- `base-index.html`: the V3 base page that every build starts from.
- `bank-master.json`: the full question bank with every field (the live bank.json is a slimmed copy made by `data/slim.py`).
- `data/patch_v4.py`: applies all V4 changes to the base page. It inlines `v4.js` and `v4c.js`–`v4i.js` and swaps in `catopts.js`.
- `data/build*.py`, `qlib.py`, `fixnew.py`: the scripts that built and vetted the question bank.
- `data/ghbuild.py`: turns the built page into the GitHub version (head tags, copyright, service worker).

Paths inside the scripts point at the original workspace (/home/claude/...); change them to suit.
