"""Generate honest recipe-review and kitchen-test documents.

Input quantities are grouped by their declared units. No ml-to-g conversion is
assumed. A yield ratio is shown only when every ingredient and the output use
the same unit. Paper review is not represented as scientific or kitchen validation.
"""
import csv
import glob
import importlib
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
TESTED = {}  # code -> complete, owner-approved real trial record; never auto-populated.
FIX = {
    'BKY-002':'Yield estimate corrected on paper; actual bake loss and finished weight still require a trial.',
    'PDC-003':'Yield estimate corrected on paper; egg quantity used and finished weight still require a trial.',
    'PDC-001':'Cooling control wording added; validate the actual process and record product temperatures.',
    'RPG-001':'Yield estimate corrected on paper; weigh cooked rice and vermicelli separately and together.',
    'RPG-002':'Yield estimate corrected on paper; weigh the finished pilaf.',
    'RPG-005':'Recipe identity and test instructions require confirmation against the source recipe.',
    'CUI-012':'Produce-washing wording corrected; this does not validate microbiological safety.',
    'CUI-018':'Produce-washing wording corrected; this does not validate microbiological safety.',
    'VEG-003':'Soaking step added as a culinary instruction; validate time, temperature and finished yield.',
    'MOD-003':'Siphon fill instruction refers to the manufacturer fill line; follow the exact model manual.',
    'FSH-004':'Temperature instruction needs a validated probe method suitable for the product thickness.',
    'STK-004':'Bilingual wording corrected; timings and yield remain estimates.',
    'MPG-001':'Brine concentration and duration remain unvalidated practice; measure and record the actual process.',
}
HIGH_PREFIX = ('BKY','PDC','MOD')
HIGH = set(FIX) | {'GM-002','GM-004','SAU-005','MPG-005','STK-008'}
MEASURE = {
 'BKY':'Dough mass before and after baking, hydration calculation from declared units, proof conditions and bake loss.',
 'PDC':'Actual mass of paste/filling, egg quantity used, finished mass and texture after cooling.',
 'MOD':'Exact hydrocolloid mass, batch mass, set temperature/time and equipment model/settings where relevant.',
 'RPG':'Dry input mass, added liquid actually used, cooked mass, holding and cooling record.',
 'SAU':'Final mass or volume (state which), reduction time, viscosity and holding temperature/time.',
 'STK':'Water and bones/vegetables input separately, strained mass or volume, reduction and cooling record.',
 'SOU':'Final mass or volume (state which), thickener mass, cooking time and cooling record.',
 'FSH':'Raw and finished mass, validated core-temperature method where applicable, cook time and method.',
 'MPG':'Raw and finished mass, brine concentration/time where applicable, core temperature and cook time.',
 'GM':'Finished mass, ingredient/process measurements, pH only if measured with a calibrated meter, and cold-holding record.',
 'VEG':'Raw and finished mass, oil uptake where measurable, cooking time and texture.',
 'FND':'Raw and finished mass, cooking time and core temperature only where relevant.',
 'CUI':'Ingredient mass by unit, finished mass, portion count and core temperature only where relevant.',
}
# Explicit review flags; these are operational prompts, not a substitute for recipe-level hazard analysis.
CORE_TEMP_REQUIRED = {
 'FSH-001','FSH-002','FSH-003','FSH-004','FSH-005',
 'MPG-001','MPG-002','MPG-003','MPG-004','MPG-005',
 'FND-002','FND-003','GM-004',
 'CUI-005','CUI-006','CUI-007','CUI-008','CUI-009','CUI-016','CUI-017',
 'PDC-001','PDC-002','PDC-004'
}

def load():
    rows = []
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'content_*.py'))):
        name = os.path.basename(f)[:-3]
        if name.endswith('_ext'):
            continue
        module = importlib.import_module(name)
        rows.extend(getattr(module, 'RECIPES', []) or [])
    return rows

def grouped_inputs(recipe):
    groups = defaultdict(float)
    for item in recipe.get('ing', []):
        unit = str(item.get('unit') or 'g').strip()
        groups[unit] += float(item['qty'])
    return groups

def input_summary(recipe):
    groups = grouped_inputs(recipe)
    return '; '.join(f'{amount:g} {unit}' for unit, amount in sorted(groups.items()))

def comparable_yield(recipe):
    groups = grouped_inputs(recipe)
    output_unit = str(recipe.get('unit') or '').strip()
    if not output_unit or not groups or set(groups) != {output_unit}:
        return 'not comparable'
    total = groups[output_unit]
    if total <= 0:
        return 'not calculable'
    return f'{100 * float(recipe["yld"]) / total:.1f}% (same declared unit; estimate only)'

def priority(code):
    return 1 if code in HIGH or code.split('-')[0] in HIGH_PREFIX else 2

def main():
    rows = load()
    codes = [r['code'] for r in rows]
    if len(codes) != len(set(codes)):
        raise ValueError('Duplicate recipe codes found')
    n = len(rows)
    root = os.path.join(os.path.dirname(__file__), '..', 'docs')
    os.makedirs(root, exist_ok=True)

    review = f'''# Recipe review register — December 2026 (P13a)

Scope: {n} structured recipes loaded from `tools/content_*.py`. This register records a limited paper review and follow-up needs; it is not a certification, a complete hazard analysis, a legal-compliance assessment, or a kitchen test.

## Status definitions

- **Listed for paper review:** recipe was included in the register. This label alone does not claim that every technical detail was independently verified.
- **Kitchen-tested:** a real trial was performed, all required measurements were recorded in `docs/kitchen-test-log.csv`, and the owner approved the status change.
- **Not tested:** no qualifying kitchen trial is recorded. Current qualifying count: **{len(TESTED)} of {n}**.

Ingredient quantities, yields, preparation/cooking times, temperatures and culinary ratios remain estimates unless independently sourced or measured. A paper arithmetic check cannot establish a safe process.

## Calculation method and limitations

Input quantities are grouped by their declared units. **No conversion between ml, g, pieces, eggs, bunches or other units is assumed.** A yield percentage is shown only when every ingredient quantity and the stated output use the same declared unit. Even then, it is a paper comparison, not a measured yield. Mixed-unit recipes are marked "not comparable".

FDA Food Code references are US model-code references, not Egyptian law. Each establishment must follow applicable Egyptian requirements and its approved food-safety/HACCP plan. Temperature/time controls must be checked against the exact food category and process before use.

| Code | Recipe | Inputs grouped by declared unit | Stated yield | Yield comparison | Status | Follow-up |
|---|---|---|---|---|---|---|
'''
    for r in rows:
        review += f'| {r["code"]} | {r["en"]} | {input_summary(r)} | {r["yld"]:g} {r.get("unit","")} | {comparable_yield(r)} | listed for paper review; not kitchen-tested | {FIX.get(r["code"], "No recipe-specific correction recorded; trial and source verification still required.")} |\n'
    with open(os.path.join(root, 'recipe-review-2026-12.md'), 'w', encoding='utf-8') as f:
        f.write(review)

    ordered = sorted(rows, key=lambda r: (priority(r['code']), r['code']))
    needs = f'''# Recipes requiring a kitchen trial

All {n} listed recipes remain **not kitchen-tested** until a real trial is completed and approved. Priority is a scheduling aid, not a safety ranking.

For each trial, record the actual input and finished-product mass, the yield calculation, times, changes, observations and any process-specific measurements. Do not record a cooked weight or core temperature for a recipe that is served raw/cold and has no cooking step. For cold/ready-to-eat foods, record product temperature, preparation time, cold-holding conditions and any validated pH measurement where relevant. Sensory acidity is not a pH measurement.

| Priority | Code | Recipe | Trial measurements |
|---|---|---|---|
'''
    for r in ordered:
        code = r['code']
        prefix = code.split('-')[0]
        measure = MEASURE.get(prefix, 'Ingredient quantities by unit, finished mass or volume, times and process-specific observations.')
        if code in {'CUI-012','CUI-018','RPG-005'}:
            measure = 'Cold/raw preparation: ingredient mass by unit, finished mass, portion count, product temperature and cold-holding record; no cooked weight or cooking core temperature.'
        needs += f'| {priority(code)} | {code} | {r["en"]} | {measure} |\n'
    with open(os.path.join(root, 'recipes-needing-kitchen-test.md'), 'w', encoding='utf-8') as f:
        f.write(needs)

    columns = ['code','recipe','priority','status','core_temp_required','test_date','tester','raw_weight_g','finished_weight_g','measured_yield_pct','core_temp_C','times_min','changes_made','result_notes']
    with open(os.path.join(root, 'kitchen-test-log.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        for r in sorted(rows, key=lambda x: x['code']):
            writer.writerow([r['code'],r['en'],priority(r['code']),'not-tested',
                             'yes' if r['code'] in CORE_TEMP_REQUIRED else 'no'] + [''] * (len(columns)-5))
    print(f'{n} recipes; {sum(priority(r["code"]) == 1 for r in rows)} priority 1; {sum(priority(r["code"]) == 2 for r in rows)} priority 2; {len(TESTED)} kitchen-tested')

if __name__ == '__main__':
    main()
