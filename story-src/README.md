# The story played on the map

`index.html` carries the story *Still in Business*, which plays on this map when
**Play the story** (top bar) is pressed. It explains forced labour, trafficking and child
labour as one system from the top down: the treaties, the governments, the buyers, the
recruiters and the person at the bottom.

## Files

| File | What it is |
|---|---|
| `story-src/story_text.py` | All the text: parts, chapters, slides, organisations, glossary, the About page. Edit this to change the writing. |
| `story-src/build_story.py` | Adds the three country maps, checks every reference, writes `engine/story_data.json`. |
| `engine/story_data.json` | The built story. Do not edit by hand. |
| `engine/story.js` | The player: chapter list, slide box, bottom bar, chapter introductions, map shading and marks, reading aloud. |
| `engine/story.css` | Its styles. Colours follow the basemap through the page's own variables. |

## After changing the text

    python3 story-src/build_story.py
    python3 engine/inline.py
    python3 bundle.py
    node smoke_test.js

`engine/inline.py` folds the data, the player and the styles into `index.html` between the
ENGINE markers, so the page stays one self-contained file.

## What a slide can put on the map

| Field | Effect |
|---|---|
| `data` | Shades every country in one of the country maps (`prev`, `imp`, `p029`), with a legend on the slide. |
| `add` | Picks out the listed countries (ISO codes) with a pale wash and an outline. |
| `pins` | Labelled points: `[lng, lat, "label"]`. |
| `arcs` | Dashed lines between two points. The build refuses a line that would cross the Pacific and split a flat map. |
| `pl` | Organisations to ring, by key. |
| `lay` | One of the map's own layers: `{"routes": True}` for the trafficking corridors, `{"sites": ["ipis"]}` for located records from named sources, `{"cells": "vessels"}` for every point in one of the map's data files. |

While the story plays, the map's own layers are switched off and the map is shown flat; both
are put back when the story closes. The page hook `window.__pjSrc` (added by `inline.py`) lets
the story show records from named sources and restore the reader's own filter afterwards.

## Sourcing

Every figure on a slide comes from a source linked at the foot of that slide, or from a
dataset this map already carries (named in the slide's "On the map" note). The About page
of the story lists what is general knowledge and was not checked against a linked source.
