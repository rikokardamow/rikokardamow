# IMPROVE: the public profile page, run 01

Written 21 November 2026 on branch `improve/run-01`, cut from `origin/main` at `df45a6e`. The implementer works only from this file. Nothing here is pushed; pushing publishes.

## 1. State

**Commit read.** `df45a6e` (14 Nov 2026, "Merge: desk-facing showcase at the top"). GitHub's `main` is at the same hash, so the page a visitor sees is this tree. Files: `README.md` (1,537 words, 16 images, 4 `<details>` blocks), `build/build.py` (standard-library script that draws the stocks chart and splices three blocks into the README), `build/data/wcestus1.csv` (EIA WCESTUS1 cache, 2,302 weekly rows to 2026-11-06), `assets/stocks-{light,dark}.svg`, `assets/gallery/*.png` (15 charts, all 2100 px wide), `.gitignore` (`__pycache__/` only). No `.github/`, so no workflows.

**What the page shows, top to bottom.** Identity line and the method claim ("frozen and hashed before the number comes out, scored against the first print, and kept when it misses"); two maps from private repos (Sentinel-1 ships in the Hormuz approaches, ECMWF 2 m temperature anomaly over the US) with a long small-type paragraph of findings and licences; the EIA crude balance waterfall and WTI positioning; a background `<details>`; the stocks seasonal-band chart (light and dark SVG) with caption and a numbers table; six chart-book pages; the two public projects (`nordcast`, `ie-grid-pipeline`) with charts, captions and `<details>`; a list of six private works in progress; interests; tools; contact; build footer.

**Stale items, with evidence.**

| Item | On the page | What is true now | Evidence |
|---|---|---|---|
| Stocks chart, caption, table, alt text, footer | week ending 6 Nov 2026, 414.4 mb, "19 mb below the five-year average" | EIA has published week ending 13 Nov 2026: 417,797 kb (417.8 mb, +3.4 mb on the week). A rebuild would read "16 mb below the five-year average", gap −15.8 mb, same week of 2025 424.2, 2021 to 2025 average 433.6, range 424.2 to 448.1, still "under the whole 2021 to 2025 range for the week" | EIA API v2, series WCESTUS1, queried 21 Nov 2026 11:30 GMT; the numbers above were computed from `build/data/wcestus1.csv` plus that print with the script's own ISO-week logic |
| The 13 gallery charts from the chart book, CFTC and NOAA | week ending 6 Nov 2026 | Same: the 13 Nov chart-book pages have not been drawn yet. `~/energy-forecasting/docs/chartbook/reference/*.png` and `.local/chartbook/book/` hold 2026-10-30 and 2026-11-06 only | `ls` on this machine, 21 Nov |
| nordcast: "forecasts the electricity imbalance in western Denmark every quarter-hour" (present tense) and "The record started on 28 October 2026" | a live, running record | The public scorecard in `rikokardamow/nordcast` README shows 23 scored calls per horizon, on-time 9.5%, and has not changed since the 31 Oct scoring. The repo's public `notes/incidents.md` records 261 calls missed on 29 to 30 Oct and 114 on 30 to 31 Oct because the Mac slept and the agents did not reload after a reboot. The repo's last commit is 14 Nov (figures only) | `gh api repos/rikokardamow/nordcast/readme`, `git log` in `~/nordcast` |
| ie-grid-pipeline findings: 16.57 GW, 15 of 16 wind projects late, 2.0 to 2.1 GW of 12.0 GW, report of 30 October 2026 | same | Match the public README on GitHub line for line | `gh api repos/rikokardamow/ie-grid-pipeline/readme` |
| "Public data from the EIA, Energinet, EirGrid, GIE, ENTSO-E and the CFTC" | six sources | GIE and ENTSO-E appear nowhere else on the page and in no linked public repo. They are used in `supply-or-demand`, which is public but not linked | grep of README; `gh repo list` |

**Links and images.** Every link resolves: `kardamow.com` (301 to `www.`, then 200), `x.com/kardamow` (200), `globalfishingwatch.org` (200), the two project repos are PUBLIC, the five raw-GitHub image sources `build.py` copies from return 200. No link points at a private repo (the private desks are named, never linked). All 16 images have alt text; the SVG carries `<title>` and `<desc>`. Nothing is broken.

**Unlinked public repo.** `rikokardamow/supply-or-demand` is public (last commit 14 Nov 2026: "README charts drawn from the lake, in the paper format"), describes a DuckDB and Parquet lake, a hosted free-tier Postgres, a Next.js site and a Streamlit app, and shows charts as of October 2026. The profile does not mention it. Whether to link it, archive it, or leave it is an owner choice (I-07).

**Rights check of every figure on the page.** All pass for a public page: EIA, CFTC and NOAA charts are public domain and say so; Energinet CC BY 4.0, credited; EirGrid and ESB Networks "with their permission", credited; OpenStreetMap ODbL, credited; Copernicus Sentinel attribution present; Global Fishing Watch CC BY-NC 4.0 named with its "Powered by" link (class C: allowed here because the page is free and carries no ads); ECMWF open data CC BY 4.0 and NCEP-NCAR reanalysis credited; Natural Earth credited. Nothing from a class D source.

**House-style check of every figure** (rules in `PROJECT-STARTER.md` section 7, viewed at full size on 21 Nov).

- Pass (14 PNGs and the SVG): no red or green, no title on the image, direct end labels, one typed note per panel at most, units in axis labels, `(a)` `(b)` panel letters, dates as "Oct 16" or "2026". The stocks SVG renders correctly in both themes; the 2026 line joins its end dot.
- Fail (1): `assets/gallery/weather-t2ma-conus.png` uses a red to blue diverging scale (reds, purples, blues). Rule 7.2 no. 4 bans red anywhere, and 7.3 says diverging maps use `hs.diverging` (blue, pale blue, white, tan, brown) only. It is the second image a visitor sees. The fix is in the private weather repo, not here (I-03).
- Minor, accepted: the Hormuz map and the Ireland map use a legend row (maps with point classes; direct labels are not practical); three charts carry a boxed note (allowed: one per panel).

**Branches.** `origin/chart-gallery`, `origin/interactive-profile`, `origin/paper-figures`, `origin/profile-current-work`, `origin/profile-desk-showcase`: 0 commits ahead of `origin/main`, fully merged. `origin/docs/profile-rewrite`: 5 commits ahead by hash, but `git diff origin/docs/profile-rewrite ec11621` is empty, so its content is on `main` under rebased hashes (`0432ff6`, `4de6798`, `1da7398`, `7179084`, `ec11621`). Nothing unmerged anywhere. Deleting the six stale remote branches is a push, so it is left to the owner (I-08).

**What a desk reader sees in the first 20 seconds.** A clear method claim, then two figures that the page itself says are not scored forecasts ("a lead ... never proof"; "One run, not a scored forecast"), under a 140-word block of 8-pt text that mixes findings with licence credits. The first scored evidence the reader could check (nordcast's scorecard) is not on the page, and the crude record is private. The page states a scoring discipline it cannot yet show; the fixes for that are owner choices (I-02, I-06), and the two that are not (I-01, I-04) are marked yes.

## 2. Ideas, ranked

### I-01 Rebuild the stocks chart for the 13 Nov print

- **Problem.** The headline chart, its caption, alt text, numbers table and footer are one EIA release behind (evidence in section 1). A desk reader who follows WPSR notices in seconds.
- **Proposal.** Run the owner's own build from the worktree root with the EIA key read from `~/energy-forecasting/.env` and never printed:
  `EIA_API_KEY="$(sed -n 's/^EIA_API_KEY=//p' ~/energy-forecasting/.env | tr -d '"' | head -1)" python3 build/build.py`
  Do not pass `--gallery` (the 13 Nov sources do not exist; `--gallery` would re-copy the same 6 Nov files or fetch unchanged PNGs). Touch nothing else by hand. Files changed: `assets/stocks-light.svg`, `assets/stocks-dark.svg`, `build/data/wcestus1.csv`, `README.md` (only the three spliced blocks).
- **Desk-seat value.** The page's one live, checkable number is current on the day a reader opens it.
- **Effort.** 0.3 h.
- **Risk.** Low. The waterfall caption two sections up still says "week ending 6 Nov 2026" and the gallery source line still says the same; both stay true and the footer already explains that the other charts come from their repos. If the API call fails, the script falls back to the cache and rebuilds the 6 Nov state: then stop, do not commit.
- **Acceptance check.** `git diff --stat` lists exactly the four files above. In `README.md`: the table reads `| Stocks, week ending 13 Nov 2026 | 417.8 |`, `| Change on the week | +3.4 |`, `| Same week of 2025 | 424.2 |`, `| 2021 to 2025 average | 433.6 |`, `| Gap to that average | −15.8 |`, `| 2021 to 2025 range | 424.2 to 448.1 |`; the caption and the `<img alt>` begin "US commercial crude stocks are 16 mb below the five-year average" and the alt ends "under the whole 2021 to 2025 range for the week."; the footer says "last built for the week ending 13 Nov 2026". `python3 -c "import xml.dom.minidom,sys;[xml.dom.minidom.parse(p) for p in sys.argv[1:]]" assets/stocks-light.svg assets/stocks-dark.svg` exits 0. `tail -1 build/data/wcestus1.csv` is `2026-11-13,417797`. No key appears in the transcript, the diff or the commit.
- **Rights impact.** None: EIA, public domain, already credited in the caption.
- **Implement in this run: yes.** Local, under an hour, public data, no new claim beyond what the EIA published.
- **Status: done in 5ce837a.** Every acceptance value matched (table 417.8, +3.4, 424.2, 433.6, −15.8, 424.2 to 448.1; caption, alt, footer; last CSV row `2026-11-13,417797`; both SVGs parse; `--check` now exits 0 with `current: week ending 13 Nov 2026`). The diff is exactly the four listed files. No key in any file. Note: the machine's `python3` is 3.9.6 and `build.py` needs 3.10 or later (`itertools.pairwise`), so the rebuild ran under uv's Python 3.14; `--check` and the tests also run on 3.9.

### I-02 Show the record the opening line claims, and say what state nordcast is in

- **Problem.** Line 3 says forecasts are "frozen and hashed ... scored against the first print, and kept when it misses", but no scored table is on the page. The crude record is private ("goes public once there are enough weeks to judge it"). nordcast is public, but the profile describes it in the present tense as running every quarter-hour, while its public scorecard has 23 calls from 28 Oct and its public incident log shows the record stopped twice in its first three days. A reader who clicks through finds that gap unexplained.
- **Proposal (owner's choice of wording; drafts below).** Either (A) add a two-row "Records" table under the opening line that points at the public scorecard, or (B) add one honest sentence to the nordcast paragraph, or both.
  Draft for (A), to go after the "What I forecast is frozen ..." line:
  ```
  | Record | Live since | Benchmark | Scored | Where to check |
  |:--|:--|:--|--:|:--|
  | DK1 power imbalance, 15, 30 and 60 min ahead | 28 Oct 2026 | persistence; a frozen LightGBM challenger | see the scorecard | [nordcast](https://github.com/rikokardamow/nordcast#scorecard) |
  | US commercial crude stocks, weekly change | private until there are enough weeks to judge | same-week seasonal, last four weeks, consensus | not yet public | this page, when it opens |
  ```
  Draft for (B), to follow the nordcast paragraph's first sentence: "The live record began on 28 October 2026 and lost most of its first three days when the machine running it slept; those misses are scored as misses and stay in the scorecard, and the incident log says what happened. It restarts on a host that does not sleep." (Only if that last clause is true; otherwise end at "what happened.")
- **Desk-seat value.** This is the whole pitch: a scored record against a named benchmark, nulls reported plainly. Showing the stalled start honestly is worth more than hiding it.
- **Effort.** 0.5 h once the owner picks the wording.
- **Risk.** Wording about the record's status is a statement about the owner's own operations; only the owner knows whether it is running again today.
- **Acceptance check.** The nordcast paragraph or the table matches the chosen draft word for word; every number in it also appears in the public nordcast README on the same day.
- **Rights impact.** None; links to the owner's public repo.
- **Implement in this run: no.** The owner's voice and a status only the owner can confirm. Parked.

### I-03 The weather map breaks the no-red rule on the first screen

- **Problem.** `assets/gallery/weather-t2ma-conus.png` uses a red to blue scale with purples at both ends. House rule 7.2 no. 4 (no red anywhere) and 7.3 (diverging maps use the house diverging scale only). It sits second from the top.
- **Proposal.** Redraw in the private weather repo with the house diverging scale `["#1F5FBF", "#8FB3E6", "#FFFFFF", "#D9B98C", "#8A5A00"]` interpolated to the same symmetric levels (−28 to +28 °C), keep the four-panel layout, panel titles and the colour bar label "Temperature anomaly (°C)", export at 2100 px wide, then copy it in with `python3 build/build.py --gallery` or by hand to the same filename. The alt text in `README.md` needs no change ("warmer than normal over most of the map" holds). Until then an interim option is to drop the map and move the vessel map to full width, which is an owner choice.
- **Desk-seat value.** The page's own style rules are part of the pitch; the second image should not break them.
- **Effort.** 1 to 2 h in the weather repo; 0.2 h here.
- **Risk.** None here; the weather repo's plotting code is out of scope for this run.
- **Acceptance check.** The colour bar in the new PNG contains no hue between red and magenta; `sips -g pixelWidth` is 2100; the README caption and credits are unchanged.
- **Rights impact.** None: ECMWF CC BY 4.0, NOAA PSL and Natural Earth, already credited.
- **Implement in this run: no.** Cross-repo; the only in-repo move (dropping or swapping the figure) is an owner choice.

### I-04 Put the findings before the licences on the first screen

- **Problem.** The `<sub>` paragraph under the two top maps is about 140 words in small type: finding, then two licence sentences, then the next finding, then three more credits. The reader meets "CC BY-NC 4.0, non-commercial" before the weather finding.
- **Proposal.** In `README.md`, replace that single `<sub>...</sub>` paragraph with two, keeping every sentence verbatim and adding only the two lead-ins "Vessel map:" and "Weather maps:" in the second:
  ```
  <sub>**Vessel desk** (private for now): Sentinel-1 radar against AIS in the Hormuz approaches. Of 127 ships seen on radar on 3 Nov 2026, 82 had no AIS nearby: a lead to check on chokepoint flows, never proof (coastal clutter makes 82 an upper bound; about 35 to 56 is plausible). **Weather desk** (private for now): ECMWF's 10 Nov 2026 run, US 2 m temperature against the 1991 to 2020 normal out to 15 days: +2.5 °C at 3 days, +1.0 °C at 15, the heating demand gas and power desks trade. One run, not a scored forecast.</sub>

  <sub>Vessel map: contains modified Copernicus Sentinel data 2026; AIS presence <a href="https://globalfishingwatch.org">Powered by Global Fishing Watch</a> (CC BY-NC 4.0, non-commercial). Weather maps: ECMWF open data (CC BY 4.0), anomaly by me; NCEP-NCAR Reanalysis 1 from NOAA PSL; Natural Earth.</sub>
  ```
- **Desk-seat value.** The two findings and their caveats are read first; the credits still sit directly under the figures they cover.
- **Effort.** 0.2 h.
- **Risk.** Low: no sentence is rewritten, so the owner's voice is untouched; the owner can revert in one edit. Credits remain adjacent to the figures, so no licence term is weakened.
- **Acceptance check.** `grep -c "Powered by Global Fishing Watch" README.md` is 1; every sentence of the old paragraph appears unchanged in the new two (diff shows only the split, the blank line, `<sub>`/`</sub>` tags and the two lead-ins); the two paragraphs render as separate lines on a local Markdown preview (`python3 -m http.server 8616` if a preview is wanted; stop it afterwards).
- **Rights impact.** None: every credit stays, under the same figures.
- **Implement in this run: yes.** Layout only, local, no new claim.
- **Status: done in acf8d5c.** Every old sentence is unchanged (word-for-word comparison of old and new, apart from the `<sub>` tags and the two lead-ins); `Powered by Global Fishing Watch` count is 1; two separate paragraphs. One detail: the credit sentence keeps its capital C after the lead-in ("Vessel map: Contains modified Copernicus ..."), so the owner's sentence is exact; the draft above lower-cased it. No preview server was started.

### I-05 A staleness check in the build script

- **Problem.** The page went one release stale with nothing to say so. `build.py` has no read-only way to ask "is the README behind the EIA?".
- **Proposal.** Add a `--check` flag to `build/build.py` that writes nothing:
  1. Read the "week ending D Mon YYYY" date from the `<!-- built -->` block in `README.md` (regex `week ending (\d{1,2} \w{3} \d{4})`, parse with `datetime.strptime(..., "%d %b %Y")`).
  2. Without `EIA_API_KEY`: print `no EIA_API_KEY: cannot check the EIA; README is built for the week ending <date>` and exit 2.
  3. With a key: call the same endpoint with `sort[0][direction]=desc`, `length=1`, take `period`. If it is later than the README date: print `README is built for the week ending 6 Nov 2026; EIA has 13 Nov 2026. Run build/build.py.` and exit 1. Otherwise print `current: week ending <date>` and exit 0.
  4. `--check` returns before `load()`, `chart()` or any write; the cache is not rewritten.
  Add one line to the module docstring: `EIA_API_KEY=... python3 build/build.py --check  # exit 1 if the EIA has a newer week`. Keep the file standard-library only.
- **Desk-seat value.** The one live number on the page is guarded by a command the owner can run before any push; a stale page is the quickest way to lose a desk reader.
- **Effort.** 0.5 h.
- **Risk.** Low. The date in the footer is written by the same script, so the regex is stable.
- **Acceptance check.** Done before I-01: `--check` with the key exits 1 and prints the exact stale message above. After I-01: exits 0 with `current: week ending 13 Nov 2026`. `env -u EIA_API_KEY python3 build/build.py --check` exits 2. After each run `git status --short` shows no change to `assets/`, `README.md` or `build/data/`. `python3 -m py_compile build/build.py` passes. `python3 build/build.py` (no flag, no key) still rebuilds from the cache as before.
- **Rights impact.** None.
- **Implement in this run: yes.** Local, small, testable, no content claim.
- **Status: done in d82c2ed.** Checked before I-01: with the key, `--check` exited 1 and printed `README is built for the week ending 6 Nov 2026; EIA has 13 Nov 2026. Run build/build.py.`; without it, exit 2. Seven unittest cases in `build/tests/test_check.py` pass (newer week 1, same week 0, no key 2, EIA failure 2 without printing the error; recorded fixture `build/tests/fixtures/eia_latest.json`, no network). Run: `python3 -m unittest discover -s build/tests`. `py_compile` passes; `git status` shows no change to assets, README or data after `--check`.

### I-06 A three-line "start here" for a desk reader

- **Problem.** The first scored, checkable thing is many screens down. A reader deciding in 20 seconds does not get: what is scored, against what, and where the nulls are.
- **Proposal (owner's voice; draft only).** Under the opening line, three bullets:
  ```
  - **Scored, public:** DK1 power imbalance 15 to 60 minutes ahead, against persistence, since 28 Oct 2026 ([scorecard](https://github.com/rikokardamow/nordcast#scorecard)).
  - **Scored, private until it has enough weeks:** the weekly US crude stock change, against a seasonal baseline, the last four weeks and consensus.
  - **Nulls so far:** the LightGBM challenger has not beaten persistence on the live record; the replay rounds that favoured it ran on reconstructed data.
  ```
  The third bullet must be checked against the public nordcast scorecard on the day it is written.
- **Desk-seat value.** Answers the four desk-seat questions in the first screen.
- **Effort.** 0.5 h after the owner approves.
- **Risk.** Overclaiming if the challenger line is written loosely; the public scorecard is the only source allowed.
- **Acceptance check.** Each bullet's numbers and dates match the public nordcast README on the same day; no private number appears.
- **Rights impact.** None.
- **Implement in this run: no.** Owner's self-description. Parked.

### I-07 Decide what to do with the unlinked public repo

- **Problem.** `supply-or-demand` is public and findable from the account's repo list, shows charts as of October 2026 and describes a hosted Postgres tier, which the owner's current rules (`PROJECT-STARTER.md` section 2, local only) no longer allow. A visitor may judge the profile by it.
- **Proposal.** One of: link it from "Projects" with a one-line description and the paper-format charts; archive it on GitHub with a README note pointing here; or leave it. Linking would also justify "GIE, ENTSO-E" in the tools line (I-11).
- **Desk-seat value.** Consistency: everything public under the account should meet the same bar.
- **Effort.** 0.3 h to link; archiving is a GitHub setting.
- **Risk.** Archiving is visible and irreversible without unarchiving; linking an older design dilutes the page.
- **Acceptance check.** Depends on the choice; if linked, `gh repo view rikokardamow/supply-or-demand --json visibility` is PUBLIC and the link resolves.
- **Rights impact.** Its README credits EIA, CFTC and GIE AGSI+; GIE's terms would need the same class check as the others before any of its charts come onto this page.
- **Implement in this run: no.** Owner choice. Parked.

### I-08 Delete the six merged remote branches

- **Problem.** `origin/chart-gallery`, `origin/interactive-profile`, `origin/paper-figures`, `origin/profile-current-work`, `origin/profile-desk-showcase` and `origin/docs/profile-rewrite` are all merged (section 1). On a public repo they clutter the branch list a visitor can open.
- **Proposal.** Owner runs, from any checkout: `git push origin --delete chart-gallery interactive-profile paper-figures profile-current-work profile-desk-showcase docs/profile-rewrite`, then `git fetch --prune`. The local branches `chart-gallery` and `interactive-profile` in `~/Projects/rikokardamow` can go with `git branch -d`.
- **Desk-seat value.** Small; tidiness.
- **Effort.** 0.1 h.
- **Risk.** None: `git rev-list --count origin/main..origin/<branch>` is 0 for five, and the sixth's tree is identical to a commit on `main`.
- **Acceptance check.** `git ls-remote --heads origin` lists only `main`.
- **Rights impact.** None.
- **Implement in this run: no.** It is a push.

### I-09 Ignore secrets and scratch files

- **Problem.** `.gitignore` holds only `__pycache__/`. The build takes `EIA_API_KEY` from the environment, and a `.env` dropped in the repo root (as other repos of the owner do) would be committable; macOS `.DS_Store` files too.
- **Proposal.** Replace `.gitignore` with:
  ```
  __pycache__/
  /.env
  /.scratch/
  .DS_Store
  ```
- **Desk-seat value.** None directly; it protects the key that keeps I-01 and I-05 working.
- **Effort.** 0.1 h.
- **Risk.** None.
- **Acceptance check.** `git check-ignore -q .env .scratch/x .DS_Store` exits 0; `git status --short` is otherwise unchanged.
- **Rights impact.** None.
- **Status: done in ef37a26.** `git check-ignore .env .scratch/x .DS_Store` lists all three (the `-q` form errors on several paths); only `.gitignore` changed.
- **Implement in this run: yes.**

### I-10 Refresh the gallery when the 13 Nov chart book exists

- **Problem.** All 13 derived gallery charts are at week ending 6 Nov; they will drift one more week each Wednesday.
- **Proposal.** After the chart book is rebuilt in the forecasting repo for the latest week, run `python3 build/build.py --gallery` (with the key, so the stocks chart updates in the same pass), then edit by hand the two dated captions the script does not own: the sub-line under the waterfall and positioning charts ("imports rose 324 kb/d ... week ending 6 Nov 2026 ... positions of 3 Nov 2026") and the gallery source line ("week ending 6 Nov 2026, released 12 Nov 2026; CFTC ... 3 Nov 2026; NOAA ... week to 12 Nov 2026"), taking every number from the new chart titles in `docs/chartbook/reference/MANIFEST.json`.
- **Desk-seat value.** The whole page reads as one week.
- **Effort.** 0.5 h each week, once the sources exist.
- **Risk.** Writing a caption number that the new chart does not show; the manifest titles are the only source.
- **Acceptance check.** Every dated phrase in `README.md` names the same EIA week; each gallery PNG's mtime is newer than the chart-book page it came from.
- **Rights impact.** None; same sources.
- **Implement in this run: no.** Blocked: the 13 Nov sources are not on this machine.

### I-11 The tools line names sources the page never shows

- **Problem.** "Public data from the EIA, Energinet, EirGrid, GIE, ENTSO-E and the CFTC": GIE and ENTSO-E back nothing on the page or in a linked repo (NOAA, ECMWF and Copernicus, which do, are not listed).
- **Proposal (owner's voice; draft).** "Public data from the EIA, the CFTC, NOAA, ECMWF, Copernicus, Energinet and EirGrid." If I-07 links `supply-or-demand`, keep GIE and ENTSO-E.
- **Desk-seat value.** Every named source should be checkable from the page.
- **Effort.** 0.1 h.
- **Risk.** None.
- **Acceptance check.** Each source named in the line appears in at least one caption or linked repo on the page.
- **Rights impact.** None.
- **Implement in this run: no.** Owner's wording. Parked.

### I-12 Gallery charts on GitHub's dark theme

- **Problem.** The stocks chart has a dark variant; the 15 PNGs render as white panels on the dark theme. Not wrong, but uneven.
- **Proposal.** Nothing cheap: dark variants need each source repo to export a second theme through the shared style module, then `<picture>` wrappers here. Record it as a later house-style extension (a `theme="dark"` export in `paper_style`).
- **Desk-seat value.** Low.
- **Effort.** 3 h or more across repos.
- **Risk.** None.
- **Acceptance check.** Not applicable in this run.
- **Rights impact.** None.
- **Implement in this run: no.** Over budget and cross-repo. Parked.

## 3. Order for the implementer

Four items are marked yes. Work in `~/Projects/_improve/rikokardamow` on `improve/run-01`, one commit per item, no push, no `git add -A`, no other files touched, commit identity `git -c user.name=rikokardamow -c user.email=236246648+rikokardamow@users.noreply.github.com commit -m "..."` with the Co-Authored-By line the harness gives.

1. **I-09** `.gitignore`. Commit: "Ignore .env, scratch files and .DS_Store".
2. **I-05** `--check` in `build/build.py`. Run its acceptance checks against the stale state first (expect exit 1). Commit: "build.py --check: exit 1 when the EIA has a newer week than the README".
3. **I-01** Rebuild with the key read from `~/energy-forecasting/.env`, never echoed. Then `--check` must exit 0. Commit: "Stocks chart for the week ending 13 Nov 2026".
4. **I-04** Split the first-screen `<sub>` paragraph. Commit: "Findings before credits under the two top maps".

Then stop. Items I-02, I-03, I-06, I-07, I-08, I-10, I-11 and I-12 wait for the owner; each has one line in `PARKING.md`.
