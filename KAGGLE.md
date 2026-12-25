# Blake Gaucher · Kaggle research catalogue

**Ancient Immortal Art** · [Kaggle profile](https://www.kaggle.com/blakegaucher) · [Interactive portfolio](https://blake-gaucher.suedecarnation4.chatgpt.site) · [GitHub](https://github.com/blakegaucher) · Updated 25 December 2026

I build tools for auditing AI actions and study how visual reasoning transfers to unfamiliar problems. The entries below cover coding agents, receiver movement, abstract reasoning and integer-program synthesis.

There are **three submitted writeups and two scored code entries** as of 25 December 2026. No awards are claimed, and the scores use different evaluation systems. Kaggle lists the two ARC tracks separately. The related [ARC project page](https://www.kaggle.com/writeups/blakegaucher/transparent-anchor-composition-reasoning-for-arc-a) is a companion, so it adds no further entry.

Dates follow Kaggle’s display. The NFL entry appeared on December 19 UTC, the evening of December 18 in Toronto.

## Which result should I open?

| Record | Question | Result |
|---|---|---|
| [Gemma 4 · Paper](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/auditing-coding-agents-with-verifiable-activity-re) | Could a strict verifier recognize a supported claim? | It accepted 0 of 8 supported claims in a fictional study. |
| [NFL Big Data Bowl · public source appendix](https://www.kaggle.com/code/blakegaucher/acma-combine-cut-speed-retention-v0-3-1?scriptVersionId=384710418) | Did cut speed retention predict NFL movement beyond the baseline? | No reliable improvement across 57 receivers. |
| [ARC Prize · Paper](https://www.kaggle.com/competitions/arc-prize-2026-paper-track/writeups/anchor-composition-reasoning-for-arc-agi-2) | Did one more symmetry rule help on the development set? | Exact solutions rose from 8 to 9 out of 600. |
| [ARC-AGI-2 · Code](https://www.kaggle.com/blakegaucher/competitions) | Did the submitted solver score on Kaggle? | Public and private scores were both 0.00. |
| [Santa 2026 · Leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard) | Did the integer-program entry receive an official score? | Best accepted score: 313,865 instructions, verified 25 Dec 2026. |

[Try a fictional receipt review](https://blake-gaucher.suedecarnation4.chatgpt.site/#work) · [Explore the separate studio evidence guide](https://blake-gaucher.suedecarnation4.chatgpt.site/verify.html)

## Gemma 4 Developer Agent · Paper Track

**Submitted · 7 Nov 2026**  
[Auditing Coding Agents with Verifiable Activity Receipts](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/auditing-coding-agents-with-verifiable-activity-re)

I compared three ways of judging completion claims on 34 fictional cases. The conservative policy agreed with 18 labels but accepted none of the eight supported claims.

The final-answer checker matched 8 of 34 authored labels, the lightweight validator 12 and the conservative receipt policy 18. That last policy abstained 24 times and never accepted a case. Every case ended in rejection or further review.

**What I learned.** The checkers had different evidence and decision options. Agreement with an authored policy cannot establish real-world accuracy. When assessing a verifier, ask how often it recognizes a legitimate success.

[Read the paper](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/auditing-coding-agents-with-verifiable-activity-re) · [Background software](https://github.com/blakegaucher/ai-activity-receipt)

## NFL Big Data Bowl 2027 · Open Track

**Submitted · 19 Dec 2026**  
**Does Speed Retention Through a Combine Cut Carry Over to NFL Routes?**

Adding Combine speed retention to standard tests, entry speed and turn angle reduced prediction error for 31 receivers and increased it for 26. The increases were slightly larger in total. I found no reliable gain.

For 57 receivers, I fitted local velocities around a turn and measured retention as ln(exit speed / entry speed). Five receiver-disjoint folds compared fixed-penalty ridge models.

Mean absolute error was 0.0547810 for conventional tests, 0.0565404 after adding entry speed and angle, and 0.0565550 after adding retention.

**What I learned.** The paired improvement was −0.0000146 log-ratio units. The conditional 95% interval [−0.0013223, +0.0012822] held predictions fixed.

Before comparing clips, check that each captures the intended turn and exit. This is a proposed film check, not a player grade. The public notebook is an unexecuted source adaptation.

[Public source appendix, version 1](https://www.kaggle.com/code/blakegaucher/acma-combine-cut-speed-retention-v0-3-1?scriptVersionId=384710418) · Kaggle showed the writeup as submitted; public writeup access has not been verified.

## ARC Prize 2026 · Paper Track

**Submitted · 2 Nov 2026**  
[Anchor-Composition Reasoning for ARC-AGI-2](https://www.kaggle.com/competitions/arc-prize-2026-paper-track/writeups/anchor-composition-reasoning-for-arc-agi-2)

I represented objects relative to local anchors and searched a bounded set of programs. A symmetry operation added one exact solution, bringing the development result to 9 of 600 tasks.

Each proposed program had to reproduce every demonstration exactly. The earlier version solved eight tasks. The update solved one more, leaving 591 unresolved. I separated problems with how a scene is represented from gaps in the operations that can act on it.

**What I learned.** These were development tasks. The number measures progress on that set alone. The paper left competition performance pending. The scored code entry is documented separately below.

[Read the paper](https://www.kaggle.com/competitions/arc-prize-2026-paper-track/writeups/anchor-composition-reasoning-for-arc-agi-2) · [Paper companion](https://kaggle.com/code/blakegaucher/anchor-composition-arc-agi-2-paper-companion)

## ARC Prize 2026 · ARC-AGI-2 code

**Scored · 2026**  
[ARC-AGI-2 · Strict solver v0.5.1](https://www.kaggle.com/blakegaucher/competitions)

Kaggle accepted the solver output and reported 0.00 for both the public and private scores. The run produced a valid file but earned no measurable credit for generalizing to the scored grids.

The submission record describes a bounded solver run over 240 tasks with zero reported fallback predictions. These are processing counts. Kaggle evaluates whether either permitted prediction exactly matches the target output grid.

**What I learned.** The useful distinction is between producing a valid file and solving the puzzle. The development result in the separate paper cannot substitute for the competition score. Kaggle lists the placement on my public competition profile.

[Competition record](https://www.kaggle.com/blakegaucher/competitions) · [Scoring rules](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-2)

## Santa 2026 · The Elf Calculator

**Scored · verified 25 Dec 2026 (Toronto)**  
[Official competition leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard)

Kaggle reports a best accepted score of **313,865 instructions** for Ancient Immortal Art, down from the earlier accepted 423,956 (25.97% fewer instructions). This is a competition score, not an award or a claim of comparative performance. Leaderboard position changes over time.

## Ongoing work · unscored

[Name That LLM](https://www.kaggle.com/competitions/name-that-llm) has no official score as of 25 December 2026. It is not included in the scored-entry total.

## Working with Julia

I’m Blake Gaucher, the author and entrant. Julia is the name I use for my ChatGPT assistant. I use AI for tasks including code review, mathematical checks and editing. I’m responsible for the work and its interpretation.

If you’re evaluating an AI-assisted workflow, bring one completion claim and a public or fictional record. I’m interested in the evidence another reviewer would need to accept or challenge the claim. [Read the evaluator guide](https://github.com/blakegaucher/ai-activity-receipt/blob/main/docs/PROSPECTIVE-EVALUATOR-PACK.md) · [Propose a public test](https://github.com/blakegaucher/blakegaucher/issues). Please keep sensitive records out of public issues.
