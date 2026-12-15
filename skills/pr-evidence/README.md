# PR evidence

Makes the screenshots and recordings in a pull request easy to review: one synced side-by-side
video per interaction, screenshots in tables with visible captions, and everything uploaded with
gh's `--attach` flag so the body references the files where they belong.

## How it works

`scripts/side_by_side.py` cuts a before and an after recording so both start a second before
their trigger, holds the shorter one's last frame, labels each side with the seconds since the
trigger, and stacks them into one MP4. The skill covers capturing a controlled, clean, cropped
pair, laying out stills as tables with caption rows, and writing a body whose local references
`gh pr edit --attach` rewrites to uploaded URLs.

## Use it

Say "add evidence to this PR" or "improve this PR's evidence". It needs a gh build with
`--attach`, `python3`, and `ffmpeg` with drawtext; see
[what each skill needs](../../README.md#skills).
