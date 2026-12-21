"""Suspension bridges with a main span of 1,000 m or more, open to traffic, from Wikidata (CC0).
Reads data/wikidata_spans_raw.csv (the SPARQL query in query/spans.rq, run 21 Dec 2026), keeps one row a bridge, converts feet to metres,
keeps suspension bridges (P31 includes suspension bridge) with an opening date (P1619) on or before 21 Dec 2026,
and writes data/spans_1000m.csv, longest first, with the record holder at each opening marked.
python3 scripts/spans.py"""
import csv, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(HERE, 'data/wikidata_spans_raw.csv'))))
by = {}
for r in rows:
    e = by.setdefault(r['b'], {'qid': r['b'].rsplit('/', 1)[-1], 'name': r['bLabel'], 'span': float(r['span']), 'unit': r['unitLabel'], 'opened': r['opened'][:10], 'country': r['countryLabel'], 'types': set()})
    e['types'].add(r['typeLabel'])
keep = []
for e in by.values():
    span = e['span'] * (0.3048 if e['unit'] == 'foot' else 1)
    if e['unit'] not in ('metre', 'foot'): continue
    if not any('suspension bridge' in t for t in e['types']): continue
    if not e['opened'] or e['opened'] > '2026-12-21': continue
    if span < 1000: continue
    keep.append({**e, 'span_m': round(span), 'year': int(e['opened'][:4])})
keep.sort(key=lambda e: (e['year'], -e['span_m']))
best = 0
for e in keep:
    e['record'] = 'yes' if e['span_m'] > best else ''
    best = max(best, e['span_m'])
keep.sort(key=lambda e: -e['span_m'])
with open(os.path.join(HERE, 'data/spans_1000m.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['wikidata', 'name', 'country', 'opened', 'year', 'main_span_m', 'longest_when_opened'])
    for e in keep: w.writerow([e['qid'], e['name'], e['country'], e['opened'], e['year'], e['span_m'], e['record']])
print(len(keep), 'bridges'); [print(e['span_m'], e['year'], e['name'], e['record']) for e in keep[:12]]
