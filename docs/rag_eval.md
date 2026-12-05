# Lab 2d — RAG evaluation

Team: ____  ·  Question set: `eval/rag_questions.jsonl` / `eval/reference_questions.jsonl` (circle one)
Model (`DUKKAN_MODEL`): ____  ·  Judge (`JUDGE_MODEL`): ____  ·  Embedding model: ____

## Scores

Paste the row that `python eval/evaluate_rag.py --label <name>` prints. Record every run, even when a score gets worse.

| Run | Questions | Hit rate @5 | MRR | Correctness | Faithfulness | Citation accuracy | What changed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| baseline | | | | | | | nothing (Lab 2a solution) |
| | | | | | | | |

## The three worst cases (step 3)

| Question ID | Failed at (retrieval / answer) | Why, in one line | Fix to try (slide 28) |
| --- | --- | --- | --- |
| | | | |
| | | | |
| | | | |

## The one change we made (step 4)

- Change:
- Why we expected it to help:
- Why the scores moved (one sentence, even if they got worse):

## Spot check (judge vs us)

Read two answers yourself. Did you agree with the judge's verdict? If not, which one and why:

## Through the coordinator (step 6)

Lab 2a question 1 ("Can I return shoes I wore once?") through `dukkan_coordinator`: routed to ____ , cited ____ .
