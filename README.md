# The world's longest bridge spans, across Sydney Harbour

Three suspension bridges that each held the record for the longest span when they opened, built in Plotlay from their published figures and laid across Sydney Harbour at true size, beside the Sydney Harbour Bridge, all three from the same camera. **Live version, with the video:** [getplotlay.com/showcase/longest-bridge-spans](https://www.getplotlay.com/showcase/longest-bridge-spans/)

![The 1915 Çanakkale Bridge at true size behind the Sydney Harbour Bridge, in Plotlay's 3D view](visuals/3d-canakkale.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=longest-bridge-spans&as=client)

## The numbers

The 1915 Çanakkale Bridge's main span is 2,023 m, 4.02 times the Sydney Harbour Bridge's 503 m arch span. Its towers stand 334 m above the water; the top of the arch is 134 m.

| Bridge | Opened | Main span | Against the Harbour Bridge | Top above the water | Clear under the deck | Deck width | End to end |
|---|---|---:|---:|---:|---:|---:|---:|
| 1915 Çanakkale | 2022 | 2,023 m | 4.02× | 334 m | 70 m | 45 m | 4,608 m |
| Akashi Kaikyō | 1998 | 1,991 m | 3.96× | 283 m | 66 m | 36 m | 3,911 m |
| Golden Gate | 1937 | 1,280 m | 2.54× | 227 m | 67 m | 27 m | 2,737 m |
| Sydney Harbour | 1932 | 503 m | 1× | 134 m | 49 m | 49 m | 1,149 m |

Wikidata lists 46 suspension bridges open to traffic with a main span of 1,000 m or more. 27 opened since 2010, 19 of those in China. Six were the longest in the world when they opened: George Washington (1931), Golden Gate (1937), Verrazzano-Narrows (1964), Humber (1981), Akashi Kaikyō (1998) and 1915 Çanakkale (2022).

![Every suspension span of 1,000 m or more by the year it opened](visuals/chart-years.jpg)

## How it was made

1. **The place.** Plotlay's Any place in 3D in the aerial look: bare-earth ground with the NSW aerial photo on it and the city's buildings at their OpenStreetMap heights.
2. **The bridges.** Plotlay's bridge site item (Library, Construction & site, Bridges). A real bridge is built from its figures only: the line drawn on the map sets where it stands and which way it runs, never its size. The Harbour Bridge on its own deck; the three record spans on one line 700 m west of it, parallel, each in its own design option.
3. **One camera.** A saved 3D view for each option with the same camera.
4. **The spans of 1,000 m and more.** `query/spans.rq` run on the Wikidata Query Service on 21 December 2026 (`data/wikidata_spans_raw.csv`), then `python3 scripts/spans.py`: one row a bridge, feet converted to metres, suspension bridges with an opening date on or before 21 December 2026, 1,000 m or more (`data/spans_1000m.csv`).

`notebook.ipynb` reads the two tables and redraws the comparisons and the chart.

## Files

| File | What |
|---|---|
| `data/bridges.csv` | The four bridges' figures and their sources |
| `data/spans_1000m.csv` | Suspension spans of 1,000 m or more from Wikidata, longest first, with the record holders marked |
| `data/wikidata_spans_raw.csv` | The query's answer as downloaded |
| `data/numbers.json` | Every figure the page and the video quote |
| `query/spans.rq` | The Wikidata SPARQL query |
| `scripts/spans.py` | Raw answer to `spans_1000m.csv` |
| `notebook.ipynb` | The comparisons and the chart |
| `powerbi/README.md` | A Power BI guide: loading the tables, two charts, the measures and what they read |
| `visuals/` | The 3D pictures and the charts |

## Read it carefully

- Each bridge is a massing model at true size: the span, the towers, the clearance and the deck width are the published figures; the structure is simplified.
- The line 700 m west of the Harbour Bridge is a place to compare sizes, not a proposal.
- The Harbour Bridge is nearer the camera than the record spans, so beside it they are drawn smaller than they would look side by side.
- The Akashi Kaikyō is drawn in red so it reads against the water; the real bridge is painted a pale grey-green.
- The Harbour Bridge's clearance is 49 m as Transport for NSW gives it; other sources give 52 m at the middle of the span.
- The count of spans of 1,000 m or more is what Wikidata lists, with the units it gives. A bridge missing from Wikidata, or listed without a span or an opening date, is not counted.

## Sources and licences

- Bridge figures: Transport for NSW; Golden Gate Bridge, Highway and Transportation District; Honshu-Shikoku Bridge Expressway; General Directorate of Highways (KGM), Türkiye. Checked against Wikidata (CC0): Q54495, Q44440, Q184213, Q8077503.
- Spans of 1,000 m and more: Wikidata, CC0.
- Aerial photo in the pictures: © Spatial Services, NSW Department of Customer Service, CC BY 4.0.
- Ground: © Commonwealth of Australia (Geoscience Australia), CC BY 4.0. Buildings: © OpenStreetMap contributors, ODbL 1.0.
- Flags in the chart: circle-flags (HatScripts), MIT.

Code: MIT (`LICENSE`). Data and pictures: see `LICENSE-DATA` and `NOTICE`. Made with [Plotlay](https://www.getplotlay.com). Independent work using open data, not endorsed by any of the bridges' owners or operators.
