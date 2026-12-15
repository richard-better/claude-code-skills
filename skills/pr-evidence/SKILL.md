---
name: pr-evidence
description: Capture and lay out screenshots and recordings as evidence in a pull request body, uploaded with gh's --attach. Use when adding before and after screenshots or videos to a PR, or improving a PR's evidence.
---

# PR evidence

Evidence is for a reviewer who skims. Each piece proves one claim from the PR, and the reviewer
should see the difference at a glance, without reading alt text, playing two videos one after
the other or hunting through a full screen for a 16px change.

## Capture

- **A controlled pair.** Before and after differ only in the change: the same account state,
  data, viewport, expanded menus and copy, recorded by the same script. Anything else that
  differs is a second difference the reviewer has to rule out.
- **A clean frame.** Hide what does not ship: framework dev indicators, "Rendering..." badges,
  devtools, unrelated toasts.
- **Cropped to the change.** A table cell shows a screenshot about 440px wide, so a full
  viewport loses a divider or a fade. Crop both sides of a pair to the same region: the change
  plus enough context to place it.

## Interactions: one synced video

Show an interaction before and after as one video, both sides playing together and synced on the
trigger (the click, tap or keypress), so the reviewer watches both react to the same moment.
Record each a second or two before the trigger until both have settled, note the trigger's
second in each (Playwright's `recordVideo` starts when the page is created), and merge:

```bash
scripts/side_by_side.py before.webm@2.04 after.webm@2.16 -o compare.mp4 --crop 1040:560:240:60
```

It lines up the triggers, holds the shorter side's last frame, and labels each side with the
seconds since the trigger, which backs claims such as "nothing shows for 7 seconds".
`--changes FILE` lists where a recording's picture changes, to find a trigger you did not log.
Extract the frame at the trigger and look at it: the trigger shows on both sides at once.

## Stills: always in a table

Every screenshot sits in a table with its caption in a cell, a single screenshot and a before
and after pair alike. The header names the state, the next row holds the images, and the last
says in a sentence what to see in each:

```markdown
| Before | After |
| --- | --- |
| ![The sent message alone](./before-sent.png) | ![The sent message under its date divider, with the reply indicator](./after-sent.png) |
| Nothing shows a reply is coming. | The date divider and "Generating my reply..." show at once. |
```

Alt text is for screen readers and is never seen by a sighted reviewer, so write both.

## Attach with gh --attach

Upload with `--attach` on `gh pr create`, `gh pr edit` or `gh pr comment`; `--help` on each
explains the flag. Keep the media and a `body.md` together outside the repository, reference
each file from the body by relative path, and run gh from that folder with one `--attach` per
file, written as the body writes it:

```bash
gh pr edit 123 -R owner/repo --body-file body.md \
  --attach ./before-sent.png --attach ./after-sent.png --attach ./compare.mp4
```

gh uploads each file and rewrites its reference in place. What it does not do:

- It rewrites only markdown references, `![alt](./file)` and `[text](./file)`, never an HTML
  `<img src>`.
- A video plays only as `![](./compare.mp4)` alone in its paragraph; in a table cell it becomes
  a link. Put the caption in the sentence above it.
- A file the body never references is appended to the end, out of its table.
- `--body-file` replaces the whole body, so start an edit from
  `gh pr view 123 --json body -q .body`.

Done when `gh pr view` shows a `user-attachments` URL for every piece and no local `./` paths.
