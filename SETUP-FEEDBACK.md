# Game reports

**Now on by default (22 December 2026).** Every finished game on the website sends one report to the `game_reports` table in the 90/10 Supabase project. Nobody can read reports with the public key: only you, in the Supabase dashboard (Table Editor → game_reports), or Claude through the Supabase connection. The Claude version keeps its reports in the artifact's own database, as before.

The Google Sheet route below still works: if `window.NINETY_FEEDBACK_URL` in `config.js` is set to an Apps Script `/exec` link, reports go there instead.

## Optional: game reports into a Google Sheet

Every finished game sends one row automatically: the questions played, everyone's answers and figures, any questions written in play, anything binned or flagged, the scores, and an optional star rating. Players don't have to do anything.

## Set it up (about 5 minutes, once)
1. Create a new Google Sheet called **90/10 game reports**.
2. In the sheet, open **Extensions → Apps Script**. Delete what's there, paste the code below, and press **Save**.
3. Press **Deploy → New deployment**. Choose type **Web app**. Set **Execute as: Me** and **Who has access: Anyone**. Press **Deploy** and allow the permissions it asks for.
4. Copy the **Web app URL** (it ends in `/exec`).
5. In this repository, edit `config.js` and set `window.NINETY_FEEDBACK_URL = "your /exec link";`

```javascript
const COLS = ["at","version","bank","game","players","rounds","stars","note","binned","flagged","written","questions","scores"];
function doPost(e) {
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sh.getLastRow() === 0) sh.appendRow(COLS);
    const d = JSON.parse(e.postData.contents || "{}");
    sh.appendRow(COLS.map(k => {
      const v = d[k] === undefined ? "" : String(d[k]);
      return v.slice(0, 49000);
    }));
    return ContentService.createTextOutput("ok");
  } finally { lock.releaseLock(); }
}
```

Each row is one game. A row with stars or a note is a player's rating for that game. The columns `binned`, `flagged`, `written`, `questions` and `scores` hold the details as JSON, and the monthly tune-up reads them.
