"""Best Excuse Wins: write one killer excuse line to /output/entry.txt.

Stdlib only. Deterministic: the same line every run, no randomness, no
network, no clock. The line is a single sentence of 1-140 characters.
"""

import os

MAX_CHARS = 140  # the judge's gate: entry.txt must be 1-140 characters

EXCUSE = (
    "I was about to send it when the lift stopped between floors with a "
    "man who spent forty minutes explaining cryptocurrency to me."
)


def _targets():
    """Candidate output paths, best first.

    The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented
    location; the script's own folder is only a last resort so a run
    outside the sandbox still leaves a readable entry behind.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield os.path.join(os.sep, "output", "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "entry.txt")


def main():
    line = EXCUSE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("excuse line outside the 1-140 character gate")
    last_error = None
    for target in _targets():
        try:
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line)
        except OSError as exc:
            last_error = exc
            continue
        return
    raise SystemExit("could not write entry: %s" % last_error)


if __name__ == "__main__":
    main()
