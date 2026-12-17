# Screen atlas

Photographs every page, tab, menu and dialog of your web app as a signed-in user, records which
screens link where, and commits it all to git. Later runs re-shoot only the screens whose code
merged PRs changed, and a review pass looks across the shots for confusing screens and patterns
that drifted apart.

![The atlas map of a small app](../../.assets/screen-atlas/map.png)

## How it works

`scripts/atlas.ts` crawls the running app from a signed-in browser with a pinned clock and no
animation, so the same screen renders the same pixels every time. It follows links, opens tabs
and popups, and skips anything that sounds like it changes data. Each run is one JSON file, and
every run shares one pool of screenshots, so a screen that did not change costs nothing new.

To decide what to re-shoot, it follows each route's imports from its page and layout files. A
file only a few screens import belongs to them; a file most screens import is shared code, so it
samples one screen per section first and re-shoots everything only when those samples changed.

The output includes `atlas.html`, a pan-and-zoom map with a section box per area of the app, a
thumbnail per screen, the links between them, and a picker for every past run. Native apps are
shot on a simulator and imported into the same format.

The skill is adapted from one shared with me, and the map follows the screen canvas of
[Revyl's Atlas](https://revyl.com/atlas/).

## Use it

Say "build a screen atlas" in the repository of a web app you can run locally with seed data. It
needs Bun or Node 22.18 or later, `git`, ImageMagick, and Playwright; see
[what each skill needs](../../REQUIREMENTS.md).
