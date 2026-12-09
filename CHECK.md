# CHECK.md — local test results

Date: 2026-12-09 (WIB). Entry: Best Excuse Wins
(`u-cukimbekk-best-excuse-wins-ff0b70e9`).

## Entry text

> I was about to send it when the lift stopped between floors with a man
> who spent forty minutes explaining cryptocurrency to me.

- Length: 127 characters (gate: 1–140), single sentence, UTF-8, no trailing
  newline.

## Determinism test (read-only copy, run as `nobody`, cwd=`/`)

- Copied the entry to `/tmp/be-copy`, made it read-only (`chmod -R a-w`,
  then `a+rX` so `nobody` can read it), output dir `/tmp/be-out`
  (writable by `nobody`), `MAKEFUN_OUTPUT_DIR=/tmp/be-out`.
- Run 1: exit 0, sha256
  `d3a80ebc26986539a3a88de62228d4ef4420c9d10f45e5742c45d7f33e98369f`
- Run 2 (same output file): exit 0, same sha256 — byte-identical.

## No-network test

- Same setup under `unshare -n` (no network namespace): exit 0, same
  sha256 `d3a80ebc...98369f`.
- `main.py` imports only `os`; no `socket`/`urllib`/`requests`/`http`
  references.

## Kit check

- `node cli/makefun.mjs check --repo <entry-dir> --worktree` — see
  final report for the result.
