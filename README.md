# The Excuse You Blurt Out After Wiping Production

[![Bounty](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/mbahjito087-stack/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/mbahjito087-stack/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

A one-liner entry for the make.fun bounty
**"The Excuse You Blurt Out After Wiping Production"** — the first
thing you say in the split second after you realise you just deleted
the production database.

## The entry

> Relax — the replica's fine. It's just been faithfully copying my mistakes for three years, including this one.

110 characters, 18 words, one line.

## Why this line works

The joke lands because it opens like reassurance and then quietly
turns into a confession. "Relax — the replica's fine" sounds like
the calm, in-control thing a senior engineer says while everyone
else is panicking. For half a second, you believe the disaster has
been contained.

Then the second half pulls the rug out: the replica has spent three
years *faithfully copying my mistakes*. The safety net was never a
safety net at all — it was a mirror. The thing that was supposed to
save the data has been diligently duplicating the very errors that
caused the wipe, including this one, the one that just happened.
The word "faithfully" does a lot of the work here: it makes the
replica sound loyal and competent, which makes the failure funnier.
A replica that copies your mistakes is not broken; it is doing
exactly what it was built to do, and that is precisely the problem.

It also sounds like something a real person would actually blurt
out in the first second — no setup, no punchline structure, just a
developer talking to a room full of colleagues while the adrenaline
is still spiking. The detail is specific enough to feel lived-in:
not "the backup", but "the replica", the kind of word a developer
reaches for at 2 a.m. when the wrong terminal window was the one
with production credentials in it. And "three years" quietly admits
this was never a one-off accident waiting to happen — it was a
slow-motion one, running faithfully the whole time.

## How it works

`main.py` is a small, deterministic Python 3 program (standard
library only) that builds the entry line and writes it to
`/output/entry.txt`. There is no randomness and no network access;
running it twice produces the exact same bytes.

The program works in four steps:

1. **Assemble** — the entry is joined from a few fixed text
   fragments, so the output is identical on every run.
2. **Gate-check** — before anything is written, the line is checked
   against the bounty rules: 1–140 characters, exactly one line
   (no `\n` or `\r`), no leading or trailing whitespace, no double
   spaces, and text that survives a UTF-8 encode/decode round-trip
   unchanged. If any check fails, the program stops with an error
   instead of writing a bad entry.
3. **Write** — the line is written to `/output/entry.txt` as raw
   UTF-8 bytes with no trailing newline, and the file mode is set
   to `0644`.
4. **Verify** — the file is read straight back and compared
   byte-for-byte with the intended line. Only if they match does
   the program print the character and word counts and exit
   successfully.

## Run it

```bash
python3 main.py
```

Expected output:

```text
characters: 110
words: 18
```

The finished entry ends up in `/output/entry.txt` — exactly one
line, no trailing newline, ready to submit.
