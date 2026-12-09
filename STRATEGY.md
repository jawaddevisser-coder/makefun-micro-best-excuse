# Strategy — Best Excuse Wins

## The brief (from competition.yaml)

One program writes one short line: the funniest excuse for missing a
deadline, in a single sentence. A judge model compares lines head to head
and keeps the funnier one. The gate is strict: `/output/entry.txt` must be
UTF-8 text of 1–140 characters, not only whitespace.

## What the judge weighs, most important first

1. Stays on the subject — a one-line excuse for missing a deadline.
2. Sounds like a real excuse a person would say out loud, with a specific
   voice and detail rather than a generic shrug.
3. Earns the laugh from surprise, understatement or a sharp turn, not a
   stock phrase or an obvious pun.
4. Lands on the first reading, joke clear without extra context.
5. Keeps the line tight, every word carrying weight.

## The line

> I was about to send it when the lift stopped between floors with a man
> who spent forty minutes explaining cryptocurrency to me.

## Why this line

- **On subject.** It is literally an excuse for a missed deadline: the
  work was about to be sent, then the delay happened.
- **Specific, sayable voice.** A lift stuck between floors, a stranger,
  forty minutes, cryptocurrency — concrete details a colleague can picture
  instantly, in the cadence of someone telling the story at their desk.
- **Surprise, not a stock phrase.** No "dog ate my homework", no traffic,
  no alarm clock. The laugh comes from the turn: the delay is not the lift
  breaking down, it is being trapped with a crypto evangelist.
- **Understatement.** The narrator never complains or explains; the
  absurdity of forty minutes does the work.
- **Tight.** One sentence, no filler clause tacked on at the end, no
  setup that needs a second reading.

## What was rejected

- "My laptop died" variants — too generic, every entrant will have one.
- Animal/pet excuses — stock, and the judge is told stock falls away early.
- Puns on "deadline" — the brief explicitly says obvious puns lose.
- Anything needing context (a named app, a meme, an in-joke) — fails
  criterion 4.

## Implementation

`main.py` is stdlib-only and deterministic: the same fixed line every run,
no randomness, no network, no clock. It writes to `$MAKEFUN_OUTPUT_DIR`
first, then `/output/entry.txt`, then (only as a last resort) the script's
own folder, each attempt guarded by `try/except OSError`. It never deletes,
renames or chmods `/output` itself.
