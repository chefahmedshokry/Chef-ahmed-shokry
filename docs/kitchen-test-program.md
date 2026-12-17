# Kitchen test program

**Rule:** a recipe may be called *kitchen-tested* only after a real trial is recorded in `docs/kitchen-test-log.csv`, all applicable fields are completed, and the owner approves the status change. No record is generated from estimates or a paper review.

**Current register:** 0 of 83 recipes are kitchen-tested. There are 24 priority-1 and 59 priority-2 trials. Priority is a scheduling aid, not a safety ranking.

## Required evidence

Required for every completed trial: `test_date` (ISO YYYY-MM-DD), `tester` (name and role), a declared `yield_basis` (`mass`, `volume` or `not-comparable`), the corresponding input and finished measurement fields, `measured_yield_pct` (or `not-comparable` when the measurements cannot be compared), `times_min`, `changes_made`, and `result_notes`. The `temperature_required` column must be explicitly set to `yes` or `no` for a recipe before it can be marked kitchen-tested. If `yes`, record `temperature_C` and `temperature_method` using a calibrated instrument and a valid process-specific measurement location. If `no`, leave both temperature fields empty. `review-required` means the decision is unresolved and the recipe cannot be marked kitchen-tested.

## Trial method

1. Confirm the recipe identity, ingredient units and exact method version before starting.
2. Weigh actual ingredients. Do not add unlike units (ml, g, pieces, eggs, bunches) into one total. Record liquids and processing media separately when they are not part of the finished product.
3. Record preparation, cooking, resting and cooling times, plus relevant room, oven, oil and product temperatures.
4. For cooked products, measure the core temperature only where applicable, using a calibrated probe at a representative thickest point and the lowest valid reading.
5. For cold/raw products, record finished mass, product temperature, preparation time and cold-holding controls. Do not fill cooked-weight or core-temperature fields where no cooking step exists.
6. Calculate measured yield only from compatible mass measurements: finished product mass ÷ raw ingredient mass × 100. State exclusions (bones, brine, poaching liquid, discarded trim, garnish) and keep them consistent.
7. pH must be measured with a calibrated pH meter using a defined sampling method. Sour taste, vinegar quantity or a recipe's acid ratio is not a pH measurement.
8. Record every deviation and its reason. Do not adjust a recipe silently during the trial.

## After a trial

A second cook should repeat priority-1 trials before measured figures are treated as reproducible. Update recipe quantities and yields only in a separate reviewed change, move the prior estimate from `estimated_yield` into `previous_estimates` (with the date and reason) in the log, and request owner approval before changing a recipe status.

**Limit:** this program does not itself validate shelf life, commercial preservation, reduced-oxygen packaging, curing, sous-vide schedules or regulatory compliance. Those require a process-specific hazard analysis and competent validation.
