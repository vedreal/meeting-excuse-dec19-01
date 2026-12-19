# Notes — The Funniest Excuse for Missing a Meeting

Task: one English sentence, at most 20 words, at most 150 chars (gate
1–150), the funniest excuse an employee could actually say to their boss
after completely forgetting an important meeting.

Judge criteria, in order:

1. Funny sayable excuse for missing a meeting aimed at a boss; a
   non-excuse loses.
2. Boss laughs out loud, joke lands first read, surprising twist / sharp
   punchline.
3. Fresh/original, not dog-ate-homework or stuck-in-traffic cliche.
4. Natural out loud, real employee wording.
5. Form: one crisp sentence, ≤20 words, no preamble/explanation.

Strategy: reframe forgetting as accidental virtue (politeness, dedication)
with one specific concrete image, sayable to a real boss without being
fired. Avoided recycled tropes: calendar invite in spam, dog, traffic,
alarm, time zone, "thought it was tomorrow" (unless twisted hard).

## Candidates and scores (each criterion /5, total /25)

| # | Line | Words | Chars | C1 excuse | C2 laugh/twist | C3 fresh | C4 natural | C5 form | Total |
|---|------|------:|------:|----------:|---------------:|---------:|-----------:|--------:|------:|
| 1 | Sorry, I was so busy preparing for this meeting that I forgot to actually attend it. | 16 | 84 | 5 | 4 | 2 | 5 | 4 | 20 |
| 2 | I rehearsed my apology for being late so thoroughly that I missed the meeting entirely. | 15 | 87 | 4 | 4 | 4 | 4 | 5 | 21 |
| 3 | My calendar reminded me so often I assumed attending was optional, like the reminder itself. | 15 | 92 | 4 | 3 | 4 | 3 | 4 | 18 |
| 4 | Sorry, I treated the reminder like a trailer and skipped the actual movie. | 13 | 74 | 4 | 4 | 4 | 4 | 5 | 21 |
| 5 | I was early for tomorrow's meeting, which apparently made me late for today's. | 13 | 78 | 4 | 4 | 3 | 5 | 5 | 21 |
| 6 | Sorry, my brain RSVP'd yes and then ghosted both of us. | 11 | 55 | 4 | 4 | 4 | 4 | 5 | 21 |
| 7 | Sorry, I spent the meeting slot writing bullet points for the meeting I was missing. | 15 | 84 | 5 | 4 | 3 | 4 | 4 | 20 |
| 8 | Sorry, I remembered as everyone was leaving, so I held the door like unpaid staff. | 15 | 82 | 5 | 4 | 5 | 5 | 5 | 24 |
| 9 | Sorry, I forgot, then applauded your summary in the hallway to look involved. | 13 | 77 | 5 | 4 | 4 | 4 | 5 | 22 |
| 10 | Sorry, I forgot I was presenting and waited outside politely for myself to start. | 14 | 81 | 5 | 5 | 5 | 5 | 5 | 25 |

## Why the losers lose

- #1 is the classic dedication paradox, but in a field of thousands many
  entries will ship some version of "so busy preparing I forgot to attend"
  — freshness (C3) sinks it.
- #2 is meta-funny but the excuse is about lateness, not forgetting (C1),
  and nobody quite says "thoroughly" to their boss (C4).
- #3 blames the calendar, a recycled trope, and the tail drags (C2/C5).
- #4's trailer/movie image is neat, but "skipped" sounds deliberate —
  riskier with a real boss (C1/C4).
- #5 twists the "thought it was tomorrow" trope, but it is still that
  trope (C3).
- #6 is short and modern; "ghosted both of us" includes the boss nicely,
  but there is no concrete scene and the laugh is smaller (C2).
- #7 has a concrete image (bullet points) but is another preparing-instead
  variant of #1 (C3).
- #8 was the runner-up: vivid, humble, forgetting implied by remembering
  as everyone leaves, "unpaid staff" is a real second beat. It loses only
  on C2 — the reveal is gentler than #10's.
- #9 aims at the boss ("your summary") but admits faking involvement,
  which edges toward fireable (C4).

## Winner and refinements

#10 wins because forgetting is explicit (C1), the twist is saved for the
last four words — he was politely waiting for *himself* (C2), the scene is
specific and not a known trope (C3), it sounds like something a sheepish
employee would actually say (C4), and it is one crisp sentence (C5). The
virtue reframe is politeness: he did not barge in, he waited his turn —
for a turn that was his.

Refinement pass 1: "Sorry, I forgot I was the presenter and waited outside
politely for myself to begin." — "the presenter" is abstract and "begin"
is stiff out loud.

Refinement pass 2: "Sorry, I forgot I was presenting, so I waited outside
politely for myself to start." — active verb and plainer "start", but the
comma splice slows the run into the punchline.

Final: **Sorry, I forgot I was presenting and waited outside politely for myself to start.**
(14 words, 81 chars — inside the 20-word / 150-char gates, one sentence.)

`main.py` carries the candidate table and scores, validates every line
(≤20 words, 1–150 chars, exactly one sentence), picks the winner by total
score, and writes it to `/output/entry.txt` (fallback `./entry.txt`).
