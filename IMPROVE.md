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

## Round 2 (26 Nov 2026)

Read on 26 Nov 2026 at `5262098` on `improve/run-01` (8 commits ahead of `origin/main`, nothing pushed). `origin/main` is still `df45a6e`, so the public page still shows the 6 Nov stocks chart. `python3 -m unittest discover -s build/tests` passes (7 tests, all for `--check`). `EIA_API_KEY=… python3 build/build.py --check` (key read from `~/energy-forecasting/.env`, never printed) exits 1: `README is built for the week ending 13 Nov 2026; EIA has 20 Nov 2026. Run build/build.py.` A read-only refetch (in memory, cache not written) found 2,304 rows and no past value revised against the cache.

### (a) Re-triage of round 1

I-01, I-04, I-05 and I-09 are done and stay closed.

- **I-02, still the owner's call.** The public nordcast scorecard is unchanged since 31 Oct: 23 calls per horizon, on-time 9.5%. Its last commit is 14 Nov, figures only. The owner must say whether the record is running again or paused, and so whether README line 93 ("forecasts … every quarter-hour") stays in the present tense. The owner also decides whether the "Records" table goes in.
- **I-03, still the owner's call.** `~/Projects/earth-desk/src/earth_desk/colours.py:47-55` still uses red bins (`#e8432a`, `#c01f22`), and `earth-desk/paper/figures/t2ma_conus.png` (20 Nov) is byte-identical to the page's copy. A pixel scan finds red in 6.7% of that image and in no other gallery PNG. The owner must either authorise a run in earth-desk that redraws it with the `DIVERGING` scale already in `earth_desk/paper_style.py:174`, or drop or swap the map here in the meantime.
- **I-06, still the owner's call, and the draft is now wrong.** Its third bullet says the LightGBM challenger "has not beaten persistence on the live record". The public scorecard says the opposite: at 15 min, `lightgbm_v1` scores pinball +6.0 MW against persistence (90% CI +3.5 to +8.4; positive is better), and direction hit is 45.0% against 26.1%. That is on 20 calls with 8.3% on time. Do not paste that bullet. If the owner wants the three lines, bullet 3 has to be redrafted from the scorecard on the day, with the 20-call caveat.
- **I-07, still the owner's call.** `supply-or-demand` is still PUBLIC and not archived (pushed 14 Nov). The owner decides whether to link it, archive it or leave it.
- **I-08, still the owner's call.** `git ls-remote --heads origin` on 26 Nov still lists the six merged branches. Deleting them is a push.
- **I-10, still blocked; the block is another repo's build.** `~/energy-forecasting/.local/chartbook/book/` still ends at `2026-11-06`. `docs/chartbook/reference/A32…png` and `A17…png` are byte-identical to the page's copies, and `MANIFEST.json` carries the 6 Nov titles. The owner must run, or authorise, the 13 and 20 Nov chart-book builds in energy-forecasting. Once I-13 lands, the stocks chart will be two weeks ahead of "**What moved US crude this week:** … week ending 6 Nov 2026" (README line 23). The owner decides whether to change "this week" to "in the week ending 6 Nov" in the meantime, since that wording is theirs.
- **I-11, still the owner's call.** The tools line is the owner's wording, and it depends on I-07.
- **I-12, still parked.** It is cross-repo and 3 h or more. The owner decides whether the shared style module gets a dark export.

One round-1 note was wrong: I-01's Risk says "If the API call fails, the script falls back to the cache". It does not. `load()` (`build/build.py:115-124`) has no fallback, and an empty reply overwrites the cache (see I-17).

### (b) New items, ranked

#### I-13 Rebuild the stocks chart for the 20 Nov print

- **Why.** `--check` exits 1 on 26 Nov (above). The headline chart, caption, alt text, table and footer (README lines 37, 40, 51-56, 164) say 13 Nov. The EIA has published week ending 20 Nov: 418,906 kb.
- **Exact change.** Same command as I-01, run from the worktree root under uv's Python (or `python3` once I-16 lands): `EIA_API_KEY="$(sed -n 's/^EIA_API_KEY=//p' ~/energy-forecasting/.env | tr -d '"' | head -1)" env -u VIRTUAL_ENV uv run --no-project --python 3.12 python build/build.py`. Do not pass `--gallery`. Touch nothing by hand. If I-16 to I-19 are being implemented, do this last so one rebuild carries them all.
- **Acceptance.** Hand-worked from the five ISO-week-47 values 2021 to 2025 (433.111, 419.084, 449.664, 428.448, 426.929; sum 2,157.236): average 431.447; gap 418.906 − 431.447 = −12.541; change 418.906 − 417.797 = +1.109. The README table reads `| Stocks, week ending 20 Nov 2026 | 418.9 |`, `| Change on the week | +1.1 |`, `| Same week of 2025 | 426.9 |`, `| 2021 to 2025 average | 431.4 |`, `| Gap to that average | −12.5 |` and `| 2021 to 2025 range | 419.1 to 449.7 |`, plus the I-18 row if I-18 is in. The alt text reads `US commercial crude stocks are 13 mb below the five-year average: 418.9 mb in the week ending 20 Nov 2026, under the whole 2021 to 2025 range for the week.` The caption begins `*Figure: US commercial crude stocks are 13 mb below the five-year average.` The footer says `last built for the week ending 20 Nov 2026`. `tail -1 build/data/wcestus1.csv` is `2026-11-20,418906`, with 2,305 lines. Both SVGs parse with `xml.dom.minidom`. `--check` exits 0 with `current: week ending 20 Nov 2026`. `git diff --stat` lists only `README.md`, the two SVGs and the cache (plus `build/data/wcestus1.meta.json` if I-19 is in). If the EIA has a newer week by the time this runs, take the script's own printout, re-derive the five values the same way and record them in the Status line.
- **Risk.** Low. "Under the whole range" holds by only 0.18 mb (418.906 against the 2022 low of 419.084), so a later revision could flip that clause. That is a reason to keep the script's wording rule, not to hand-edit. Publishing is a push and stays the owner's call.
- **Implement in this run: yes.**
- Status: done in a86b332. Run last, after I-16 to I-19, with the key read by name from `~/energy-forecasting/.env` (never printed): `--check` exited 1 first (`README is built for the week ending 13 Nov 2026; EIA has 20 Nov 2026.`), then one keyed `env -u VIRTUAL_ENV uv run --no-project --python 3.12 python build/build.py` (no `--gallery`; printed `US commercial crude stocks are 13 mb below the five-year average. 418.9 mb, week ending 20 Nov 2026.`, and no revision note, so no past value differed), then `--check` exited 0 with `current: week ending 20 Nov 2026`. Every acceptance value matched with no change to my hand-work (week-47 values 433.111, 419.084, 449.664, 428.448, 426.929; average 431.447; gap -12.5; change +1.1): the table reads 418.9, +1.1, -2.2 (I-18 row), 426.9, 431.4, -12.5, `419.1 to 449.7`; alt text and caption say 13 mb and 20 Nov 2026; footer says the week ending 20 Nov 2026. The caption ends `week ending 20 Nov 2026, as retrieved 2026-11-26 19:38 UTC.*` (matches the `as retrieved` regex). `tail -1 build/data/wcestus1.csv` is `2026-11-20,418906`, 2,305 lines. Both SVGs parse with `xml.dom.minidom`. A second, keyless rebuild left README, both SVGs, the cache and the meta file byte-identical (sha256 compared); in a temp copy with the meta file deleted the caption ends `week ending 20 Nov 2026.*`. `git diff --stat` lists only README.md, the two SVGs and the cache, plus the new `build/data/wcestus1.meta.json`. 40 tests OK under /usr/bin/python3 3.9.6 and uv 3.12.15. Note: the README clause `under the whole 2021 to 2025 range` holds by 0.178 mb (418.906 against 419.084), as the Risk says. Line 23 ("What moved US crude this week ... week ending 6 Nov 2026") is the owner's wording and is untouched; it is now two weeks behind the chart (I-10). Nothing is pushed.

#### I-14 The stocks chart breaks at the turn of the year

- **Why.** Two failures, both reproduced with synthetic prints appended to the real cache:
  (a) The print for the week ending **1 Jan 2027** falls in ISO week 53 of 2026 (`date(2027,1,1).isocalendar()` is `(2026, 53, 5)`). `by_week` drops week 53 (`build/build.py:132-137`), and `stats` clamps to week 52 (`:144`). The 2026 line and its dot therefore end at the 25 Dec value while the label says the 1 Jan value. With 25 Dec at 420.0 and 1 Jan at 410.0, the SVG has `<circle cx="413.3" cy="190.8">` (the y of 420.0) beside the label `2026 · 410.0 mb`. The cache already holds three earlier week-53 prints (2010-01-01, 2016-01-01, 2021-01-01) that were dropped the same way.
  (b) The print for the week ending **8 Jan 2027** is week 1, so the dot sits at `x0 = 43.2`. The label is `text-anchor="middle"` at x 43.2 (`:379-382`), so about half of `2027 · 405.0 mb` lands left of the plot, 2.6 pt above the `400` tick label (x 39.2, y 218.5 against the label's y 215.9).
- **Exact change** in `build/build.py`:
  1. In `by_week`, keep every ISO week (delete `if week <= 52:`) and change the docstring to "ISO weeks 1 to 53".
  2. In `stats`, use `cmp = min(week, 52)` for the five-year list and for `last_year`, and keep `"week": week`.
  3. In `chart`, use `prior = [(w, v) for w, v in sorted(weeks.get(last, {}).items()) if w <= 52]` and `n = 53 if 53 in weeks.get(year, {}) else 52`. `X(w)` becomes `x0 + (w - 1) / (n - 1) * (x1 - x0)`, and the month-tick test becomes `X(1) <= X(start) <= X(n)`. The band stays on weeks 1 to 52.
  4. Place the latest-print label with `anchor, lx = ("start", dx + 3) if dx - x0 < 30 else ("end", dx - 3) if x1 - dx < 30 else ("middle", dx)`, and write `x="{lx:.1f}" text-anchor="{anchor}"`.
  Add `build/tests/test_year_turn.py`. It builds series from the cached CSV cut at 13 Nov 2026 and appends the synthetic prints 20 Nov 418,906; 27 Nov, 4, 11 and 18 Dec 418,000 each; 25 Dec 420,000; 1 Jan 2027 410,000; 8 Jan 2027 405,000.
- **Acceptance** (values from a scratch run of exactly this change):
  - Cut at 13 Nov: both SVGs are byte-identical to the committed ones (sha256 light `90e94441…881a44b0`, dark `0644a267…88b095ed`). Week-53 handling and label placement change nothing mid-year.
  - Cut at 1 Jan 2027: `stats` gives week 53, value 410.0, avg 421.6102 (week-52 values 417.851, 420.646, 431.065, 415.601, 422.888; sum 2,108.051) and last_year 422.888. The circle is at `(413.3, 207.6)`, which equals the last point of the 2026 path. The label is `text-anchor="end"`, x 410.3.
  - Cut at 25 Dec: the circle is at `(413.3, 190.8)` and the label is `end` anchored.
  - Cut at 8 Jan 2027: week 1, avg 423.8012, last_year 419.056; the circle is at `(43.2, 205.9)`, and the label is `text-anchor="start"`, x 46.2.
  - In every case the circle equals the last coordinate of the current-year path.
- **Risk.** Low. In the one build a year that lands on ISO week 53, the table's "Same week of 2025" is 2025's week 52. Say so in the `stats` comment. 2020's week 53 is kept in `weeks` but never enters a 2021-onwards span.
- **Implement in this run: yes.**
- Status: done in e27f33d. Reproduced first: with the new `build/tests/test_year_turn.py` (5 tests) and the old code, the 1 Jan 2027 cut gave week 52 and the 25 Dec and 8 Jan labels stayed `middle`. After the change the item's values all hold: 1 Jan 2027 is (2026, week 53), value 410.0, avg 421.6102 (week-52 values 417.851, 420.646, 431.065, 415.601, 422.888 re-read from the CSV), last_year 422.888, circle (413.3, 207.6) equal to the path end, label `end` at 410.3; 25 Dec circle (413.3, 190.8), `end`; 8 Jan 2027 week 1, avg 423.8012 (413.298, 439.607, 432.403, 414.642, 419.056), last_year 419.056, circle (43.2, 205.9), label `start` at 46.2; dark theme dot also equals the path end. The 13 Nov cut still hashes to the committed SVGs (golden test from I-15). 21 tests OK under /usr/bin/python3 3.9.6 and uv 3.12.15; keyless rebuild leaves README and SVGs unchanged. It fires on the release of about 6 to 7 Jan 2027.

#### I-15 Tests for the numbers the page publishes

- **Why.** The only tests (`build/tests/test_check.py`) cover `--check`. No test covers `by_week`, `stats`, `signed`, `headline`, `where_in_range`, `table` or `chart`, which make every number in README lines 37 to 56.
- **Exact change.** Add `build/tests/test_numbers.py`, standard library only, with no network (patch `urllib.request.urlopen` to raise). It reads `build/data/wcestus1.csv` directly and cuts it at a fixed date, so later prints do not break it. Cases:
  1. Cut at 13 Nov 2026: week 46; value 417.797; change 3.380; last_year 424.155; avg 433.6372, hand-worked from 434.020 + 431.665 + 448.054 + 430.292 + 424.155 = 2,168.186, divided by 5; lo 424.155; hi 448.054 (`assertAlmostEqual`, places=4). `table(s).splitlines()[2:]` equals README lines 51-56 at `5262098` exactly. `headline` gives `…16 mb below…`, and `where_in_range` gives `under the whole 2021 to 2025 range for the week`.
  2. Cut at 6 Nov 2026: change 4.657 (414.417 − 409.760, which agrees with the waterfall caption's "built 4.7 mb"); avg 433.008; table rows `414.4`, `+4.7`, `427.6`, `433.0`, `−18.6` and `427.6 to 439.4`; headline `…19 mb below…`.
  3. `signed`: 0.04 → `0.0`, −0.04 → `0.0`, 3.38 → `+3.4`, −15.8372 → `−15.8` (U+2212).
  4. `headline`: value = avg − 1.4 gives `…in line with…`; avg − 1.6 gives `…2 mb below…`. `where_in_range` with value equal to lo gives `inside the …`.
  5. Golden SVGs: `chart()` on the 13 Nov cut hashes to the two sha256 values in I-14.
- **Acceptance.** `python3 -m unittest discover -s build/tests` passes under the machine's `/usr/bin/python3` (3.9.6, after I-16) and under uv's 3.12. Changing `"avg": sum(five) / len(five)` to divide by 4 makes cases 1, 2 and 5 fail, so revert it after confirming.
- **Risk.** None. The tests pin cut dates, not the moving cache tail.
- **Implement in this run: yes.**
- Status: done in 4fc1205. `build/tests/test_numbers.py`, 7 tests, no network (urlopen patched to raise), cut dates pinned. Every hand-worked value in the item matched the code first time (13 Nov: avg 433.6372, change 3.380, lo 424.155, hi 448.054; 6 Nov: change 4.657, avg 433.008, table rows as listed; both golden sha256 values equal the committed SVGs). Mutation check: with `"avg": sum(five) / 4`, 4 tests failed (13 Nov numbers, 13 Nov table, 6 Nov, golden SVGs); reverted. After: 16 tests OK under /usr/bin/python3 3.9.6 and uv 3.12.15.

#### I-16 The documented command crashes on this machine's `python3`

- **Why.** The docstring (`build/build.py:5-7`) says `python3 build/build.py`, but `/usr/bin/python3` is 3.9.6. `itertools.pairwise` (`:255`) only exists from 3.10, so a rebuild from a clean copy dies with `AttributeError: module 'itertools' has no attribute 'pairwise'` inside `chart()`. With a key set, `load()` has already rewritten the cache by then, so the run leaves a new cache beside old SVGs and an old README.
- **Exact change.** Change `:255` to `for a, b in zip(labels, labels[1:]):`. Drop `import itertools` if nothing else uses it. Change `:13` to "runs on any Python 3.9 or later".
- **Acceptance.** Already tried on a scratch copy: `env -u EIA_API_KEY /usr/bin/python3 build/build.py` exits 0 and writes `stocks-light.svg`, `stocks-dark.svg` and `README.md` byte-identical to the committed ones, the same as uv's 3.12. `python3 -m py_compile build/build.py` passes.
- **Risk.** None. The dicts are mutated in place exactly as before.
- **Implement in this run: yes.**
- Status: done in 8e5ef88. Reproduced first: `python3 -m unittest discover -s build/tests` under /usr/bin/python3 3.9.6 failed with `AttributeError: module 'itertools' has no attribute 'pairwise'` (new `build/tests/test_dodge.py`, 2 tests). After the change: 9 tests OK under 3.9.6 and under uv 3.12.15; `py_compile` passes; keyless `/usr/bin/python3 build/build.py` exits 0 and leaves README and both SVGs unchanged (`git status` shows only `build/build.py` and the new test).

#### I-17 A failed or short EIA reply can wipe the committed cache

- **Why.** `load()` (`build/build.py:117-124`) writes whatever `fetch()` returns straight over `build/data/wcestus1.csv`. Mocking `fetch` to return `[]` leaves the cache with 1 line (the header), and then `stats` raises `IndexError: list index out of range`. A truncated reply would silently shrink the series that the chart and the table come from.
- **Exact change.** In `load()`, read the existing cache first. If `fetch` returns no rows, fewer rows than the cache, or a last date earlier than the cache's, `sys.exit("EIA returned N rows to D; the cache has M to E. Cache kept, nothing written.")`, with no key in the message. Otherwise write to `wcestus1.csv.tmp` and `Path.replace` it onto the cache. Print `k earlier weeks differ from the cache (revised by the EIA)` when k > 0, so a revision is seen, not silently absorbed.
- **Acceptance.** These cases go in `build/tests/test_load.py`, with `build.CACHE` patched to a temp copy and `fetch` mocked:
  - `[]`: `SystemExit`, and the cache's sha256 is unchanged.
  - cache minus its last row: `SystemExit`, cache unchanged.
  - cache plus `(2026-11-20, 418906)`: returns 2,304 rows, the last line is `2026-11-20,418906`, and nothing about revisions is printed.
  - the same plus one changed past value: prints `1 earlier week differs…` and writes.
  - No `.tmp` file is left behind in any case.
- **Risk.** Low. A real EIA series restatement that drops rows would need a manual override (delete the cache, then rebuild). Say so in the exit message.
- **Implement in this run: yes.**
- Status: done in 8bbf7d4. Problem confirmed from `load()` before coding (it wrote `fetch()`'s result straight over the cache). `build/tests/test_load.py`, 8 tests, written first: 5 failed against the old code, all 8 pass after. Cases: empty reply, reply without the last row, same length but older end (all `SystemExit`, cache sha256 unchanged, no key in the message); cache plus 2026-11-20 returns 2,304 rows, last line `2026-11-20,418906`, no revision note; one changed past value prints `1 earlier week differs from the cache (revised by the EIA)`; two print the plural; no cache yet writes a fresh one; keyless load reads and writes nothing; no `.tmp` left in any case. The tests use a temp copy of the cache cut at 13 Nov (2,303 rows), so they do not move when the real cache grows. 29 tests OK under /usr/bin/python3 3.9.6 and uv 3.12.15.

#### I-18 Put the seasonal benchmark for the weekly change in the table

- **Why.** The traded WPSR number is the weekly change. The page's own record is benchmarked against the same-week seasonal change (README line 61; round-1 I-02). The table (`build/build.py:484-494`) gives the change (+3.4) but no benchmark, so a desk reader cannot tell a build from a seasonal build. This is desk-seat question 2 (a number the market trades around) and question 3 (a named benchmark) on the page's one live chart.
- **Exact change.** In `stats`, add `norm_change`: the mean over the five comparison years of `weeks[y][cmp] − weeks[y][cmp − 1]`. For `cmp == 1`, use `weeks[y][1] − weeks[y − 1][max(weeks[y − 1])]`. If any year lacks either week, use `None`. In `table`, add the row `(f"{first} to {last} average change, same week", signed(norm_change) if norm_change is not None else "n/a")` straight after "Change on the week". Do not change the headline or caption.
- **Acceptance.** Add these to `test_numbers.py`:
  - Cut at 13 Nov (week 46): changes 1.017, −3.690, 8.700, 0.545, −3.426; mean 0.6292, so the row reads `+0.6`.
  - Cut at 20 Nov (week 47): changes −0.909, −12.581, 1.610, −1.844, 2.774; sum −10.95; mean −2.19, so the row reads `−2.2`. Next to `+1.1`, that is a build 3.3 mb above the seasonal norm.
  - The synthetic 8 Jan 2027 cut from I-14 (week 1, years 2022 to 2026): −4.553, 18.961, 1.338, −0.959, −3.832; mean 2.191, so the row reads `+2.2`.
- **Risk.** Low. It adds one public number, mechanically derived from public-domain data and making no claim about the owner's record. 2020 never enters a span from 2021 on. In a week-53 build the benchmark is the week-52 change; that is noted in the code.
- **Implement in this run: yes.**
- Status: done in 9e26e09. Hand-worked values re-derived from the CSV as consecutive-print differences (an independent definition) and all matched the item: 13 Nov 0.6292 (+0.6), 20 Nov -2.19 (-2.2; tested on the 13 Nov cut plus the real 418,906 print, so the test does not depend on the cache tail), 8 Jan 2027 2.191 (+2.2). Added from my own working: 6 Nov 2026 week 45, -2.101, -5.400, 3.592, 2.089, 6.413, mean 0.9186 (+0.9); week-53 build (1 Jan 2027) week-52 changes -2.144, 1.694, -5.503, -1.178, -1.934, mean -1.813 (-1.8); missing year gives `n/a`. The seven-row table tests replace the six-row ones from I-15 (the I-15 table tests were updated, not loosened). The row is in the script only: README is rebuilt in I-13. 33 tests OK under /usr/bin/python3 3.9.6 and uv 3.12.15.

#### I-19 The caption's "as of" is the week end, not the data vintage

- **Why.** The caption (`build/build.py:474-481`, README line 40) ends `as of 2026-11-13`, which is the period end. House rule 7.1 puts the vintage in "as of" (`as of 2026-11-04 10:30 ET`) and says never invent a release time. The chart book does this (`A32…tex`: `as of 2026-11-12 12:00 ET`). The script never records when it fetched, so it cannot state a true vintage.
- **Exact change.** After a successful `fetch` in `load()`, write `build/data/wcestus1.meta.json` with sorted keys: `{"last_period": "YYYY-MM-DD", "retrieved_utc": "YYYY-MM-DDTHH:MMZ", "rows": N, "series": "WCESTUS1"}`. `caption()` reads it. If `last_period` equals `s["date"]`, the source clause ends `Source: U.S. EIA, Weekly Petroleum Status Report, Table 4 (WCESTUS1); public domain; week ending 20 Nov 2026, as retrieved 2026-11-26 14:05 UTC.*`. If the file is missing or does not match, it ends `…; public domain; week ending 20 Nov 2026.*`, with no time at all. A keyless rebuild never touches the meta file.
- **Acceptance.**
  - After a keyed build, the caption matches `as retrieved \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC\.\*$`.
  - A second, keyless rebuild leaves `README.md`, both SVGs and the meta file byte-identical, which satisfies the house rule that output is identical between runs.
  - In a temp copy with the meta file deleted, the caption ends `week ending 20 Nov 2026.*`.
  - A unit test covers both branches with a patched path.
- **Risk.** Low. It changes script-written caption text only, not the owner's prose.
- **Implement in this run: yes.**
- Status: done in bb644f2 (script and unit tests). `build/tests/test_meta.py`, 7 tests written first (6 failed or errored against the old code): a keyed load writes `wcestus1.meta.json` with sorted keys (`last_period`, `retrieved_utc`, `rows`, `series`) using a mocked clock; the caption ends `...Table 4 (WCESTUS1); public domain; week ending 20 Nov 2026, as retrieved 2026-11-26 14:05 UTC.*` when the meta matches the week, and `...; public domain; week ending 20 Nov 2026.*` when the file is missing, for another week, or unreadable; a keyless load never creates or touches it; a refused reply writes none. The source clause now reads `U.S. EIA, Weekly Petroleum Status Report, Table 4 (WCESTUS1)` exactly as this item specifies (it said `US Energy Information Administration ... series WCESTUS1` before). The README is not rebuilt here: the keyed build, the `as retrieved` regex check on the README and the keyless byte-identity check are done in I-13. 40 tests OK under /usr/bin/python3 3.9.6 and uv 3.12.15.

### Order for the implementer

Work in `~/Projects/_improve/rikokardamow` on `improve/run-01`, one commit per item, with the commit identity from section 3. No push, and no `git add -A`.

1. I-16
2. I-15, which locks the current numbers
3. I-14
4. I-17
5. I-18
6. I-19
7. I-13 last: one keyed rebuild, then `--check` must exit 0

Run `python3 -m unittest discover -s build/tests` under `/usr/bin/python3` and under uv's 3.12 before each commit. Stop after that. Nothing in round 2 needs an owner decision. The owner's calls are the round-1 items above, plus the push.
