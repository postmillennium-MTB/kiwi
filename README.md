# New Zealand Lift-Served MTB Parks

**5 parks · 3 regions · Bay of Plenty, Canterbury, Otago**
Part of [postmillenniumrenaissance.com](https://postmillenniumrenaissance.com)

Last update: December 2026.

## What this tool does

A single-file interactive guide to every mountain bike park in New Zealand where a chairlift or gondola carries your bike up. It is built from the [Canada lift-served parks guide](https://github.com/postmillennium-MTB/Canada-mtb-parks) and shares its layout, themes and code, so a fix in one can be copied to the other.

- Region-by-region park cards: vertical, trails, season, lift, badges, and a data line showing how well each card's figures are verified, when they were last checked and the sources behind them
- Map of New Zealand with region-coloured park pins and shaded terrain, built into the file (no tile server)
- **Stats** view: rank the parks by vertical drop or trail distance, or filter by badge
- **Mountain** view, three styles picked with the Style buttons and remembered on the device:
  - **Spike map** (default): a tilted map with a spike rising from each park, spike height = vertical drop. All of New Zealand or a Southern Alps close-up, with a tilt slider.
  - **Summit crown**: a ring of peaks, one per park, grouped by region from west to east, or sorted tallest first.
  - **Classic**: pick parks and see their vertical drop as a skyline (the shared peak chart, unchanged).
  Spike map and Summit crown follow the search and region filter, and draw every park on one shared scale. Their code is the same block in the Canada, USA and New Zealand guides; only the `MV` settings object above it differs.
- Metric / Imperial / Both units, search, region filter, share button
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

**Skyline Rotorua ends its mountain biking on 25 March 2027** (Skyline's own announcement). It carries the *Closing 2027* badge. When it closes, change its badge to `closed` and its note; the park count and the story text update themselves.

## Data source and confidence

Every figure comes from the park's own website, checked on 12 December 2026, except where a park doesn't publish one. Each card names its sources.

| Tier | Shown as | Meaning |
|---|---|---|
| `v` | ✓ Verified | Every figure on the card is from the park's own website |
| `m` | ◐ Partly verified | Some figures come from secondary sources or conflict between the park's own pages; the card's note says which |
| `l` | ○ Draft | The park exists and has a lift for bikes; figures still being researched |

Where figures come from secondary sources:

- **Skyline Queenstown:** the uplift page gives the vertical as both 450 m and 480 m; 450 m is shown. Trail count (45) and distance (40 km) are from Skyline's own blog, not the uplift page.
- **Coronet Peak:** 462 m is the ski area's vertical from NZSki's 2026 media kit; the bike park doesn't publish its own. No trail distance is published.
- **Cardrona:** trail count (~24) and distance (~25 km) are from Singletracks (2019, updated 2021); Cardrona publishes neither. The distance shows with a ~.
- **Christchurch Adventure Park:** 435 m vertical is from Wikipedia. The park says "over 40" trails; no distance is published.

Trail distance shows "—" where a park doesn't publish one, and those parks sort last on the Stats tab. The guide never guesses a figure.

## What this tool does not do

- **Shuttle-only riding is excluded**, however good the descent. The test is "does a chairlift or gondola carry bikes", never "does the operator call it a bike park".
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

## Working with Claude on this file

- All data sits in one block at the top of the script: `THEMES`, `BADGE_ORDER`, `T` (all interface text), `PARKS`, `PROVINCES`. Logic follows.
- **Adding a park** is one entry in `PARKS`. Give it `conf`, `checked` and `sources`. Counts, the hero pills, the story text, the map and both charts update themselves.
- **Regions** are in `PROVINCES`. The name is kept from the Canada guide on purpose (also `park.province`, `provColor`…) so fixes port between the two files without a rename. Read "province" as "region".
- **Map outlines** (`NZ_LAND_GEO`) are Natural Earth 1:10m regions, simplified. Rebuild with `python3 -I tools/build_geo.py nz_adm1.json out.json 0.004 3` from Natural Earth's `ne_10m_admin_1_states_provinces` filtered to New Zealand.
- **Terrain shading** (`NZ_RELIEF`) is a 700 px WebP hillshade embedded as base64 (about 230 KB of the file), placed over the exact `MAP_HOME` box. Rebuild it from the zoom-7 Terrarium tiles of Mapzen/Tilezen Terrain Tiles on AWS Open Data: run `python3 -I tools/build_relief.py --list 7` for the 40 tiles to fetch from `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png` into a folder, then `python3 -I tools/build_relief.py <folder> relief.webp`, and paste the base64 of `relief.webp` into `NZ_RELIEF`. If `MAP_HOME` changes, change the box at the top of the script to match. Strength is `.map-relief { opacity }` in the CSS.
- **The peak chart** (`renderPeakChart`) is byte-identical with the Canada and USA guides. Change it in all three or none.
- **Mountain tab styles** (Spike map, Summit crown) are one block marked `MOUNTAIN TAB STYLES (shared)`, the same in the Canada and USA guides. What is New Zealand's own sits in the `MV` settings object just above it: the map frames (`frames`, in degrees; south is negative), the land shapes, colours, wording and how a park card opens. Change the shared block in all three guides or none.
- **Clustering differs from the Canada and USA guides.** Their rule is "every park its own dot from the opening zoom". Here Skyline Queenstown and Coronet Peak are ~13 km apart, so the three Queenstown-area parks show as one numbered bubble until zoom 9. Tap the bubble or the Otago button to separate them.
- Park text is injected without escaping. That's fine while this file is the only source; escape it if data ever comes from a form or feed.

## To do

- **Icons.** The repo has no `favicon.ico`, `favicon-32x32.png` or `apple-touch-icon.png` yet (the Canada set is moose antlers). The page and its link preview already point at those three names.
- **PMR site page.** The canonical link, link preview and Share button point at the GitHub Pages copy (`postmillennium-mtb.github.io/kiwi/`). When a site page exists, change `canonical`, `og:url` and `SHARE_URL` together.

## Credits

Built with Leaflet.js (BSD 2-Clause) and Leaflet.MarkerCluster (MIT). Map outlines and place names from Natural Earth (public domain). Terrain shading from Terrain Tiles on AWS Open Data (Mapzen/Tilezen), whose New Zealand elevation comes from LINZ (CC BY 4.0), with SRTM, GMTED2010 and ETOPO1. Background patterns adapted from US Design Patents No. 12,657 and No. 268,339, both expired. Fonts from Google Fonts (the one outside request).

## License

PolyForm Noncommercial 1.0.0. See `LICENSE`.

Required Notice: Copyright (c) 2026 Post Millennium Renaissance (https://www.postmillenniumrenaissance.com)
