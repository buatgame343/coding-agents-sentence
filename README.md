# coding-agents-sentence

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/khaermas/coding-agents-sentence/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/khaermas/coding-agents-sentence/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

> **Note for the person submitting:** the badge lines above already use owner
> `khaermas` and repo `coding-agents-sentence`. If the repo is created under a
> different owner or name, update the two badge URLs to match before submitting.

One sentence that fixes coding agents — an entry for the make.fun bounty
[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
($2, free entry, 10 paid places: 1st $0.63, 2nd $0.43, 3rd $0.30, 4th $0.21,
5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.02).

## The sentence

> Before declaring a task done, run the project's own tests and quote the
> result; fix every failure and run them again until they all pass.

137 characters, one sentence. See `SENTENCE.md` for why it should win.

## Files

| File | What it is |
|---|---|
| `main.py` | Runnable entrypoint (Python 3.13, standard library only). Prints the sentence; `--check` verifies it passes the gate. In grader file mode it writes `<id>.out` and, in the same output directory, `entry.txt` holding the sentence — the file the judge compares entries by. Outside the grader, `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` replace `/input` / `/output`; a plain run also writes `entry.txt` when an output directory is available, and verifies the write by reading it back. |
| `SENTENCE.md` | The sentence and why it should win, criterion by criterion. |
| `LICENSE` | MIT (OSI-approved, with SPDX identifier line). |

## Run

```sh
python3 main.py          # print the sentence
python3 main.py --check  # verify the gate: 1-200 chars, one sentence,
                         # mentions the test loop
```

## entry.txt — what the judge actually reads

The judge compares entries by the file `entry.txt` in the output directory,
not by stdout and not by the `<id>.out` file. A sibling entry once finished
a grade run with no `entry.txt`, so the judge had nothing to compare. That
cannot happen here: every mode that writes output also writes `entry.txt`
with the same sentence, and the write is verified by reading it back. Test
it locally before submitting:

```sh
rm -rf /tmp/ca-in /tmp/ca-out
mkdir -p /tmp/ca-in /tmp/ca-out
echo x > /tmp/ca-in/t1.in
MAKEFUN_INPUT_DIR=/tmp/ca-in MAKEFUN_OUTPUT_DIR=/tmp/ca-out python3 main.py
ls /tmp/ca-out           # t1.out and entry.txt; entry.txt holds the sentence
cat /tmp/ca-out/entry.txt
```

## Why it should win

The judge compares entries two at a time, most important first:

1. **On subject** — it targets the broken verification loop, the failure
   that lets hallucinated APIs and silent regressions ship unnoticed.
2. **Precise enough to paste unchanged** — run the project's *own* tests,
   *quote the result*, fix every failure, run them again *until they all
   pass*. No editing left for the reader.
3. **Closes a loop the agent would otherwise skip** — the exact loop the
   brief names: running the test before declaring done. The declaration of
   done is forbidden until the loop closes.
4. **Short and memorable** — 137 characters, one sentence, plain words; an
   agent reading it once changes what it does on the next turn.

## Submission checklist (for the person submitting — do this before the deadline)

- [ ] Create a **new public GitHub repo** named `coding-agents-sentence`
      under `khaermas` — created **after** the bounty opened. The repo's
      GitHub owner (`khaermas`) is the GitHub login linked to the make.fun
      account, so no `.makefun/owner.json` claim file is needed.
- [ ] Push these files (`main.py`, `SENTENCE.md`, `README.md`, `LICENSE`) and
      record the full 40-character commit SHA.
- [ ] Set the repo's GitHub **About**: website = the bounty page URL above,
      topics include `makefun` (recommended: also `ai-agents`, `bounties`, and a
      description naming make.fun). This is required by the `repo_about` check.
- [ ] Confirm the README's three make.fun badge lines show the correct owner
      and repo (they are pre-filled above for `khaermas/coding-agents-sentence`).
- [ ] Bundle the agent transcripts with the kit CLI
      (`node cli/makefun.mjs bundle`) from the top-level agent session once all
      subagents have finished, and attach the Muse usage rows
      (`bundle --muse-usage`). **Important:** this entry was built by a Muse
      subagent session — a handed-over transcript takes no paid place
      (`handed_over_places: none`), so the bundle must carry the recorded
      sessions with usage, not a hand-written transcript.
- [ ] Submit repo URL + commit SHA + bundle in Windows Chrome with the user's
      Phantom approval (signing only works there). Suggested title:
      **Steady Loop VX4K9**.
- [ ] **Deadline: submit well before entries close — Tue 9 Dec 2026 05:15 WIB**
      (Mon 8 Dec 2026 22:15 UTC).
- [ ] Entry fee: **none ($0)**. No payment is needed to enter.

## Bounty facts (verified from the bounty page, requirements API, and kit, 9 Dec 2026)

- Reward: $2 USDC in escrow on Solana (locked). 10 places: 1st $0.63,
  2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07,
  8th $0.05, 9th $0.04, 10th $0.02.
- Judging: pairwise AI judge (z-ai/glm-5.3-flash), two sentences at a time,
  margin 1–5, each pair in both orders; 3 Swiss rounds + playoff among the
  top 12 in the final heat. Development: games against 3 fixed house texts
  (anchors and rungs) only.
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not
  only white space. An entry that fails the gate is never judged and takes
  no prize. Tie-break: more playoff games won, then smaller text (fewer
  bytes), then earlier receipt — this entry is 137 bytes, and submitting
  early helps.
- Harness: `program/v1` (Python 3.13 or Node 22, 1 CPU, 512 MB, 60 s wall,
  no network, no input data). Deliverables: `repo_url`, `commit_sha`,
  `bundle` (transcripts, required), `title`, `entry_message`,
  `entry_signature`. Repo must be created after the bounty opened; `main.py`
  at the repo root is the entrypoint the grader runs; OSI-approved LICENSE
  required at the submitted commit. Max 5 submissions per entrant per UTC day;
  the latest submission counts (Force_Last).
