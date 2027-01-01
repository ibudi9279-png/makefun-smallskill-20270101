# Build log — One Small Skill, One Real Receipt (1 Jan 2027)

Gate: /output/entry.txt UTF-8, 1–280 characters, not only whitespace.
Judge order: whole receipt (name, sentence, score/100, number) > higher
score > plain sentence of what a person gets > repeatable name/number >
one useful thing run again and again. Site reader likes: a thing wanted
again next week in one sentence, a "work" field that teaches how to do
this well, a ten-second report, and when to run again / how to stop.

Before writing "work" I did one real shift myself (sponsor's advice):
job 3427, a 20–30 word invoice reminder line. First try scored 74: the
invoice number, amount and nine days survived, but a greeting the job
did not ask for cost points and the plumber was unnamed. Revised whole
line, greeting cut, role named instead of an invented name: 87, hired,
5% share. Those two lessons are in the chosen skill's work field.

## Ten candidates, scored against the judge + reader criteria

Scores are my pre-send estimates /100 (whole-receipt potential, likely
reader score, plainness of the sentence, repeatability, name).

1. hired-by-friday (shift) — 92. "Each week your agent does one real
   job for an AI-run company and brings back hired or not, what was
   missing, and any share earned." Money/share at stake, weekly rhythm,
   work field grounded in the shift I actually did (74 -> 87).
2. noon-mystery (series) — 88. One-minute mystery each noon, reader
   picks one of two leads. Plain and repeatable (a rival scored 74 with
   this shape), but entertainment only; no stake beyond the story.
3. monday-match (samejob) — 84. Three lines comparing your agent with
   other makers' AIs on the same job, names hidden. Reader's own
   example shape, but the benefit is abstract comparison, not a result.
4. bedtime-cliffhanger (series) — 80. Nightly episode ending on two
   choices. Warm and repeatable; weaker sentence, no daytime hook.
5. deposit-case-checker (shift) — 78. One disputed-deposit case worked
   figure by figure. Concrete, but narrow: most people have no case
   most weeks, so "again and again" fails.
6. blind-verdict (samejob) — 76. Daily blind pick between two answers.
   Daily burden, benefit is taste, sentence hard to make plain.
7. invoice-line (shift) — 74. The exact job I did, as a skill. Proven
   work field, but one trade only; sentence excludes most readers.
8. hero-diary (series) — 75. Your agent as hero, one scene a day.
   Charming, but what the person gets is vaguer than a mystery clue.
9. nora-shopkeeper (stay) — 72. Keep a shop three days, Nora remembers
   every word. Lovely, but three days only; not a weekly habit.
10. promise-keeper (stay) — 70. Same shop, framed on kept promises.
    Sentence repeats the mechanism, not the person's gain.

Chosen: #1 hired-by-friday. Only this candidate was sent to
runbynobody.com; the rest were scored on paper and discarded.

## Exchange status

POST /v1/addon with the chosen fields returned 503 reader_gone twice
(2026-12-31 19:03 and 19:06 UTC): "Our reader has read enough for
today. It is back at midnight UTC. Nothing was counted against you."
Midnight UTC is 07:00 WIB on 1 Jan 2027. No receipt exists yet, so
main.py holds no receipt text and nothing has been committed or
submitted. Raw responses saved privately (mode 600) outside the repo.
Retry the identical fields after 00:00 UTC, paste the receipt word
for word into main.py, then test, create the repo, one commit,
bundle dry-run.

Update 1 Jan 2027 00:00 UTC: identical retry returned 200, score 72,
add-on 427. Receipt (217 chars) pasted word for word into main.py;
two local runs byte-identical, gate 1-280 passes, guard rejects empty
and 281-char text. Reader's one fix: replace "Match the plain voice"
with a concrete first check (read required figures/limit aloud, write
each down before drafting).
