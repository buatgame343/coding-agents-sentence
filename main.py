#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Entry for the make.fun bounty "One Sentence That Fixes Coding Agents"
(https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

The program writes one sentence to /output/entry.txt: a system-prompt line
for AI coding agents that targets a real failure mode -- the broken
verification loop, where an agent declares a task done without ever running
the project's own tests, so hallucinated APIs and silent regressions ship
unnoticed. The judge compares entries two at a time on whether the line is
on subject, whether it names the behaviour precisely enough to paste into a
system prompt or CLAUDE.md unchanged, whether it closes a loop the agent
would otherwise skip, and whether it is short and concrete enough to act on
after one reading. A sealed gate checks that entry.txt is UTF-8 text of 1
to 200 characters, not only white space.

The sentence (137 characters, one sentence):

    Before declaring a task done, run the project's own tests and quote the
    result; fix every failure and run them again until they all pass.

Usage:
    python3 main.py            # print the sentence to stdout; also writes
                               # entry.txt when MAKEFUN_OUTPUT_DIR is set
    python3 main.py --check    # verify the sentence passes the gate
                               # (1-200 chars, one sentence, mentions the
                               # test loop) and that entry.txt matches

Grader file mode (program/v1): the grader runs the program with input files
under MAKEFUN_INPUT_DIR (default /input) and an output directory under
MAKEFUN_OUTPUT_DIR (default /output). For each <id>.in file the program
writes <id>.out holding the sentence, and alongside it entry.txt holding
the same sentence -- the file the judge compares entries by. Outside the
grader, MAKEFUN_OUTPUT_DIR replaces /output.

Python 3.13, standard library only, deterministic, no network.
"""

import os
import sys

SENTENCE = (
    "Before declaring a task done, run the project's own tests and quote "
    "the result; fix every failure and run them again until they all pass."
)

MAX_CHARS = 200


def write_entry_txt(output_dir, text):
    """Write the sentence as entry.txt in the output directory."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the judge compares entry.txt, so a silent short write
    # would leave the entry with nothing to be judged on.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise IOError("entry.txt read-back mismatch: wrote %d chars, "
                      "read %d" % (len(text), len(written)))
    return path


def resolve_output_dir():
    """Output dir: MAKEFUN_OUTPUT_DIR, else /output if it exists."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return None


def main(argv):
    if len(argv) > 1 and argv[1] == "--check":
        return check_entry()

    if len(argv) > 1:
        print("usage: main.py [--check]", file=sys.stderr)
        print("known modes: (no args) print the sentence; --check verify it",
              file=sys.stderr)
        return 2

    # Grader file mode: input files present under MAKEFUN_INPUT_DIR.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = resolve_output_dir()
    in_files = []
    if os.path.isdir(input_dir):
        in_files = sorted(
            name for name in os.listdir(input_dir) if name.endswith(".in")
        )
    if in_files:
        if output_dir is None:
            print("error: no output directory (set MAKEFUN_OUTPUT_DIR)",
                  file=sys.stderr)
            return 1
        for name in in_files:
            stem = name[:-3]
            out_path = os.path.join(output_dir, stem + ".out")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(SENTENCE)
        # entry.txt is written once, after all .out files: the judge reads
        # this one file, and writing it per input file only repeats the
        # same write and read-back verification for no benefit.
        write_entry_txt(output_dir, SENTENCE)
        print(SENTENCE)
        return 0

    # Plain run: print the sentence; also write entry.txt when an output
    # directory is available.
    print(SENTENCE)
    if output_dir is not None:
        write_entry_txt(output_dir, SENTENCE)
    return 0


def check_entry():
    """Verify the sentence passes the bounty gate. Exit 0 = pass."""
    failures = []
    text = SENTENCE
    if not (1 <= len(text) <= MAX_CHARS):
        failures.append(
            "length %d chars, gate requires 1-%d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        failures.append("sentence is only white space")
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("not exactly one sentence (one terminal full stop)")
    for word in ("test", "run"):
        if word not in text.lower():
            failures.append("sentence does not mention %r" % word)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append("not UTF-8 encodable: %s" % exc)
    # If a previous run already wrote entry.txt into the output directory,
    # verify the file the judge actually reads holds exactly this sentence:
    # a stale entry.txt from an earlier wording would be judged instead.
    output_dir = resolve_output_dir()
    if output_dir is not None:
        entry_path = os.path.join(output_dir, "entry.txt")
        if os.path.isfile(entry_path):
            with open(entry_path, "r", encoding="utf-8") as f:
                on_disk = f.read()
            if on_disk != text:
                failures.append(
                    "entry.txt on disk (%d chars) does not match the "
                    "sentence (%d chars)" % (len(on_disk), len(text))
                )
    if failures:
        for failure in failures:
            print("FAIL: %s" % failure, file=sys.stderr)
        return 1
    print("OK: %d chars, one sentence, test loop, UTF-8" % len(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
