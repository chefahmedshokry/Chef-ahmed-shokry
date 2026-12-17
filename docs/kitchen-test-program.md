# Kitchen test program

**Rule:** a recipe may be called *kitchen-tested* only after a real trial is recorded in `docs/kitchen-test-log.csv` with every required field filled. Until then its status is `not-tested`. Nothing is changed automatically, and the website text is not changed by this file.

**Today:** 0 of 83 recipes are kitchen-tested. 24 are priority 1 and 59 are priority 2 (see `docs/recipes-needing-kitchen-test.md`).

## Required fields for a tested recipe
`test_date`, `tester` (name and role), `raw_weight_g`, `finished_weight_g`, `measured_yield_pct`, `core_temp_C` (for cooked animal foods and egg dishes), `times_min`, `changes_made`, `result_notes`. Set `status` to `kitchen-tested` only when all are filled.

## How to run a trial
1. Cook one small batch exactly as written; do not improvise.
2. Weigh the raw ingredients and the finished product on a calibrated scale; record yield % = finished ÷ raw × 100.
3. Probe core temperatures with a calibrated probe at the thickest part; record the lowest reading.
4. Record times (prep, cook, rest, chill) with the real room and oven temperatures.
5. Write down every change you made and why.
6. A second cook repeats priority 1 recipes before the figures are trusted.

## After a trial
Update the recipe text and yield in `tools/content_*.py` from the measured figures in a separate pull request, keep the old estimate in the log, and only then request the status change. The owner approves each status change.
