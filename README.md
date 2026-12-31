# New Zealand Lift-Served MTB Parks

**5 parks · 3 regions · Bay of Plenty, Canterbury, Otago**
Part of [postmillenniumrenaissance.com](https://postmillenniumrenaissance.com)

Last update: December 2026.

## What this tool does

A single-file interactive guide to every mountain bike park in New Zealand where a chairlift or gondola carries your bike up. It is built from the [Canada lift-served parks guide](https://github.com/postmillennium-MTB/Canada-mtb-parks) and shares its layout, themes and much of its code with the other PMR park guides (see Sister guides below).

- Region-by-region park cards: vertical, trails, season, lift, badges, a data line showing how well each card's figures are verified, when they were last checked and the sources behind them, and New Zealand's coat of arms with the crown in the bottom-right corner (36 px tall like the state, provincial and country badges in the other guides; New Zealand's regions have no official flags). It is stored inside the page as a small WebP in `NZ_BADGE` (about 4.5 KB), so nothing is loaded from the network
- Picking a park in the Mountain tab's mosaic shows the same coat of arms on the card under the chart
- Map of New Zealand with region-coloured park pins and shaded terrain, built into the file (no tile server)
- **Card buttons**, the same three the Patent Atlas and Europe guide cards carry: a heart to save the park to Favorites (kept in this browser only, under `pmr-nz-parks-favorites`), share (copies a link that opens the guide at that park's card, `#park=<slug>`) and copy (copies the park's name, town, vertical and trails, with the link). Once a park is saved, a **Favorites** button appears beside the region menu and shows only the saved parks.
- **Stats** view: rank the parks by vertical drop or trail distance, or filter by badge
- **Mountain** view, six styles picked from an icon grid (two rows of three) and remembered on the device:
  - **Spike map** (default): a tilted map with a spike rising from each park, spike height = vertical drop. All of New Zealand or a Southern Alps close-up, with a tilt slider. Zoom with a pinch, the + and − buttons or Ctrl + scroll; once zoomed, drag to move around. Zoomed in, the spikes keep their size and spread apart, so a crowded cluster can be told apart.
  - **Summit crown**: a ring of peaks, one per park, grouped by region from west to east, or sorted tallest first.
  - **Classic**: pick parks and see their vertical drop as a skyline (the shared peak chart, unchanged).
  - **Ridgeline**: one ridge per region, north at the back; each peak is a park, placed west to east. Scrolls sideways on phones.
  - **Region columns**: a dot per park in a column per region, with a bar at the median.
  - **Region mosaic**: a tile per park sized by its vertical, grouped by region. Published verticals don't all measure the same thing, and the chart says so.
  Every style but Classic follows the search and region filter, and draws every park on one shared scale. Their code is the same block in all four PMR park guides; only the `MV` settings object above it differs.
- Metric / Imperial / Both units, search, region filter, share button
- "Other bike parks:" row under the title, with flag links to the USA, Canada and Europe guides
- Four colour schemes, named for New Zealand landscapes: Southern Alps (light, the default), Fiordland (blue), Pōhutukawa (red-brown) and Kauri (green)

Open `index.html` in any modern browser. No server, build step or install. For GitHub Pages: Settings → Pages → Deploy from a branch → `main` / root.

## The five parks

| Region | Park | Lift | Vertical | Data |
|---|---|---|---|---|
| Otago | Skyline Queenstown | Gondola | 450 m | ◐ Partly verified |
| Otago | Coronet Peak Bike Park | Coronet Express chair + gondola | 462 m | ◐ Partly verified |
| Otago | Cardrona Bike Park | Chondola + Whitestar Express | 345 m | ◐ Partly verified |
| Canterbury | Christchurch Adventure Park | 1.8 km chairlift | 435 m | ◐ Partly verified |
| Bay of Plenty | Skyline Rotorua MTB Park | Gondola | 200 m | ✓ Verified |

**Skyline Rotorua ends its mountain biking on 25 March 2027** (Skyline's own announcement). It carries the *Closing 2027* badge. When it closes, change its badge to `closed`, its note and its row under "Closed parks"; the park count and the story text update themselves.

## Data source and confidence

Every figure comes from the park's own website, checked on 31 December 2026, except where a park doesn't publish one. Each card names its sources.

| Tier | Shown as | Meaning |
|---|---|---|
| `v` | ✓ Verified | Every figure on the card is from the park's own website |
| `m` | ◐ Partly verified | Some figures come from secondary sources or conflict between the park's own pages; the card's note says which |
| `l` | ○ Draft | The park exists and has a lift for bikes; figures still being researched |

Where figures come from secondary sources:

- **Skyline Queenstown:** the uplift page gives the vertical as both 450 m and 480 m; 450 m is shown. Trail count (45) is the Queenstown Mountain Bike Club's and distance (40 km) is from Queenstown NZ, the tourist office; the uplift page gives neither.
- **Coronet Peak:** 462 m is the ski area's vertical from NZSki's 2026 media kit; the bike park doesn't publish its own. No trail distance is published.
- **Cardrona:** trail count (~24) and distance (~25 km) are from Singletracks (2019, updated 2021); Cardrona publishes neither. The distance shows with a ~.
- **Christchurch Adventure Park:** 435 m vertical (1,427 ft) is from the government's funding sheet for the park. The park says "over 40" trails; no distance is published.

Trail distance shows "—" where a park doesn't publish one, and those parks sort last on the Stats tab. The guide never guesses a figure.

## Closed parks

No park in this guide has closed yet. One has announced its last day.

<!-- CLOSED-PARKS:BEGIN -->
**Closed parks stay on record** (Jon's rule, December 2026). A park that closes keeps its card,
marked Closed, and gets a row here with the date, what closed and a source. Rows are never deleted:
a park that reopens or changes its name moves to the last table. `tools/check-closed-parks.py`
runs on GitHub after every change and fails if a park goes missing from these tables or from the
guide. The check reports the problem; it can't stop a change made directly on `main`, so fix a red
result when it appears.

#### Closed or paused, still on the guide

| Park | Location | Status | Since | What closed | Coming back? | Source |
|---|---|---|---|---|---|---|
| Skyline Rotorua MTB Park | Rotorua, Bay of Plenty | Closing | 25 March 2027 | Daily mountain biking and the trails; the pump, slopestyle and dual slalom tracks stay for now | No | [Skyline announcement](https://rotorua.skyline.co.nz/things-to-do/mountain-bike-park-rotorua/announcement/) |

#### Closed, no card on the guide

| Park | Location | Since | What closed | Source |
|---|---|---|---|---|

#### Reopened, renamed or removed

| Park | What happened |
|---|---|

<!-- CLOSED-PARKS:END -->

## What this tool does not do

- **Shuttle-only riding is excluded**, however good the descent. The test is "does a chairlift, gondola or funicular carry bikes up to dedicated downhill trails", never "does the operator call it a bike park".
- **Whakapapa (Mt Ruapehu) is excluded.** The Sky Waka gondola runs in summer, but the operator says downhill biking isn't allowed because national park bylaws limit bikes to formed roads.
- **Mt Hutt is excluded.** Its website lists no summer operation.
- **No road-trip planner.** The Canada guide's road-trip mode was removed; New Zealand would need its own road network baked in.
- **English only.** Every text field keeps the `{en: …}` shape of the Canada guide, so a second language (te reo Māori, say) can be added later without rewriting the data.
- **No Loam Pass badge.** Loam Pass covers North America only.
- Park pins are placed approximately.

## Badges

| Badge | Meaning |
|---|---|
| ⏳ Closing 2027 | Operating now, with an announced end date for mountain biking |
| 🚫 Closed | Not operating this season, temporarily or for good |
| 🚧 Coming soon | Announced, not yet open |
| ⚡ New | Opened or debuted in the latest season |
| 🏁 Crankworx | Hosts a Crankworx World Tour stop (Christchurch 18–21 Feb 2027, Rotorua 10–14 Mar 2027) |

The list and its order live in `BADGE_ORDER`; labels and descriptions in `T.en.badges` / `T.en.badgeDesc`.

## How park cards are written

The standard for all four PMR park guides (USA, Canada, New Zealand and Europe), set by the
author in December 2026. It applies to new and rewritten cards. All five cards here were rewritten to it on
31 December 2026.

**Voice.** The author's own, "redfoxrun" (their Pinkbike handle): plain, short, data-first
sentences that say what is not known. Never invent ride experiences, and never write as if the
author rode somewhere unless they say so.

**What makes a park different.** Cover what applies and skip what doesn't:

- the nearest big city, and how far it is in a straight line
- **Funiculars and easyLOOP systems: call them out in almost every case.** Funiculars above all,
  because they are relatively unique. An easyLOOP is a tow hook that lets a drag lift pull bikes
  by the stem. Mention any other lift only when it's worth knowing about
- a well-known racer from the town or the area
- bike and component makers, and notable residents, near the park, in the region, or
  elsewhere in New Zealand. Not every park will have one, so leave this out when nothing fits
- races, festivals and local history or geography

**Sources.** Every claim needs one that can be checked. If there is none, leave the claim out.

## Working with Claude on this file

- All data sits in one block at the top of the script: `THEMES`, `BADGE_ORDER`, `T` (all interface text), `PARKS`, `PROVINCES`. Logic follows.
- **Adding a park** is one entry in `PARKS`. Give it `conf`, `checked` and `sources`. Counts, the hero pills, the story text, the map and both charts update themselves.
- **Regions** are in `PROVINCES`. The name is kept from the Canada guide on purpose (also `park.province`, `provColor`…) so fixes port between the two files without a rename. Read "province" as "region".
- **Map outlines** (`NZ_LAND_GEO`) are Natural Earth 1:10m regions, simplified. Rebuild with `python3 -I tools/build_geo.py nz_adm1.json out.json 0.004 3` from Natural Earth's `ne_10m_admin_1_states_provinces` filtered to New Zealand.
- **Terrain shading** (`NZ_RELIEF`) is a 700 px WebP hillshade embedded as base64 (about 230 KB of the file), placed over the exact `MAP_HOME` box. Rebuild it from the zoom-7 Terrarium tiles of Mapzen/Tilezen Terrain Tiles on AWS Open Data: run `python3 -I tools/build_relief.py --list 7` for the 40 tiles to fetch from `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png` into a folder, then `python3 -I tools/build_relief.py <folder> relief.webp`, and paste the base64 of `relief.webp` into `NZ_RELIEF`. If `MAP_HOME` changes, change the box at the top of the script to match. Strength is `.map-relief { opacity }` in the CSS.
- **The peak chart** (`renderPeakChart`) is byte-identical in all four PMR park guides. Change it in all four or none.
- **Mountain tab styles** (every style but Classic, and the icon grid) are one block marked `MOUNTAIN TAB STYLES (shared)`, the same in all four PMR park guides. What is New Zealand's own sits in the `MV` settings object just above it: the map frames (`frames`, in degrees; south is negative), the land shapes, colours, wording and how a park card opens. Change the shared block in all four guides or none, then run `tools/check-shared.py` (see Sister guides). `CLAUDE.md` has the same rules for Claude.
- **Clustering differs from the Canada and USA guides.** Their rule is "every park its own dot from the opening zoom". Here Skyline Queenstown and Coronet Peak are ~13 km apart, so the three Queenstown-area parks show as one numbered bubble until zoom 9. Tap the bubble or the Otago button to separate them.
- Park text is injected without escaping. That's fine while this file is the only source; escape it if data ever comes from a form or feed.

## Sister guides

This guide is one of four PMR lift-served bike park guides. Each one is its own repo
with its own single `index.html`, and each links to the other three from the
"Other bike parks:" flag row under its title.

| Guide | Repo | Live page |
|---|---|---|
| USA | `postmillennium-MTB/USA-bike-parks` | postmillenniumrenaissance.com/parks-us/ |
| Canada | `postmillennium-MTB/Canada-mtb-parks` | postmillenniumrenaissance.com/parks-ca/ |
| New Zealand | `postmillennium-MTB/kiwi` | postmillenniumrenaissance.com/kiwi/ |
| Europe | `postmillennium-MTB/euro` | postmillenniumrenaissance.com/euro/ |

Nothing is shared at runtime. These blocks are copied into every guide and must stay
identical:

- **Mountain tab styles:** everything between `MOUNTAIN TAB STYLES (shared)` and
  `END MOUNTAIN TAB STYLES` (the icon grid and every chart but Classic), and its styles
  between `MOUNTAIN STYLE GRID CSS (shared)` and `END MOUNTAIN STYLE GRID CSS`. Each guide
  sets its own frames, colours, groups and data hooks in the `var MV = {...}` object just
  above the script block, never inside it.
- **Classic peak chart:** `function renderPeakChart`. Each guide only supplies the items.
- **"Other bike parks:" flag row:** the styles between `SISTER GUIDES ROW STYLES (shared)`
  and `END SISTER GUIDES ROW STYLES`, and the markup between `SISTER GUIDES ROW (shared)`
  and `END SISTER GUIDES ROW`. Each guide sets the five `--sg-*` colours and hides its own
  flag outside the block. The flags are drawn inline, so they need no image files.
- **`tools/check-shared.py`**, the script that compares all of the above.

The rule: change a shared block in all four guides or in none. After a change, run
`python3 -I tools/check-shared.py` from any one repo with the other three cloned next to
it, or add `--github` to compare what is on GitHub. It prints OK for each block or shows
the lines that drifted. A new feature that every guide should get belongs in a shared
block, with the per-guide settings kept outside it.

**Same inclusion rule in all four, and the same "What counts?" list:**

- Chairlifts: yes
- Gondolas: yes
- Surface lifts (drag lifts such as T-bars and platters, marked with the Surface Lift badge): yes
- Funiculars: yes
- easyLOOPsystem (a tow hook that lets a drag lift pull bikes by the stem): yes, with its own badge in Europe and Canada
- Shuttles: no

A park is in when one of the "yes" lifts carries bikes up to dedicated downhill trails. Pump
tracks and skills parks are out, whatever the operator calls them, and so is shuttle-only
riding (a park that is mostly lift-served and shuttles one lower section stays in). Each guide
states the rule on the page (USA and Canada in the footer, in French too in Canada; New Zealand
and Europe in the note above the map), so a change to the rule goes into all four.

The USA and Canada guides also share the cross-border road-trip data. Their `tools/`
folders are identical: `install-road-network.py` writes the same `NA_ROADS` road network
into both pages, and `sync-other-parks.js` copies each country's parks into the other
guide's road trips.

**Possible later move:** keep one master copy of each shared block and have a small
script copy it into the four pages before upload. That ends the hand copying, but it adds
a build step to a workflow that today is "replace `index.html` in GitHub's web UI". Not
done yet; until then the drift check is the safeguard.

## To do

- **Icons.** The repo has no `favicon.ico`, `favicon-32x32.png` or `apple-touch-icon.png` yet (the Canada set is moose antlers). The page and its link preview already point at those three names.
- **Canonical link.** The PMR site page is live at postmillenniumrenaissance.com/kiwi/, but the canonical link, link preview and Share button still point at the GitHub Pages copy (`postmillennium-mtb.github.io/kiwi/`). To point them at the site page, change `canonical`, `og:url` and `SHARE_URL` together.

## Credits

Built with Leaflet.js (BSD 2-Clause) and Leaflet.MarkerCluster (MIT). Map outlines and place names from Natural Earth (public domain). Terrain shading from Terrain Tiles on AWS Open Data (Mapzen/Tilezen), whose New Zealand elevation comes from LINZ (CC BY 4.0), with SRTM, GMTED2010 and ETOPO1. Background patterns adapted from US Design Patents No. 12,657 and No. 268,339, both expired. Fonts from Google Fonts (the one outside request).

## Icons

When the guide needs a new icon, look in these sets first, in this order, so new icons match the line style of the ones already here (24 px grid, 2 px stroke, round ends, `currentColor`):

- **Lucide** (lucide.dev, ISC License): the first choice; most of this guide's icons come from it.
- **Tabler Icons** (tabler.io/icons, MIT License): when Lucide has nothing suitable. The Europe guide's Eiffel Tower mark is Tabler's `building-eiffel-tower`.
- **Google Material Symbols** (fonts.google.com/icons, Apache License 2.0): when neither has it. Pick the Outlined style at a weight close to the 2 px stroke.

Paste the icon into the file as inline SVG (nothing loaded from the network) and keep a one-line comment naming the set, the icon and its license.

## License

© 2026 Post Millennium Renaissance. All rights reserved. Patent documents and third-party images are not covered.

Earlier copies: versions of this repository published before this notice were offered under the PolyForm Noncommercial License 1.0.0. Copies already obtained under that license keep the rights it gave them. See `LICENSE`.
