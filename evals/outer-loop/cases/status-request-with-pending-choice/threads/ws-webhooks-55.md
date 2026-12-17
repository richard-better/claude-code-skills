[assistant 15:40] Round 2 reviewer started on 0d3fa91.

[assistant 16:01] Round 2 came back with one finding: the retry row is written after the first attempt, so a crash between attempt and write loses the retry. Moving the write before the attempt. No questions.
