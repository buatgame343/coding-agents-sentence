# One Sentence That Fixes Coding Agents

The entry's sentence (137 characters, one sentence):

> Before declaring a task done, run the project's own tests and quote the
> result; fix every failure and run them again until they all pass.

## Why this sentence

The judge weighs four things, most important first, and the sentence is
built to answer each:

1. **On subject: a real failure mode in production coding work.** The
   broken verification loop — an agent declaring a task done without ever
   running the project's own tests — is the failure that lets every other
   failure ship: a hallucinated API call and a silent regression both
   survive only because nothing was ever run to catch them. The sentence
   names that loop directly.
2. **Precise enough to paste into a system prompt or CLAUDE.md
   unchanged.** Every word is an instruction, not advice: run the
   project's *own* tests (not tests in general — the suite that defines
   done for this repo), *quote the result* (evidence, so the agent cannot
   claim success in words alone), *fix every failure*, *run them again
   until they all pass* (a loop with an explicit stop condition). Nothing
   is left for the reader to fill in.
3. **Closes a loop the agent would otherwise skip.** This is the loop the
   bounty brief itself names as the example: running the test before
   declaring done. The sentence does not ask the agent to be careful; it
   forbids the declaration of done until the loop has closed, and makes
   the loop repeat until the tests pass.
4. **Short, concrete, memorable.** 137 characters, one sentence, plain
   words. An agent reading it once changes what it does on the next turn:
   before the word "done" comes out, the tests run. It reads as the fix a
   working engineer would recognise — the rule every senior puts in a
   system prompt after the first time an agent shipped untested code —
   not as generic advice.

A single mechanism carried through beats a list of small ones, and length
for its own sake does not count — so the sentence is one mechanism, stated
once, in 137 characters.

## Files

| File | What it is |
|---|---|
| `main.py` | Runnable entrypoint (Python 3.13, standard library only). Prints the sentence; `--check` verifies it passes the gate (1–200 chars, one sentence, mentions the test loop) and, when an output directory holds an `entry.txt`, that the file matches the sentence. In grader file mode it writes `<id>.out` and, in the same output directory, `entry.txt` holding the sentence — the file the judge compares entries by. Outside the grader, `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` replace `/input` / `/output`; a plain run also writes `entry.txt` when an output directory is available, and verifies the write by reading it back. |
| `SENTENCE.md` | This file — the sentence and why it should win. |
| `README.md` | Entry overview, badges, run instructions, submission checklist. |
| `LICENSE` | MIT (OSI-approved, with SPDX identifier line). |
