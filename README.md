# Half marathon dashboard

A 14-week half marathon plan with progress, updated from Intervals.icu through the day (GitHub can start checks hours late).

## Setup

1. **Settings > Pages**: set **Source** to **GitHub Actions**.
2. **Settings > Secrets and variables > Actions**: add a repository secret named `INTERVALS_API_KEY`.
3. **Actions > Update dashboard > Run workflow** to publish straight away.

## Files

- `index.html`: the page. Built from `src/page.html`, so change that and run `python3 src/build.py`.
- `apple-touch-icon.png`: the icon iPhones use for Favourites and the Home Screen.
- `plan.json`: every planned run. Built by `python3 src/plan.py plan.json`.
- `completed.json`: finished runs. `sync.py` adds to it. To fix a wrong match, edit it by hand.
- `paces.json`: the target paces. Rebuild the page after changing it. Finished runs keep the targets they had.
- `sync.py`: matches runs to the plan and records the watch's laps next to each step's target.
- `steps.py`: turns a planned run into the steps the watch shows.

A run counts for the plan run on the same day. On any other day it fills a run missed earlier that week, or the next one due that week. Runs under half the planned time are ignored.

## Refresh button

"Refresh runs" starts the same update at once. It needs a fine-grained GitHub token for this repository only, with Actions set to read and write. The page asks for it once per device and keeps it in that browser. Never commit a token here.
