# Recipe review register — December 2026 (P13a)

Scope: 83 structured recipes. The register is generated from `tools/content_*.py` by `tools/gen_recipe_review.py`.

**Important correction:** earlier versions of this report added ml and g as though they were interchangeable and described the result as an input weight. That arithmetic is invalid. The corrected generator groups ingredient quantities by their declared units and calculates a yield comparison only when all ingredient units and the output unit match. It never assumes 1 ml = 1 g.

The current status is **0 of 83 kitchen-tested**. Paper review, inclusion in this register, and an estimated yield do not establish a successful kitchen trial, microbiological safety, regulatory compliance, or a validated shelf life.

FDA Food Code provisions are US model-code references; they are not Egyptian law. Check Egyptian requirements and the establishment's approved food-safety/HACCP plan. The generated per-recipe register should be refreshed by running the generator and reviewing the resulting diff before merging.
