# Data formats

Contents: 1. familytree.json (input) · 2. research/dossier.json · 3. video project data (src/data/*.json) · 4. story.json scenes

All files are UTF-8 JSON. Coordinates are always `[longitude, latitude]`.

## 1. familytree.json (the required input)

Produced by `import_gedcom.py` (a GEDCOM export from Ancestry, MyHeritage, FamilySearch, Findmypast or another genealogy app), or written by hand from whatever the user gives (a spreadsheet, a photo of a handwritten tree, a chat message).

```json
{
  "subject": "p0",
  "source": {"type": "GEDCOM | user notes", "file": "tree.ged", "imported": "2026-11-26"},
  "people": [
    {
      "id": "p0",
      "given": "Jordan", "surname": "Example", "sex": "F",
      "relation": "Subject",
      "birth": {"date": "1990-04-11", "place": "Lewisham, London"},
      "death": null, "living": true,
      "father": "pF", "mother": "pM",
      "father_name": "Michael", "mother_name": "Abena",
      "registry": null,
      "residences": [{"type": "resi", "place": "Brixton, London", "date": "1990/2008"}],
      "notes": "Grandmother says the family's hometown is Kumasi, although she was born in Accra."
    }
  ],
  "events": [{"type": "marriage", "people": ["pF", "pM"], "date": "1986", "place": "Lambeth, London"}],
  "oral_history": [{"about": ["pFF"], "text": "Came over on a ship to Southampton with one grip and a Bible.", "from": "the user's aunt, 2026"}],
  "review": []
}
```

Rules that matter downstream:
- `id` is any unique string; `father`/`mother` point to ids. Unknown parents are `null`.
- Dates: `"1903-04-12"` exact, `"1903"` year only, `"~1849"` approximate, `"1849/1851"` range. Use the year alone when only the year is known; never invent a day or month.
- `registry` is optional: where a birth, baptism or household was registered (a parish, a registration district, an estate), not necessarily where anyone lived. Treat it as a research clue, not a residence.
- `hometown` is optional: for African families, the place the family says it comes from, which can differ from the birthplace. It is researched like a birthplace.
- `oral_history` is family tradition. It goes into the story only with hedged wording.
- `review` lists things the importer could not read cleanly; resolve them with the user before research.

## 2. research/dossier.json (the research output)

One file collects every place, every claim and every source. `render_report.py` turns it into the HTML report, and the story is written from it.

```json
{
  "title": "From Mandeville and Kumasi to London: a century of the Example family",
  "lang": "en",
  "summary": "One paragraph: what the research found, in plain words.",
  "places": {
    "mandeville": {
      "name": "Mandeville", "qid": "Q…",
      "names": {"en": "Mandeville"},
      "raw": ["Mandeville", "Mandeville, Jamaica"],
      "c": [-77.505, 18.042],
      "then": "Chief town of Manchester parish, British colony of Jamaica",
      "now": "Mandeville, Jamaica",
      "people": ["pFFF", "pFFM"],
      "summary": "Two or three sentences on the place in the family's years."
    }
  },
  "claims": [
    {
      "id": "c1", "place": "mandeville", "when": "1907-01-14", "topic": "disaster",
      "text": "An earthquake on 14 January 1907 destroyed much of Kingston, Jamaica's capital.",
      "confidence": "documented",
      "sources": ["s1"],
      "people": ["pFFF"]
    }
  ],
  "world": [
    {"date": "1948-06-22", "scope": "country", "text": "HMT Empire Windrush arrives at Tilbury.", "sources": ["s2"]}
  ],
  "sources": {
    "s1": {"kind": "paper", "author": "…", "title": "…", "where": "Journal, vol(issue), pages", "year": "2019",
           "doi": "10.xxxx/…", "url": "https://…", "accessed": "2026-11-26", "note": "p. 14: the date and the entry of the troops"}
  },
  "open_questions": ["Which ship? The inbound passenger lists (BT 26) are searchable by name only; ask the family before searching."]
}
```

- `raw` lists every spelling used in familytree.json for this place; the report and `tree_tool.py` merge them through it.
- `confidence`: `documented` (a primary source or solid scholarship says so), `probable` (strong inference from documented facts, e.g. a register place plus a known settlement scheme), `tradition` (family or local oral history, or a non-scholarly site without sources), `speculative` (a reasonable guess you label as such).
- `kind`: `archive` (give the call number in `where`), `paper`, `thesis`, `book`, `newspaper`, `census`, `map`, `image`, `dataset`, `web`, `oral`.
- `note`: the page or the exact passage, so a reader can check it.

## 3. Video project data (`<project>/src/data/`)

| file | what it holds |
|---|---|
| `meta.json` | `{"lang": "en-GB", "title": "...", "ui": {"route": "representative route", "sources": "Sources", "publicDomain": "public domain", "noRestrictions": "no restrictions", "commons": "Wikimedia Commons"}, "sourcesText": "Family details: …\nVoice: …"}` |
| `branches.json` | lineages and their colours: `{"jamaica": {"label": "Father's side · Jamaica", "color": "#7fb1e6"}, …}`. Colour is optional; a palette fills it in. |
| `places.json` | family places: `{"mandeville": {"n": "Mandeville", "c": [-77.505, 18.042], "b": "jamaica", "dx": 14, "dy": 10, "anchor": "start", "minor": false, "onlyFar": false, "zoomName": "…", "farName": "…"}}` |
| `context.json` | `{"labels": [{"n": "Kingston", "c": [-76.79, 17.99], "dx": -14, "dy": -12, "anchor": "end", "minor": false, "onlyIn": ["scene-id"], "hideIn": []}], "seas": [{"n": "Caribbean Sea", "c": [-75.0, 15.5]}]}`: neighbouring cities for orientation, never family places |
| `routes.json` | `[{"id": "kin-sou", "b": "jamaica", "pts": [[lon,lat], …], "dotted": true, "boat": true, "bend": 0.2}]`. 2 points become an arc (`bend` sets the curvature); 3+ points become a smooth curve through them. `dotted` = representative route (the exact path is unknown); `boat` = a ship icon moves along it. |
| `zones.json` | optional highlighted areas: `[{"id": "exempt", "fill": [[lon,lat]…], "line": [[lon,lat]…], "fillColor": "#e9a25a", "lineColor": "#6fa8dc", "labels": [["Asante kingdom (approx.)", [-1.6, 7.0], 0]]}]` |
| `credits.json` | written by `commons_fetch.py`: `{"key": {"file": "key.jpg", "title": "File:…", "author": "…", "license": "CC BY-SA 4.0", "page": "https://commons…", "w": 1800, "h": 1200}}` |
| `geo.json` | written by `npm run geo` |
| `timeline.json` | written by `npm run vo` |

Label offsets `dx`/`dy` are screen pixels from the dot; `anchor: "end"` puts the label left of the dot. When two family places are close (two neighbourhoods of one city), give one `minor: true` (shown only zoomed in) and add the city with `onlyFar: true`.

## 4. story.json scenes

An array of scenes in screen order. Each scene is one camera position and two to five narrated lines.

```json
{
  "id": "crossing",
  "part": "Father's side · Jamaica",
  "b": "jamaica",
  "years": "1955",
  "title": "A ship to Southampton",
  "cam": [-80, 15, -0.5, 53],
  "cardKick": "Part II", "card": "The crossing", "cardSub": "1955",
  "places": ["brixton"],
  "focus": ["mandeville", "brixton"],
  "routes": [["kin-sou", 0.15, 0.85]],
  "facts": ["#Kingston → Southampton", "Winston · aged 27", "W|22 June 1948 · Windrush at Tilbury"],
  "say": ["Line one of narration.", "Line two."],
  "imgs": [[1, "ship", "A migrant ship at Southampton, 1950s", 2]],
  "origins": [["Jamaica", 50, "jamaica"], ["Ghana", 50, "ghana"]],
  "dur": 6,
  "credits": false
}
```

- `b`: branch key for the colour of the chip, the focus dots and the facts; `"all"` for scenes about everyone.
- `cam`: `[west, south, east, north]` of what must be visible. Facts push the view right automatically, so frame the places, not the text.
- `places`: places that appear for the first time in this scene; they stay on the map afterwards. `focus`: places that pulse in this scene.
- `routes`: `[id, start, end]` with start/end as fractions of the scene's length; a route stays drawn after its scene.
- `facts`: short chips on the right. `#Heading`, plain text for family facts, `W|…` for a world/country event (white pill with a globe).
- `say`: narration lines; each becomes one audio file and one subtitle. Keep each under ~200 characters.
- `imgs`: `[lineIndex, creditsKey, caption, spanLines?]`: the photo card appears with that line and stays for `spanLines` lines.
- `card*`: a chapter card at the start of the scene (adds ~2 s before the first line).
- `origins`: ancestry bar (percent values), usually on the closing scene.
- `dur`: length in seconds of a scene without narration. The last scene is normally `{"id": "son", "credits": true, "dur": 9, "say": [], …}`.
