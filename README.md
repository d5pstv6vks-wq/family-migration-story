# Family Migration Story (English edition)

**Give Claude your family tree. Claude researches every place your ancestors lived, in the years they lived there, writes a report with real sources, and tells your family's journey in a narrated map video.**

`family-migration-story` is a skill and plugin for [Claude Code](https://code.claude.com). This English edition is made for families with **Caribbean and African roots**, many of whom made their way to Britain. It runs on **Windows**, macOS and Linux, and it speaks English with a free voice that runs on your own computer.

It accepts a GEDCOM file (exported from Ancestry, MyHeritage, FamilySearch or Findmypast) or a simple typed list of names, years and places.

![From the example video: Kingston to Southampton, 1955](docs/example-crossing.jpg)

<sub>All pictures on this page come from the made-up "Example family" below. The people are fictional; the places, dates and sources are real.</sub>

This edition is based on [f/family-migration-story](https://github.com/f/family-migration-story) by Fatih Kadir Akın, which was built for Turkish and Ottoman family history.

## What it makes

1. **A research file** (`research/dossier.json`). Each place the family lived is researched for the years they lived there. Sources include colonial records (UK National Archives), censuses and Blue Books, missionary archives, the Digital Library of the Caribbean, Legacies of British Slavery, academic papers and digitised books. Every finding has a source and a confidence grade.
2. **An HTML report** (`report.html`) with:
   - where your ancestry comes from
   - the people, generation by generation
   - each place then and now
   - one timeline of family events and world events
   - open questions, and where the answers may be
   - a full list of sources
3. **A map video** (`video/out/*.mp4`), made with [Remotion](https://www.remotion.dev):
   - Your mother's and father's sides are told together, in date order.
   - Journeys are drawn on the map, with period photographs.
   - Events such as emancipation, independence and the Windrush years are part of the story.
   - The voice is made on your computer with [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (British English voices).

## Recommended model: Claude Opus 5.5, effort `xhigh`

This skill does a long job: it reads many sources, makes hundreds of tool calls, grades the findings, then builds and checks the story and the video. It works best with **Claude Opus 5.5** and **xhigh** effort. A smaller model or lower effort reads fewer sources and gives shallower research.

```bash
claude --model claude-opus-5-5 --effort xhigh
```

In an open session you can type `/model claude-opus-5-5` and then `/effort xhigh`.

## Install on Windows, step by step

Do these steps one time only. Open **PowerShell** (press the Windows key, type `PowerShell`, press Enter). Do one step at a time.

1. **Install the tools** (copy each line, paste it, press Enter, and wait for it to finish):
   ```powershell
   winget install OpenJS.NodeJS.LTS
   winget install Python.Python.3.12
   winget install Gyan.FFmpeg
   winget install astral-sh.uv
   winget install Git.Git
   ```
2. **Install espeak-ng** (Kokoro uses it to say unusual names). Download the `.msi` file for Windows from the [espeak-ng releases page](https://github.com/espeak-ng/espeak-ng/releases) and run it.
3. **Close PowerShell and open it again**, so that it finds the new tools.
4. **Install Claude Code** if you do not have it. Follow the instructions at [code.claude.com](https://code.claude.com).
5. **Add this plugin** to Claude Code:
   ```powershell
   claude plugin marketplace add d5pstv6vks-wq/family-migration-story
   ```
   ```powershell
   claude plugin install family-migration-story@family-migration-story
   ```
6. **Restart Claude Code** (or type `/reload-plugins` in an open session).

The voice tools install the first time you make a video. Claude runs `setup_tts.py` for you. It downloads about 1-2 GB, so keep **at least 5 GB of free disk space**.

### macOS and Linux

Install Node.js 20+, Python 3.10-3.12, ffmpeg, [uv](https://docs.astral.sh/uv/) and espeak-ng with your package manager (for example `brew install node python@3.12 ffmpeg uv espeak-ng`), then do steps 4-6 above in a terminal.

### Update or remove

```bash
claude plugin update family-migration-story@family-migration-story
claude plugin uninstall family-migration-story@family-migration-story
```

## How to use it

Start Claude Code in a folder for this project, give it your family tree, and say what you want:

- "Research where my family came from, using `family.ged`. Write a report with real sources. No video for now."
- "My dad's family is from Mandeville, Jamaica, and came to Brixton in the 1950s. My mum's family is from Kumasi. Here are the names and birth years. Make a migration video."
- "Make a short, 3-minute version of the video for my nan's birthday."

You can also call the skill directly: `/family-migration-story`.

**Tip:** for African family lines, tell Claude the family's **hometown** as well as the birthplace. They are often different, and both are worth researching.

### The stages

Each stage leaves files for the next stage. You can stop at any stage and continue later.

| Stage | What happens | Result |
|---|---|---|
| 0. Intake | The tree is put in one standard format and checked. Claude asks for the stories the family tells (a ship, a suitcase, why they moved, the hometown). | `familytree.json` |
| 1. Research | Each place is researched for the family's years there. Findings are written with sources and confidence grades. World events and "the other side of the story" are added. | `research/dossier.json` |
| 2. Report | The findings become a readable report. Claude shows it to you and asks what is wrong or missing. | `report.html` |
| 3. Story | Claude writes the scenes: one timeline, with "meanwhile…" cuts between the family lines. You see the outline before any voice is made. | `video/src/data/story.json` |
| 4. Video | The voice is made on your computer, and each line is checked with local speech recognition. Then the video is made and checked for loudness and steady text. | 1080p and 720p `.mp4` |

### Confidence grades

Every finding has a grade, and the narration chooses its words to match:

| Grade | Meaning | How the video says it |
|---|---|---|
| documented | A primary source or good scholarship states it | A plain statement |
| probable | The sources point strongly to it | "most likely", "the records point to" |
| tradition | The family or the community tells it, but no record confirms it | "the family says" |
| speculative | Reasonable, but without evidence | "perhaps", "it may have been" |

## Example: the Example family (fictional)

This family is invented. It is in the skill folder at [`assets/example/`](skills/family-migration-story/assets/example). The places, dates and sources are real.

```mermaid
flowchart BT
  joseph["Joseph Example<br/>1898, Mandeville"] --> winston
  clarice["Clarice Example<br/>1902, Mandeville"] --> winston
  winston["Winston Example<br/>1928, Mandeville"] --> michael
  gloria["Gloria Example<br/>1931, Kingston"] --> michael
  kwame["Kwame Mensah<br/>1926, Kumasi"] --> abena
  akosua["Akosua Mensah<br/>1930, Kumasi"] --> abena
  michael["Michael Example<br/>1960, Brixton"] --> jordan
  abena["Abena Example<br/>1958, Kumasi"] --> jordan
  jordan["Jordan Example<br/>1990, Lewisham"]
```

The family knows only the names, birthplaces and years, and two stories:

> "Winston came over in 1955 on a ship to Southampton, with one suitcase and his Bible."
> "Abena came to London in 1976 to train as a nurse."

**What the research found** (each with its source in the report):
- **Mandeville:** laid out in 1816 for the new parish of Manchester, a parish of coffee farms, not sugar estates. *(documented)*
- **Kingston earthquake:** on 14 January 1907 an earthquake and fire destroyed much of the capital. *(documented)*
- **Kumasi:** the old Asante capital became part of the Gold Coast colony on 1 January 1902. *(documented)*
- **Names:** in Akan tradition, Kwame is a Saturday boy, Akosua a Sunday girl and Abena a Tuesday girl. *(documented)*
- **Brixton:** in 1948 the labour exchange nearest the shelter for Windrush passengers was on Coldharbour Lane, Brixton. *(documented)*
- **The ship:** the family does not know the ship's name. The video says so, and it does not claim it was the Windrush. *(tradition)*

| | |
|---|---|
| ![1958-1986, Kumasi to London](docs/example-abena.jpg) | ![1957-1962, Brixton](docs/example-brixton.jpg) |
| **1958-1986 · A journey north.** The mother's line, from Kumasi to London. | **1957-1962 · Brixton.** Family facts and world events appear one by one. |

![1898 to today, the whole family](docs/example-all.jpg)

To make the example video on your own computer (this also tests your set-up), ask Claude Code: *"Run the family-migration-story example to check my set-up."*

## Privacy

Family trees contain the names, dates and places of real people, some of them alive. The skill protects them like this:

- **No names in searches.** Web searches, archive and paper searches and image searches contain only places, years and topics.
- **The voice is made and checked on your computer.** Kokoro, the Windows and macOS voices, and the speech check (faster-whisper) run locally. Your narration is not sent to a cloud voice service.
- **The results stay on your computer.** The report and the video are files on your computer. They are not uploaded anywhere unless you ask.
- **Name searches only with your permission.** Searches by name (slave registers, passenger lists, FamilySearch, Ancestry) happen only if you clearly agree, one search at a time.

Your family tree is processed as part of your conversation with Claude. The rules above stop the data from going further (to search engines, archives or voice services).

## Folder structure

```text
.claude-plugin/          plugin and marketplace definition
skills/family-migration-story/
  SKILL.md               the workflow (the instructions Claude reads)
  references/            research guide, archives by region, story and video guides, data formats
  scripts/               GEDCOM import, tree tools, research tools, report, set-up, speech check, delivery
  assets/template/       Remotion video project template
  assets/example/        the fictional Example family
evals/                   two test scenarios for `claude plugin eval`
docs/                    the pictures on this page
```

## Limits

- This is a research helper, not an official family record. Check important findings against the sources in the report.
- Many Caribbean and African records were made by slave owners, colonial officers or missionaries. Before emancipation, many people were recorded by first name only. The report says what is missing and why; it never fills a gap with an invented fact.
- A surname shared with a slave owner or an estate is a lead for research, never proof of descent. Links between a Caribbean family and a specific African region are usually speculative unless a document or a DNA match to a known relative supports them.
- Some archives do not allow automatic access. The skill gives links that you can open in a browser.
- The borders on the map are today's borders. Dotted routes are representative; if the family's real route is unknown, the narration says so.
- The original skill was tested on macOS. The Windows support in this edition is new: if a step fails, tell Claude what the error says.

## Licence

The code is under the [MIT](LICENSE) licence. Third-party parts have their own licences:

- **Remotion** has its own licence. It is free for individuals and small teams; larger companies need a company licence ([remotion.dev/license](https://www.remotion.dev/license)).
- **Kokoro-82M** is Apache-2.0; **faster-whisper** is MIT; **espeak-ng** is GPL-3.0 (installed separately). **Natural Earth** map data is in the public domain.
- **Wikimedia Commons images** keep their own licences. Each video shows the author and licence of every image on screen and in the closing credits.
