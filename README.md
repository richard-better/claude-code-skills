# Agent skills

These are my personal development skills, shared by request. Expect frequent changes and the occasional broken thing.

## Install

I built [skillsfile](https://github.com/richard-better/skillsfile) to manage my skills. It lets me pin versions and keep my local edits when I update.

You can also pick skills interactively with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add richard-better/skills
```

## Agent workflows

| Skill | What it does |
| --- | --- |
| [`council`](./skills/council/) | Compare answers from three model providers. |
| [`council-debate`](./skills/council-debate/) | Have council members challenge each other's answers. |
| [`outer-loop`](./skills/outer-loop/) | Manage multiple T3 Code threads from one conversation. |
| [`quota-window`](./skills/quota-window/) | Check usage limits and plan work before the next reset. |
| [`reflect-on-history`](./skills/reflect-on-history/) | Find recurring corrections in past agent sessions. |

## Code and shipping

| Skill | What it does |
| --- | --- |
| [`codebase-design`](./skills/codebase-design/) | Find where a rule belongs and why changes spread across files. |
| [`compound-components`](./skills/compound-components/) | Design React component APIs with props, slots, or shared state. |
| [`full-land`](./skills/full-land/) | Ship changes directly to main. |
| [`pr-evidence`](./skills/pr-evidence/) | Add side-by-side videos and screenshots to a pull request. |

## Evaluation and optimization

| Skill | What it does |
| --- | --- |
| [`hill-climb`](./skills/hill-climb/) | Try changes against a metric and keep the improvements. |
| [`eval-climb`](./skills/eval-climb/) | Turn recurring failures into tests and check fixes on unseen tasks. |

## UI design and review

| Skill | What it does |
| --- | --- |
| [`screen-atlas`](./skills/screen-atlas/) | Map app screens and the links between them with screenshots. |
| [`ui-judge`](./skills/ui-judge/) | Have multiple models independently score UI screenshots. |
| [`ui-climb`](./skills/ui-climb/) | Iterate on a screen using scores from `ui-judge`. |
| [`ui-smells`](./skills/ui-smells/) | Find and remove unnecessary decoration and copy. |

## Diagrams and previews

| Skill | What it does |
| --- | --- |
| [`diagram-rebuild`](./skills/diagram-rebuild/) | Turn a diagram image into editable source. |
| [`show-me`](./skills/show-me/) | Preview a screen, compare options, or explain a system visually. |

## Health records

| Skill | What it does |
| --- | --- |
| [`health-records`](./skills/health-records/) | Extract lab results from PDFs into a CSV. |
| [`health-differential`](./skills/health-differential/) | Review medical records for overlooked possibilities. |

## iPhone utilities

| Skill | What it does |
| --- | --- |
| [`ios-app-cleanup`](./skills/ios-app-cleanup/) | Select and uninstall apps in bulk from a paired iPhone. |

## Credits

- `council` is adapted from [Theo's council skill](https://github.com/t3dotgg/tstack/tree/main/skills/council).
- `hill-climb` and `ui-climb` build on [rebase-energy/hillclimb](https://github.com/rebase-energy/hillclimb). [Theo's thread](https://x.com/theo/status/2114280056784921048) inspired the UI workflow.
- `screen-atlas` is adapted from a skill shared with me. Its map follows [Revyl's Atlas](https://revyl.com/atlas/).
- `ui-smells` draws on [birep's guide to LLM UI smells](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb).

[Recommended skills from other authors](./RECOMMENDED.md)
