# Council debate

Adds debate rounds to the [`council`](../council/) skill. After models from three labs answer
independently, each one reads the others' answers and rebuts them, so you end up with what is settled and what is really
yours to decide.

![Debate turns three independent answers into what is settled and what is yours to decide](../../.assets/council-debate/debate.png)

## How it works

1. **Round 1.** If the council already answered this brief, the same members debate it.
   For a new brief, `council` collects independent answers. You see the full answers
   before the synthesis. Members who failed sit out the debate.
2. **Debate round.** A file carries the brief, every answer labelled by model and your pushback.
   Each member gets a new `delegate_task` on the same model and answers a fixed rebuttal prompt:
   where the others are right, where they are wrong, and what nobody has said.
3. **Synthesis** splits the result into concessions, resolved debates, unresolved
   disagreements (your real decisions) and new points no first answer had.

One debate round by default, more while a disagreement remains, three at most.

## Use it

Install [`council`](../council/) too. In T3 Code, say "council, debate this" or use
`$council-debate` after a council has answered. See [what each skill needs](../../README.md#skills).
