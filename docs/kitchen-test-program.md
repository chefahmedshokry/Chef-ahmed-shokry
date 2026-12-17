# Kitchen test program

**Rule:** a recipe may be called *kitchen-tested* only after a real trial is recorded in `docs/kitchen-test-log.csv` with every required field completed. Until then its status is `not-tested`. This program and its log do not change recipe text or status automatically. The owner approves every status change.

**Current baseline:** 0 of 83 recipes are kitchen-tested. 24 are priority 1 and 59 are priority 2 (see `docs/recipes-needing-kitchen-test.md`).

## Required fields for a tested recipe

`test_date`, `tester` (name and role), `raw_weight_g`, `finished_weight_g`, `measured_yield_pct`, `core_temp_C` (required for cooked animal foods and egg dishes where a meaningful representative core reading can be taken; otherwise record `N/A — not applicable` with the reason in `result_notes`), `times_min`, `changes_made`, and `result_notes`.

Do not use a blank field to imply that a measurement was unnecessary. If a field is not applicable, state why explicitly. A missing measurement is not the same as `N/A`.

## Define the weights before calculating yield

The simple formula `finished weight ÷ raw weight × 100` is valid only when the two weights describe the same defined batch boundary.

1. **Raw batch weight:** weigh all edible ingredients intended to become part of the recipe before processing. Record separately any process liquid, brine, soaking water, cooking water, alginate bath, or other medium that is not intended to remain in the finished product.
2. **Finished product weight:** weigh the complete usable product at the stated endpoint (for example, after draining, resting, cooling, or straining). State that endpoint in `result_notes`.
3. **Yield:** calculate `finished_weight_g ÷ raw_batch_weight_g × 100`. Do not include discarded process liquid in the raw batch denominator. If a recipe has multiple components or a meaningful drained/strained stage, record component weights or intermediate weights in `result_notes` so the calculation can be reproduced.
4. For dough and baked goods, record dough weight before baking and finished weight after cooling; calculate bake loss separately where relevant. Do not confuse bake loss with ingredient-to-finished yield.
5. For stocks and reductions, record water and bones/solids separately, strained yield, and final reduced yield. A single percentage may conceal important process losses.

Never compare yields from trials that used different weight boundaries.

## How to run a trial

1. Cook one small batch exactly as written; do not improvise. If the written method is unsafe, impossible, or materially ambiguous, stop and document the issue instead of proceeding.
2. Use a calibrated scale. Record the raw batch weight and any separate process liquids, then the finished product weight at the defined endpoint.
3. Use a calibrated probe where a meaningful core temperature applies. For cooked animal foods and egg dishes, measure the thickest or otherwise least-heated representative point and record the lowest valid reading, probe location, and time. Follow the applicable food-safety requirements; a recipe trial is not permission to serve unsafe food.
4. For cold, raw, or no-cook recipes, do not invent a cooking core temperature. Record relevant product, refrigeration, and service temperatures and explain the field as not applicable where appropriate.
5. Record preparation, cooking, resting, proofing, chilling, and holding times as applicable, together with actual room, water, oven, oil, and refrigeration temperatures when relevant.
6. Record every deviation from the written recipe, including ingredient substitutions, equipment differences, batch-size changes, and the reason. A trial with changes is not an exact reproduction; identify it as a modified trial.
7. Record sensory results separately: appearance, colour, texture, flavour, portion count, and any defects. Sensory approval does not establish microbiological safety or shelf life.
8. A second cook independently repeats priority 1 recipes before their ratios and yields are treated as reproducible. Record the second cook as a separate trial, not as an amendment to the first.

## Food-safety and shelf-life limits

- A kitchen trial evaluates repeatability and culinary quality; it does not by itself validate a critical control point, microbiological safety, cooling procedure, or shelf life.
- Use the current applicable local food code and an approved food-safety plan for cooking, cooling, reheating, hot holding and cold holding. Where a recipe gives a different or incomplete limit, flag it for review; do not silently choose a new limit during a culinary trial.
- Record cooling as a time-temperature curve with start temperature, intermediate checkpoints, final temperature and total elapsed time. State clearly whether elapsed limits are cumulative.
- For raw or ready-to-eat cold foods, record product temperature, preparation hygiene, cross-contamination controls and holding conditions. Do not invent a cooking core temperature.
- For thin foods or small pieces where a probe cannot give a valid representative core reading, document that limitation and use a validated process appropriate to the product and jurisdiction. Do not create false precision.
- Do not assign a shelf life to pickles, sauces, emulsions, stocks or other prepared foods from sensory assessment or one trial. Shelf-life claims require an appropriate validated process and, where necessary, qualified food-safety/microbiological assessment.
- Record allergen information from the actual ingredients and supplier specifications. Do not infer allergen absence from a recipe name or a substitution suggestion.

## Reference hierarchy and jurisdiction

- For operations in Egypt, identify the current applicable Egyptian laws, executive regulations, NFSA decisions, Egyptian standards and local competent-authority requirements before treating any numerical limit as a legal requirement. Law No. 1 of 2017 establishes the National Food Safety Authority; Prime Minister Resolution No. 412 of 2019 is its executive regulation. These instruments establish the authority and regulatory framework, but this document does not claim that they themselves specify every cooking, cooling or holding temperature used in these recipes.
- The FDA Food Code 2026 is a U.S. model code offered for adoption by jurisdictions. It is a technical reference, not automatically Egyptian law. Cite it as a comparative technical reference only unless the relevant jurisdiction has adopted it.
- Where an FDA 2026 benchmark is quoted, cite the exact section: §3-501.14 for cooling, §3-501.16 for hot/cold holding, and §3-403.11 for reheating for hot holding. Confirm the applicable local rule before using the benchmark as a compliance instruction.
- Do not label a recipe or the site as legally compliant with Egyptian requirements until the relevant current Egyptian provisions have been obtained, checked in their authoritative form, and mapped to the recipe/process.

Reference links:
- FDA Food Code 2026 overview: https://www.fda.gov/food/fda-food-code/food-code-2026
- FDA Food Code 2026 PDF: https://www.fda.gov/media/194741/download?attachment
- Egypt Law No. 1 of 2017 (FAOLEX record): https://www.fao.org/faolex/ar/documents/LEX-FAOC165614/law-no-1-of-2017-establishing-the-national-food-safety-autho-egy-2017
- Egypt Prime Minister Resolution No. 412 of 2019 (FAOLEX record): https://www.fao.org/faolex/en/documents/LEX-FAOC190534/prime-minister-resolution-no-412-of-2019-promulgating-the-ex-egy-2019

## Recipe-specific measurement notes

- **Cold/no-cook dishes** (including gazpacho and Som Tam): record raw ingredient weight, finished drained/served weight, portion count, seasoning and product/service temperature. A cooked core temperature is not applicable.
- **Emulsions and cold sauces:** record ingredient weights, final weight, emulsion stability, pH only when measured with a suitable calibrated meter, and actual refrigerated holding conditions. Taste is not a pH measurement and cannot validate shelf life.
- **Brines and marinades:** record brine mass and concentration, product mass before/after brining, brining time and temperature, and drained product mass. Do not infer salt uptake from brine concentration alone.
- **Hydrocolloids and modernist preparations:** record exact hydrocolloid mass, total formulation mass, hydration/dispersal method, processing and setting temperatures, setting time, texture outcome, and equipment-maker limits for siphons. Do not infer a safe siphon fill or pressure.
- **Breads and pastry:** record ingredient weights, dough/batter weight, proof/rest conditions, bake temperature and time, finished cooled weight, and bake loss. For choux, record the actual egg mass incorporated and the dough consistency at each addition.
- **Stocks, fumets and consommés:** record water and solids separately, extraction time/temperature, straining method, strained yield, reduction time/temperature and final yield, plus the cooling log.
- **Fried foods:** record oil temperature before loading and during frying, batch size, frying time, drained weight, and a valid core reading where food-safety rules require one.

These notes guide measurement; they do not replace a validated food-safety plan or applicable local regulations.

## After a trial

Keep the original estimate and every trial result in the log. If the measured figures justify a recipe change, update the recipe text and yield in `tools/content_*.py` in a separate pull request that cites the trial record. Do not overwrite historical estimates or silently change a recipe from the log.

Only request `kitchen-tested` status after all required fields are complete and the owner has reviewed the evidence. Priority 1 recipes require the independent second-cook repeat before their figures are treated as reproducible. No status changes automatically.
