# Whotomadat

Why things happen, drawn as a metro map.

- A **topic** (a big-picture issue such as *High inflation*) is the main line, running up the screen with today at the top.
- Each **station** on it is one reason the issue exists, in time order.
- Tap a station: its own line grows out at a right angle with the parts of that reason as stations, also in time order. Lines alternate across, up, across, up, so an open path never crosses itself.
- Keep tapping. There is no depth limit: a reason keeps branching until there is nothing left to break down. The last line is the reason's **sources** (square stations that open the article).
- The card on the right says what happened, why it matters, **who's involved** and the sources for whatever is open. The breadcrumb at the top jumps back to any level, and the address bar keeps the open path (`#high-inflation/tariffs-on-imports/...`) so it can be shared.

Drag or scroll to move, ctrl/⌘ + scroll or pinch to zoom, Esc to close the last line.

## Run it

Static site, no build step and no libraries. Serve the folder over http (opening the file directly won't load the data):

```
python -m http.server 8000
```

Then open http://localhost:8000.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | Page shell |
| `css/style.css` | All styling |
| `js/app.js` | Layout, drawing, camera, input, card |
| `data/topics.json` | List of topics |
| `data/topics/high-inflation.json` | The High inflation tree (generated) |
| `tools/topic_high_inflation.py` | Builds that file: edit it and re-run to change the data |

## Topic format

```jsonc
{
  "id": "high-inflation", "title": "High inflation", "place": "United States",
  "question": "Why have prices risen so fast since 2021?",
  "summary": "…", "color": "#e0352b", "asOf": "2026-12-09", "status": "ongoing",
  "sources": [ /* same shape as below */ ],
  "children": [ /* nodes: the stations on the main line */ ]
}
```

A node, at any depth:

```jsonc
{
  "id": "tariffs-on-imports",        // unique within the topic; used in the URL
  "date": "2025-02-01",              // YYYY-MM-DD, YYYY-MM or YYYY; stations are sorted by it
  "end": "2026-07-24",               // optional
  "title": "Tariffs on imports",
  "kind": "policy",                  // cause | policy | event | mechanism | response | effect | debate
  "summary": "What happened.",
  "why": "Why it pushed prices up.", // optional
  "who": [{ "name": "Donald Trump", "role": "Ordered the tariffs" }],
  "sources": [{ "outlet": "The White House", "title": "…", "url": "https://…", "date": "2025-02-01" }],
  "children": [ /* more nodes, as deep as needed */ ]
}
```

Every node needs at least one source. A node without `children` is a leaf: its line is its sources. Only `https://` links are clickable. To add a topic, write its file (a builder script like `tools/topic_high_inflation.py` is the easy way) and list it in `data/topics.json`.
