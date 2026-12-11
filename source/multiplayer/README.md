# PassOnc Compete (multiplayer)

Players race on the same 20 MCQs and watch a live scoreboard. Results are kept in the
**PassOnc Multiplayer** Google Sheet through a small Apps Script web app, so the public site
holds no key or password.

- `Code.gs` is the whole server. It can only create a race, join one, start or end it (host only),
  record each player's own answers (once per question) and read the scoreboard. It cannot delete
  anything or change another player's answers.
- `mp.json` at the site root holds the web app's address. While its `url` is empty, the Compete
  buttons stay hidden.

## One-time setup

1. Open the **PassOnc Multiplayer** sheet in Google Drive.
2. Extensions → Apps Script. Delete the starter code, paste all of `Code.gs`, and save.
3. Deploy → New deployment → type **Web app**. Execute as **Me**, Who has access **Anyone**. Deploy,
   then allow the access Google asks for.
4. Copy the web app URL (it ends in `/exec`) into `mp.json`:
   ```json
   {"url": "https://script.google.com/macros/s/XXXX/exec"}
   ```

After you change `Code.gs` later, use Deploy → Manage deployments → Edit → Version: New version,
so the URL stays the same.

## How a race works

1. The host opens **Compete**, enters a name and taps **Create race**. The 20 questions come from the
   topics ticked in MCQs (or all topics) at the current subject and level.
2. Others join with the 6-letter code or the shared link (`?join=CODE`). They can join for 24 hours.
3. The host taps **Start race**. Everyone answers the same questions in the same order.
4. The scoreboard ranks players by correct answers, then by total answering time, and refreshes
   every few seconds. The host can end the race.
