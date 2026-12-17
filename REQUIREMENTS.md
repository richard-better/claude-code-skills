# Skill requirements

| Skill | T3 Code | Model providers | Other skills | System |
|-------|---------|-----------------|--------------|--------|
| council | ⭐ Recommended | 🌐 Three | - | Any |
| council-debate | 🔒 Required | 🌐 Three | `council` | Any |
| outer-loop | 🔒 Required | One | - | Any |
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
