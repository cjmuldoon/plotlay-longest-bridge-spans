# The longest bridge spans in Power BI

Two tables, both in `data/`:

- `data/spans_1000m.csv`: one row per suspension bridge open to traffic with a main span of 1,000 m or more (46), from Wikidata: `wikidata`, `name`, `country`, `opened`, `year`, `main_span_m` and `longest_when_opened` (yes for the six that were the longest in the world when they opened).
- `data/bridges.csv`: the four bridges in the 3D view (the Sydney Harbour Bridge and the three spans that each held the record) with the operators' figures: span, side spans, length, top above the water, clearance, deck width and the main span as a multiple of the Harbour Bridge's.

## Load it

1. **Get data, Text/CSV**, pick `data/spans_1000m.csv` (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-longest-bridge-spans/main/data/spans_1000m.csv`). In Power Query set `year` and `main_span_m` to Whole number and `opened` to Date.
2. Load `data/bridges.csv` the same way, with the metre columns as Decimal number.
3. A **Clustered bar chart** of `name` against `main_span_m`, sorted by `main_span_m`, shows the spans. A **Scatter chart** with `year` on the X axis, `main_span_m` on the Y axis and `name` in Values shows them by the year they opened; put `longest_when_opened` in Legend to pick out the record holders.

## Measures

```
Bridges = COUNTROWS ( spans_1000m )
Longest span (m) = MAX ( spans_1000m[main_span_m] )
Opened since 2010 = CALCULATE ( [Bridges], spans_1000m[year] >= 2010 )
Record holders = CALCULATE ( [Bridges], spans_1000m[longest_when_opened] = "yes" )
Times the Harbour Bridge = DIVIDE ( [Longest span (m)], 503 )
```

With no filter, `Bridges` reads 46, `Longest span (m)` 2,023, `Opened since 2010` 27, `Record holders` 6 and `Times the Harbour Bridge` 4.02. Filter `country` to People's Republic of China and `Opened since 2010` reads 19.

Wikidata gives the Akashi Kaikyō's span as 1,990 m; the operator's figure, used in `data/bridges.csv` and the 3D view, is 1,991 m.
