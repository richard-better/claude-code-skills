<h1><img src="./.assets/banner.svg" alt="Agent Skills"></h1>

A personal collection of reusable agent skills, installable with [`skillsfile`](https://github.com/richard-better/skillsfile) or [`skills`](https://github.com/vercel-labs/skills).

The skills are built and tested in [T3 Code](https://github.com/pingdotgg/t3code). Its
`delegate_task` runs subagents on models from different providers, and its thread tools let one
conversation manage others. Some skills need those tools; the rest work in any agent and run
best in T3 Code.

## Skills

<table>
<tr>
<td width="34%" valign="top" rowspan="1">
<code>01</code>
<h3>Ask many models</h3>
Put one question to models from different labs and see where they agree.
</td>
<td width="33%" valign="top">
<a href="./skills/council/"><strong><code>council</code></strong></a><br>
Ask models from three labs the same question and see where they agree, adapted from <a href="https://github.com/t3dotgg/tstack/tree/main/skills/council">tstack</a><br>Say <em>"council"</em>
</td>
<td width="33%" valign="top">
<a href="./skills/council-debate/"><strong><code>council-debate</code></strong></a><br>
Debate rounds for <code>council</code>: each member rebuts the others<br>Say <em>"council, debate this"</em>
</td>
</tr>
</table>

<table>
<tr>
<td width="34%" valign="top" rowspan="2">
<code>02</code>
<h3>Let agents grind</h3>
Hand agents long work and a goal they can measure, and let them keep going.
</td>
<td width="33%" valign="top">
<a href="./skills/outer-loop-t3/"><strong><code>outer-loop-t3</code></strong></a><br>
One thread that launches, unblocks and supervises your other threads<br>Say <em>"outer loop"</em>
</td>
<td width="33%" valign="top">
<a href="./skills/hill-climb/"><strong><code>hill-climb</code></strong></a><br>
Push a measured number toward a target, keeping only real wins<br>Say <em>"hill climb this to X"</em>
</td>
</tr>
<tr>
<td colspan="2" valign="top">
<a href="./skills/eval-climb/"><strong><code>eval-climb</code></strong></a><br>
Turn recurring agent failures into cases and improve the pass rate on unseen tasks<br>Say <em>"eval climb this skill"</em>
</td>
</tr>
</table>

<table>
<tr>
<td width="34%" valign="top" rowspan="5">
<code>03</code>
<h3>Build front ends</h3>
Design, score and catalog your app's components and screens.
</td>
<td width="33%" valign="top">
<a href="./skills/ui-judge/"><strong><code>ui-judge</code></strong></a><br>
Score screenshots with a blind panel of models from different labs, against a default taste or your own<br>Say <em>"judge this UI"</em>
</td>
<td width="33%" valign="top">
<a href="./skills/ui-climb/"><strong><code>ui-climb</code></strong></a><br>
Climb a screen's design, scored by <code>ui-judge</code><br>Say <em>"UI climb"</em>
</td>
</tr>
<tr></tr>
<tr>
<td width="33%" valign="top">
<a href="./skills/screen-atlas/"><strong><code>screen-atlas</code></strong></a><br>
Photograph every screen of your app, map how they link, and re-shoot only what merged PRs changed<br>Say <em>"build a screen atlas"</em>
</td>
<td width="33%" valign="top">
<a href="./skills/compound-components/"><strong><code>compound-components</code></strong></a><br>
Design a React component's API as props, slots or compound parts, and build compound parts that share state and stay type-safe<br>Say <em>"make this a compound component"</em>
</td>
</tr>
<tr></tr>
<tr>
<td width="33%" valign="top">
<a href="./skills/ui-smells/"><strong><code>ui-smells</code></strong></a><br>
Find and cut the eyebrows, glow, fake badges and marketing copy models add to UIs, adapted from <a href="https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb">birep's gist</a><br>Say <em>"de-slop this screen"</em>
</td>
<td width="33%" valign="top">
<a href="./skills/pr-evidence/"><strong><code>pr-evidence</code></strong></a><br>
Show a UI change in a PR as one synced side-by-side video and captioned tables, uploaded with <code>gh --attach</code><br>Say <em>"add evidence to this PR"</em>
</td>
</tr>
</table>

<table>
<tr>
<td width="34%" valign="top" rowspan="1">
<code>04</code>
<h3>For documents</h3>
Turn documents stuck as images back into source you can edit.
</td>
<td width="33%" valign="top">
<a href="./skills/diagram-rebuild/"><strong><code>diagram-rebuild</code></strong></a><br>
Turn a diagram that exists only as an image into editable Excalidraw or <a href="https://github.com/cathrynlavery/diagram-design"><code>diagram-design</code></a> source, checked by a fresh reviewer each round<br>Say <em>"rebuild this diagram"</em>
</td>
<td width="33%"></td>
</tr>
</table>

<table>
<tr>
<td width="34%" valign="top" rowspan="1">
<code>05</code>
<h3>For health</h3>
Turn medical records into data you can track, then have panels of models review them.
</td>
<td width="33%" valign="top">
<a href="./skills/health-records/"><strong><code>health-records</code></strong></a><br>
Turn health PDFs, in any language, into faithful documents and a <code>markers.csv</code> of lab results for trends<br>Say <em>"add these lab results"</em>
</td>
<td width="33%" valign="top">
<a href="./skills/health-differential/"><strong><code>health-differential</code></strong></a><br>
One <code>council</code> per diagnostic role looks for what your records have not flagged<br>Say <em>"second look at my records"</em>
</td>
</tr>
</table>

<table>
<tr>
<td width="34%" valign="top" rowspan="1">
<code>06</code>
<h3>Utilities</h3>
Chores for your own devices.
</td>
<td width="33%" valign="top">
<a href="./skills/ios-app-cleanup/"><strong><code>ios-app-cleanup</code></strong></a><br>
Bulk-uninstall apps from a paired iPhone, picked from a checklist page with App Store icons<br>Run <code>/ios-app-cleanup</code> (manual only)
</td>
<td width="33%"></td>
</tr>
</table>

<details>
<summary><strong>What each skill needs</strong></summary>

| Skill | T3 Code | Model providers | Other skills | System |
|-------|---------|-----------------|--------------|--------|
| council | ⭐ Recommended | 🌐 Three | - | Any |
| council-debate | 🔒 Required | 🌐 Three | `council` | Any |
| outer-loop-t3 | 🔒 Required | One | - | Any |
| hill-climb | ⭐ Recommended | One | - | Python 3.10+ |
| eval-climb | ⭐ Recommended | One | `hill-climb` | Python 3.10+ and an eval runner |
| ui-judge | ⭐ Recommended | 🌐 Two or more | - | `python3` |
| ui-climb | ⭐ Recommended | 🌐 Two or more | `hill-climb`, `ui-judge` | Playwright for web, simulator tooling for native |
| screen-atlas | Not used | One | - | Bun, or Node 22.18 or later; `git`, ImageMagick, and Playwright in the app's repository; for native apps, simulator tooling |
| compound-components | Not used | One | - | Any |
| ui-smells | Not used | One | - | Any |
| pr-evidence | Not used | One | - | `gh` with `--attach` (preview build from `cli/cli`), `python3`, and `ffmpeg` with drawtext |
| diagram-rebuild | ⭐ Recommended | One | [`diagram-design`](https://github.com/cathrynlavery/diagram-design) from cathrynlavery/diagram-design, for its `dd` track | `node`, `npm` and `python3`; its setup installs Playwright with Chromium, Excalidraw, React and esbuild into `~/.cache/diagram-rebuild` |
| health-records | Not used | One that reads PDFs, or at least images | - | [`uv`](https://docs.astral.sh/uv/) |
| health-differential | ⭐ Recommended | 🌐 Three | `health-records`, `council` | [`uv`](https://docs.astral.sh/uv/) |
| ios-app-cleanup | Not used | One | - | macOS with Xcode, `python3`, `curl`, and an iPhone paired with Developer Mode on |

- 🔒 **Required**: the skill calls T3 Code's tools (`delegate_task`, `t3_thread_launch`, `t3_thread_read`, `t3_thread_send`, `schedule_task`) and does not run without them.
- ⭐ **Recommended**: the skill uses T3 Code's tools when they are there and falls back to other harnesses. `hill-climb` builds candidates with Claude Code's `Agent`, another harness's subagents, or one at a time. `council`, and `health-differential` through it, run members with subagents or the labs' CLIs. `ui-judge`, and `ui-climb` through it, can score with lab CLIs (`codex exec`, `claude -p`, `gemini -p`) or API scripts. `diagram-rebuild` builds alone without subagents and runs its reviews through those CLIs.
- 🌐 **Providers**: models from different labs share fewer defaults, so the skill needs access to models from that many providers. `council` reports a missing provider instead of substituting another model.

</details>

## Install

<table>
<tr>
<td valign="top">
<a href="https://github.com/richard-better/skillsfile"><img src="./.assets/skillsfile/demo.svg" alt="skillsfile installs skills from repos through a pinned skills.yaml, and an update keeps your patches"></a>
<br>
<code>Recommended</code>
<h3><a href="https://github.com/richard-better/skillsfile">skillsfile</a></h3>
<strong>Interested in a better way of managing the skills you install?</strong>
List them in one <code>skills.yaml</code>, pinned to exact commits. Rename or patch any skill,
and still update it effortlessly when upstream changes. This whole set, dependencies included:

```yaml
skills:
  council: richard-better/skills
  council-debate: richard-better/skills
  outer-loop-t3: richard-better/skills
  hill-climb: richard-better/skills
  eval-climb: richard-better/skills
  ui-judge: richard-better/skills
  ui-climb: richard-better/skills
  screen-atlas: richard-better/skills
  compound-components: richard-better/skills
  ui-smells: richard-better/skills
  pr-evidence: richard-better/skills
  diagram-rebuild: richard-better/skills
  health-records: richard-better/skills
  health-differential: richard-better/skills
  diagram-design: cathrynlavery/diagram-design
```

Then run <code>npx skillsfile</code>.
</td>
</tr>
</table>

### With the `skills` CLI

```bash
# Pick skills interactively
npx skills add richard-better/skills

# Or install one directly
npx skills add richard-better/skills --skill council
```

Add `-g` to install globally instead of into the current project, and `-a <agent>` to target a specific agent (e.g. `claude-code`, `codex`).

`eval-climb` needs `hill-climb`. `ui-climb` needs `hill-climb` and `ui-judge`, `health-differential` needs
`health-records` and `council`, `council-debate` needs `council`, and `diagram-rebuild` needs
`diagram-design`. To install the whole set, dependencies included:

```bash
npx skills add richard-better/skills --skill council
npx skills add richard-better/skills --skill council-debate
npx skills add richard-better/skills --skill outer-loop-t3
npx skills add richard-better/skills --skill hill-climb
npx skills add richard-better/skills --skill eval-climb
npx skills add richard-better/skills --skill ui-judge
npx skills add richard-better/skills --skill ui-climb
npx skills add richard-better/skills --skill screen-atlas
npx skills add richard-better/skills --skill compound-components
npx skills add richard-better/skills --skill ui-smells
npx skills add richard-better/skills --skill pr-evidence
npx skills add richard-better/skills --skill diagram-rebuild
npx skills add richard-better/skills --skill health-records
npx skills add richard-better/skills --skill health-differential
npx skills add cathrynlavery/diagram-design
```

## Recommended

<table>
<tr>
<td valign="top">
<h3><a href="./RECOMMENDED.md">Skills I recommend</a></h3>
Fifteen skills by other people that I keep reaching for: planning, review, shipping, writing
and design, from <code>mattpocock</code>, <code>t3dotgg</code>, <code>emilkowalski</code> and more.
<a href="./RECOMMENDED.md">See them all</a>.
</td>
</tr>
</table>
