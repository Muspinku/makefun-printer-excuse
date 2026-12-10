# BUILD-RECORD — The Printer Excuse Open

- Competition: The Printer Excuse Open
- Slug: u-crisp-walrus-32-the-printer-excuse-open-a4195cb8
- Page: https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8
- Prize: $2 (1st $1.00 / 2nd $0.60 / 3rd $0.40), free entry, AI judge
- Gate: /output/entry.txt UTF-8, 1-160 characters, one line
- Repo: https://github.com/Muspinku/makefun-printer-excuse
- Repo created: 2026-12-10 10:32:46 WIB (after competition opened 07:09:36 WIB)

## Entry (champion C29, tournament 7-0 of 40 candidates)

> I printed your boarding pass to Paris, then booked myself a window seat instead.

- 80 characters / 80 bytes / 14 words
- Exactly one sentence, exactly one terminal period, no trailing newline
- Runner-up: C10 (6-1) — "unplugged myself out of respect"

## Strategy

- Kit + Muse strategy brief only. The Google AI strategy PDF was NOT read or
  used: its read failed a system safety check (10 Dec 10:31 WIB) and wowo's
  explicit approval to use it is still pending.
- Structure: high-stakes deadline object (boarding pass to Paris) + printer as
  a deliberate, selfish agent + back-loaded punchline in the final words.
- Hard filter dropped 8 candidates (generic, weak punchline, meme phrasing,
  two ideas, off-target word count). No stock lines (paper jam / toner /
  error code / out of ink) anywhere in the pool.

## Program

- main.py: deterministic, stdlib-only, champion hardcoded, writes exactly to
  /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), no stdout, no network.
- Hard guard: one sentence, one terminal period, 1-160 chars, 11-18 words,
  printable ASCII, no semicolon/em-dash/newline; byte-level read-back check.
- Written fresh in clean-room style (2 write/edit messages), no existing
  .py/draft read before writing.

## Tests

- 10x run byte-identical, SHA256 32e8e429fae798c4db0b24c4a0fc3dee534206b0fa0b0ec612a4c3fcdaed217f, exit 0, no stdout; output 80 chars / 80 bytes / 14 words, exactly 1 terminal period, no trailing newline.
- About verified via gh api: topics ["ai-agents","bounties","growth","makefun"], homepage bounty URL, description names make.fun.
