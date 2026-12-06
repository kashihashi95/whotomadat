# Whotomadat

The news, drawn as a metro map.

- Each **story** is a metro line running up the screen, with today at the top.
- Each **event** is a station. Stories that meet share an interchange.
- Tap a station: the other lines fade and a **branch line** swings out with that event's own timeline.
- Tap a branch stop: a **spur** grows out of it, listing the source articles for that stop.

`data/events.json` holds real news from the week of Nov 29 – Dec 5, 2026, built by `tools/week_2026_12_05.py` (edit the script and re-run it to change the data). `tools/make_sample.py` still makes the old invented sample data.

## Run it

It's a static site with no build step. Serve the folder over http (opening the file directly won't load the data):

```
python -m http.server 8000
# or: npx serve .
```

Then open http://localhost:8000. three.js loads from jsDelivr through the import map in `index.html`.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | Page shell, import map for three.js |
| `css/style.css` | All styling |
| `js/app.js` | Scene, branch line, spur animation, input |
| `data/events.json` | Stories, events, branch stops and sources |
| `tools/week_2026_12_05.py` | Builds the real data for Nov 29 – Dec 5, 2026 |
| `tools/make_sample.py` | Regenerates the old sample data |

## Data format

```jsonc
{
  "asOf": "2026-12-05",          // "today" on the map
  "sample": false,               // true shows "sample data" in the header
  "lines": [{ "id": "harbor", "name": "Harbor flood response", "color": "#e0352b", "status": "ongoing" }],
  "events": [{
    "id": "e011", "date": "2026-11-01", "lines": ["harbor"],   // 2+ lines = interchange
    "title": "Seawall breach downtown", "summary": "…",
    "branch": [{                                              // the event's own timeline
      "time": "6:10 AM", "title": "First reports", "summary": "…",
      "sources": [{ "outlet": "Metro Wire", "type": "Wire", "title": "…", "url": "https://…", "minutes": 4 }]
    }]
  }]
}
```

Only `https://` source links are made clickable. `minutes` (read time) is optional. A branch stop's `time` can be a time of day or a date like `Dec 3`. Interchange events automatically get a "Change for …" stop that switches lines.
