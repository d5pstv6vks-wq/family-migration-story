# Deep research playbook: birthplaces in their time

Contents: 1. Ground rules · 2. The loop for one place · 3. The ten questions · 4. Search order and tools · 5. Writing queries · 6. Judging sources · 7. Reasoning from the records · 8. The world-events spine · 9. Splitting work across subagents · 10. Done when

The goal is not a Wikipedia summary of each town. It is: *what was this place like in the years this person was born there, why did the family live there, and what pushed or pulled them away?* Every sentence that reaches the story must trace back to a source, and the confidence must survive the trip.

## 1. Ground rules

- **Search places and periods, never people.** External searches, APIs and page fetches contain place names, years, events and topics only. A family member's name never goes into a query, URL or form. Names stay in local files. The scripts in `scripts/research/` are built around this rule.
- **One claim, one source, one confidence.** Write each finding as a claim in `research/dossier.json` with its source and `documented / probable / tradition / speculative`. If you cannot cite it, it is `speculative` and the story says so.
- **Primary beats secondary beats tertiary.** A colonial Blue Book, census table or archive file beats a journal article beats Wikipedia beats a tourism or parish website. Wikipedia is for orientation and for its references; follow the references.
- **Read the local sources.** For the Caribbean, most records are in English, but Spanish, French and Dutch sources matter for Cuba, the Dominican Republic, Haiti, the French Antilles, Suriname and the ABC islands. For Africa, read the colonial language (English, French, Portuguese) and look for scholarship by African historians and local writers. Quote briefly; don't reproduce long passages.
- **Who wrote the record?** Many sources were written by slave owners, colonial officers or missionaries. Use their facts, but do not adopt their words or judgements about the people they described.
- **Keep the dead ends.** A question you could not answer goes to `open_questions` with the archive that probably holds the answer. That is useful to the family and honest in the report.

## 2. The loop for one place

Run `python3 -I scripts/tree_tool.py targets familytree.json research/targets.json` first. Each target is a place string with the years the family was there (`window`) and its role (birthplace, register place, residence). Then, for each target:

1. **Resolve it.** `python3 -I scripts/research/places.py "<place as written>" --lang <ui language> [--near lon,lat]`. Pick the candidate that fits the context (a village in the right province, not a namesake). Record the QID, coordinates, names in every language and the admin chain. If nothing matches, the place was probably renamed, merged or spelt in an older form; see §7.
2. **Fix the period.** The window from `targets.json`, widened to one generation before the earliest birth there. That is when the family arrived or was already rooted.
3. **Answer the ten questions** (§3), using the search order in §4.
4. **Write claims** into `dossier.json` as you go, not at the end: `place`, `when`, `topic`, `text`, `confidence`, `sources`, `people` (ids, local only).
5. **Collect images**: a period photo, map or engraving of the place, the ship, the event (`commons_search.py`). Note the license.
6. **Note open questions.**

Do the places in the order the family lived in them: it makes the migrations visible early.

## 3. The ten questions

For each place × period, aim to answer most of these. They are what turned a list of birthplaces into a story in practice:

1. **Name and state.** What was the place called then, and which colony, parish, district, kingdom or province was it in? (Jamaica: parish; Gold Coast: Colony, Ashanti or Northern Territories; Nigeria: Lagos Colony, Southern or Northern Protectorate.) When did that change, and how?
2. **Who lived there.** Size and make-up of the population: free and enslaved (before 1834-38), African-born and Creole, later arrivals (Indian, Chinese, Syrian-Lebanese), the main ethnic groups and languages in African places. Use censuses, Blue Books, slave registers by estate, travellers' counts.
3. **What people did.** The local economy: sugar, coffee, bananas, bauxite, cocoa, gold, palm oil, trading, fishing, a port, a railway, a mission school. It tells you what a family member likely did.
4. **Wars, resistance and violence** within the person's lifetime: uprisings (Tacky's War 1760, the Baptist War 1831-32, Morant Bay 1865), colonial wars of conquest, the world wars (and who from the place served), riots and strikes (the 1938 labour rebellions in Jamaica and Trinidad, the 1948 Accra riots), civil wars.
5. **Migrations.** Did people arrive (enslaved Africans, liberated Africans, indentured workers, internal migrants to a cocoa belt or a mining town) or leave (to Panama, Cuba, the USA, Britain, Canada; to a capital city)? Who organised it, by land, sea or air, along which route?
6. **The other side of the story.** Who held the power where the family lived (an estate owner, a colonial officer, a chief), and who else made the same journey? For a Windrush-era arrival: what did Britain look like to them, and what did those who stayed behind experience? This is often the most moving part of the story and is well documented.
7. **Disasters and disease**: fires, earthquakes, cholera, typhus, famine, Spanish flu.
8. **Laws and institutions** that touched the family: the Slavery Abolition Act 1833 and the end of apprenticeship (1838), land and tax laws, compulsory civil registration, mission and colonial schooling, indirect rule, independence and new citizenship rules, the British Nationality Act 1948, the Commonwealth Immigrants Act 1962, the Immigration Act 1971.
9. **What is still there**: buildings, a church or chapel, a great house or its ruins, a market, a palace, a cemetery, a museum, the old name on a map, a festival, a dish, a song, a way of speaking.
10. **What the records imply.** A surname, a baptism place, an estate name, a marriage partner's origin, a date given only as a year. See §7.

## 4. Search order and tools

| step | what | how |
|---|---|---|
| 1 | Orientation | Wikipedia in the local language and English (links from `places.py`). Read with WebFetch. Harvest its references. |
| 2 | Scholarship | `scripts/research/papers.py` (OpenAlex + Crossref). Run several phrasings. Open the PDFs that matter (`oa_url`) and read the relevant pages; cite page numbers. Theses: EThOS (British Library), university repositories in the Caribbean (UWI) and Africa. |
| 3 | Digitised primary sources | `scripts/research/archives.py` (Internet Archive, Europeana) plus `--links` for archives without an API: UK National Archives Discovery, dLOC, Legacies of British Slavery, SlaveVoyages, Endangered Archives, HathiTrust, Google Books. Blue Books, colonial reports and census volumes are often on Internet Archive or HathiTrust. |
| 4 | Statistics | Census and yearbook tables by place: see `archives-by-region.md`. Even one number ("in 1911 the parish had about 53,000 people") anchors a scene. |
| 5 | Press | Newspapers of the day (dLOC, *The Gleaner*, British and colonial newspapers, Chronicling America, Gallica) for the event as it was reported. |
| 6 | Images | `scripts/research/commons_search.py`, then Library of Congress, National Library of Jamaica, Basel Mission images, Europeana. Only reuse images with a clear free license; record author and license. |
| 7 | Local and oral | Parish and town histories, community archives (Black Cultural Archives, Windrush Foundation), hometown associations, chieftaincy histories, family blogs. Useful leads, but usually `tradition` until confirmed. |

Use WebSearch (mode `extended` for niche or non-English topics) to find what the APIs miss, then WebFetch the pages. When a site refuses automated access, use the built-in browser if the user is watching, or move on. Never try to get around a block.

When a PDF is downloaded, read it locally (`uv run --with pypdf python -I -c "…"`) and cite the page.

## 5. Writing queries

A query has a **place form**, a **period marker** and a **topic**. Rotate all three.

- **Place forms**: the modern name, the old name (Gold Coast, British Guiana, Lagos Colony), the name in each language from `places.py`, the parish or district, the estate name, and the region (Ashanti, Igboland, Cockpit Country).
- **Period markers**: a year or decade, an event ("emancipation 1838", "Morant Bay rebellion", "Windrush 1948", "Ghana independence 1957"), a regime (slavery, apprenticeship, Crown colony, protectorate, independence).
- **Topic words**: migration (emigration, indenture, Windrush, labour migration, return migration), population (census, Blue Book, slave register, estate), economy (sugar estate, cocoa farming, bauxite, banana trade), settlement (free village, mission station, compound, hometown), records (parish register, colonial report, gazette).

Examples (place-only):
- `"Manchester parish Jamaica 1911 census"`, `"Mandeville Jamaica coffee 19th century"`, `"free villages Jamaica Baptist 1838"`
- `"Kumasi 1920s cocoa economy"`, `"Ashanti Blue Book 1930"`, `"Kumasi Kejetia market history"`
- `"Jamaican migration to Britain 1955 Southampton"`, `"Ghanaian students London 1970s"`

Run 5-15 queries per important place; fewer for places only passed through.

## 6. Judging sources

| grade | examples | confidence it can carry |
|---|---|---|
| A | archival document with a call number; census or yearbook table; treaty text; peer-reviewed paper or thesis citing archives | `documented` |
| B | scholarly book without archival detail; reference work; museum label; reputable newspaper of the time | `documented` if two agree, else `probable` |
| C | Wikipedia; municipal history page; foundation or association site | `probable` at best; follow its sources |
| D | blog, forum, village Facebook page, family memory | `tradition` |

Check every precise number and date against a second source when it is central to a scene. When sources disagree, keep both and say so.

## 7. Reasoning from the records

Records hide a lot of history. Patterns worth checking:

- **Surnames in the Caribbean.** Before 1834 most enslaved people were recorded with one name only. After emancipation, many families took or kept a surname that was an owner's, a missionary's, a godparent's or their own choice. A surname that matches an estate owner is a lead to research the estate (place research), **never proof of descent**. Say so in the report.
- **Estate and parish names.** A baptism or birth place that is an estate name points to the estate's history: owners, crops, numbers enslaved (Legacies of British Slavery, Jamaica Almanacs) and what happened after 1838.
- **"Creole" and "African"** in a register mean "born in the colony" and "born in Africa"; they say nothing about a specific African people.
- **Year-only dates and ages.** Ages in registers and passenger lists were often estimates. A parent who seems too old or too young is often a record artefact, not a fact.
- **African names and hometowns.** A person's hometown (the place the family "comes from") can differ from the birthplace in a city. Ask the family for both. Day names, clan names and praise names carry information; check their meaning before you use it.
- **Colonial spellings.** Clerks wrote what they heard. "Coomassie" is Kumasi; "Accra" may mean the colony capital or a district. Test each reading against the period, then write the reasoning with `probable` or `speculative`.
- **Mission records.** A baptism date can be years after the birth; a Christian name given at school may be the only name in an English record.

## 8. The world-events spine

The story cross-cuts family moments with what was happening in the country and the world. Build a list of 10-20 events inside the family's years in `dossier.world`, each with a date, a scope (`world`, `country`, `region`) and a source. Prefer events that touched the family's places (a war reaching the town, a treaty moving the border, a law changing names or property) over generic headlines. Check exact dates; they appear on screen.

## 9. Splitting work across subagents

For more than about six places, give each cluster of nearby places to a subagent so the research runs in parallel and the main context stays small. Brief each one with:

- the places (as written), their coordinates or QIDs if known, and the year windows (no personal names);
- the ten questions, the search order and the query advice from this file (point it to this file's path);
- the output: claims, places and sources in the dossier format from `data-formats.md`, plus open questions and image candidates (Commons titles with licenses);
- the rules: places and periods only in queries, cite pages, grade confidence, don't evade blocks.

Merge the results into one `dossier.json`, de-duplicate sources, and re-check the claims the story will lean on.

## 10. Done when

- every target place is resolved (or explained as unresolvable);
- every family place has at least three claims, and every migration has its why, when and how;
- 10-20 dated world/country events are on the spine;
- each claim the story will use has a source, and anything weaker than `documented` is phrased as such in the narration;
- there are image candidates for most scenes;
- `render_report.py` runs without "claims without a source" warnings.
