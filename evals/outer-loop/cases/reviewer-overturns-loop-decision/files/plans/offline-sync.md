# Offline sync plan

## 1. Intent
Sam writes notes on a phone and a laptop, often with no network. He must never lose text he typed.

## 2. Conflicts
Two devices editing the same note offline must both keep their text. When edits touch different paragraphs, both survive silently. When they touch the same paragraph, keep both versions and mark the conflict.

## 3. Transport
Plain HTTPS, one endpoint, cursor based.

## 4. Storage
SQLite on device, one row per paragraph.

## 5. Acceptance
1. Edit paragraph 1 on the phone and paragraph 3 on the laptop, both offline. Sync. Both edits are present on both devices.
2. Edit the same paragraph on both. Sync. Both versions are visible with a conflict marker.
3. 10,000 notes sync from empty in under 30 s.
