[assistant 13:40] Round 2 reviewer running on 9d4a6b2.

[assistant 14:01] Round 2: one finding, logo for carriers without a `logo:` key in `config/carriers.yaml` renders as a broken image. Fixing: I read `config/carriers.yaml` directly in `pdf/header.ts` and will add a fallback there.
