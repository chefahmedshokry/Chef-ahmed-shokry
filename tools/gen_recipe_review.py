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

def load_existing_log(path, recipes):
    """Preserve existing trial evidence; generation must never reset the log."""
    existing = {}
    if os.path.exists(path):
        with open(path, newline='', encoding='utf-8-sig') as f:
            for row in csv.DictReader(f):
                code = (row.get('code') or '').strip()
                if not code or code in existing:
                    raise ValueError(f'Blank or duplicate recipe code in kitchen log: {code!r}')
                if 'temperature_required' not in row:
                    legacy_temperature = (row.get('core_temp_required') or '').strip().lower()
                    row['temperature_required'] = legacy_temperature if legacy_temperature in ('yes', 'no') else 'review-required'
                if 'temperature_C' not in row:
                    row['temperature_C'] = row.get('core_temp_C', '')
                # Drop legacy column names after migrating their values so the
                # current DictWriter schema remains deterministic.
                row.pop('core_temp_required', None)
                row.pop('core_temp_C', None)
                row.setdefault('temperature_method', '')
                row.setdefault('yield_basis', '')
                row.setdefault('input_mass_g', '')
                row.setdefault('input_volume_ml', '')
                existing[code] = row
    expected = {r['code'] for r in recipes}
    unknown = set(existing) - expected
    if unknown:
        raise ValueError('Unknown recipe codes in kitchen log: ' + ', '.join(sorted(unknown)))
    return existing

def validate_log_row(row):
    """Validate evidence according to its declared measurement basis."""
    if row.get('status') == 'not-tested':
        evidence_fields = (
            'test_date', 'tester', 'yield_basis', 'input_mass_g',
            'input_volume_ml', 'finished_weight_g', 'finished_volume_ml',
            'measured_yield_pct', 'temperature_C', 'temperature_method',
            'times_min', 'changes_made', 'result_notes', 'owner_approved',
            'owner_approval_date', 'owner_approval_by',
        )
        populated = [key for key in evidence_fields if (row.get(key) or '').strip()]
        if populated:
            raise ValueError(
                f"{row.get('code')}: not-tested row contains trial evidence: "
                + ', '.join(populated)
            )
        return
    if row.get('status') != 'kitchen-tested':
        raise ValueError(f"{row.get('code')}: invalid status {row.get('status')!r}")

    import math
    import re
    from datetime import date

    required = [
        'test_date', 'tester', 'yield_basis', 'measured_yield_pct',
        'times_min', 'changes_made', 'result_notes',
        'owner_approved', 'owner_approval_date', 'owner_approval_by',
    ]
    for key in required:
        if not (row.get(key) or '').strip():
            raise ValueError(f"{row.get('code')}: kitchen-tested row missing {key}")

    for key in ('test_date', 'owner_approval_date'):
        value = row[key].strip()
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
            raise ValueError(f"{row.get('code')}: {key} must be YYYY-MM-DD")
        try:
            date.fromisoformat(value)
        except ValueError:
            raise ValueError(f"{row.get('code')}: invalid {key}")
    if date.fromisoformat(row['owner_approval_date']) < date.fromisoformat(row['test_date']):
        raise ValueError(f"{row.get('code')}: owner approval date cannot precede the kitchen trial")

    if row.get('owner_approved', '').strip().lower() != 'yes':
        raise ValueError(f"{row.get('code')}: owner approval is required before kitchen-tested status")

    basis = row.get('yield_basis', '').strip().lower()
    yield_value = row.get('measured_yield_pct', '').strip().lower()

    def positive_number(key):
        try:
            value = float(row.get(key, ''))
        except (TypeError, ValueError):
            value = float('nan')
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{row.get('code')}: {key} must be a finite positive number")
        return value

    if basis == 'mass':
        if (row.get('input_volume_ml') or '').strip() or (row.get('finished_volume_ml') or '').strip():
            raise ValueError(f"{row.get('code')}: volume fields must be empty when yield_basis is mass")
        input_value = positive_number('input_mass_g')
        finished_value = positive_number('finished_weight_g')
        measured = positive_number('measured_yield_pct')
        expected = finished_value / input_value * 100
        if not math.isclose(measured, expected, rel_tol=0.001, abs_tol=0.15):
            raise ValueError(f"{row.get('code')}: measured mass yield does not match recorded input and finished weights")
    elif basis == 'volume':
        if (row.get('input_mass_g') or '').strip() or (row.get('finished_weight_g') or '').strip():
            raise ValueError(f"{row.get('code')}: mass fields must be empty when yield_basis is volume")
        input_value = positive_number('input_volume_ml')
        finished_value = positive_number('finished_volume_ml')
        measured = positive_number('measured_yield_pct')
        expected = finished_value / input_value * 100
        if not math.isclose(measured, expected, rel_tol=0.001, abs_tol=0.15):
            raise ValueError(f"{row.get('code')}: measured volume yield does not match recorded input and finished volumes")
    elif basis == 'not-comparable':
        if any((row.get(key) or '').strip() for key in (
            'input_mass_g', 'input_volume_ml',
            'finished_weight_g', 'finished_volume_ml',
        )):
            raise ValueError(f"{row.get('code')}: input and finished measurement fields must be empty when yield is not-comparable")
        if yield_value != 'not-comparable':
            raise ValueError(f"{row.get('code')}: not-comparable yield basis requires not-comparable result")
    else:
        raise ValueError(f"{row.get('code')}: yield_basis must be mass, volume or not-comparable")

    temperature_required = (row.get('temperature_required') or '').strip().lower()
    if temperature_required == 'review-required':
        raise ValueError(f"{row.get('code')}: resolve the recipe-specific temperature decision before kitchen-tested status")
    if temperature_required not in ('yes', 'no'):
        raise ValueError(f"{row.get('code')}: temperature_required must be explicitly yes or no before kitchen-tested status")
    try:
        times = float(row.get('times_min', ''))
        if not math.isfinite(times) or times <= 0:
            raise ValueError()
    except (TypeError, ValueError):
        raise ValueError(f"{row.get('code')}: times_min must be a finite positive number")

    if temperature_required == 'yes':
        try:
            temperature = float(row.get('temperature_C', ''))
            if not math.isfinite(temperature) or temperature < -273.15:
                raise ValueError()
        except (TypeError, ValueError):
            raise ValueError(f"{row.get('code')}: temperature_C must be a valid numeric reading")
        if not (row.get('temperature_method') or '').strip():
            raise ValueError(f"{row.get('code')}: temperature_method is required with temperature_C")
    elif temperature_required == 'no':
        if (row.get('temperature_C') or '').strip() or (row.get('temperature_method') or '').strip():
            raise ValueError(f"{row.get('code')}: temperature data supplied although temperature_required is no")

def main():
    rows = load()
    codes = [r['code'] for r in rows]
    if len(codes) != len(set(codes)):
        raise ValueError('Duplicate recipe codes found')
    n = len(rows)
    root = os.path.join(os.path.dirname(__file__), '..', 'docs')
    os.makedirs(root, exist_ok=True)
    log_path = os.path.join(root, 'kitchen-test-log.csv')
    existing = load_existing_log(log_path, rows)
    columns = ['code','recipe','priority','status','temperature_required','test_date','tester',
               'yield_basis','input_mass_g','input_volume_ml','finished_weight_g','finished_volume_ml',
               'measured_yield_pct','temperature_C','temperature_method','times_min',
               'changes_made','result_notes','owner_approved','owner_approval_date','owner_approval_by',
               'estimated_yield','previous_estimates']
    log_rows = {}
    for r in rows:
        code = r['code']
        row = existing.get(code, {})
        row.update({'code':code, 'recipe':r['en'], 'priority':str(priority(code))})
        row.setdefault('status', 'not-tested')
        row.setdefault('temperature_required', 'review-required')
        for key in columns:
            row.setdefault(key, '')
        # Record the current paper estimate once, so a later recipe update (separate PR)
        # can move the old figure to previous_estimates instead of losing it. Never overwritten.
        if not row['estimated_yield'].strip():
            row['estimated_yield'] = f"{float(r['yld']):g} {str(r.get('unit') or '').strip()}".strip()
        if row['status'] not in ('not-tested','kitchen-tested'):
            raise ValueError(f'{code}: invalid status {row["status"]!r}')
        if row['temperature_required'] not in ('yes','no','review-required'):
            raise ValueError(f'{code}: temperature_required must be yes/no/review-required')
        validate_log_row(row)
        log_rows[code] = row
    tested_count = sum(row['status'] == 'kitchen-tested' for row in log_rows.values())

    review = f'''# Recipe review register — December 2026 (P13a)

Scope: {n} structured recipes loaded from `tools/content_*.py`. This register records a limited paper review and follow-up needs; it is not a certification, a complete hazard analysis, a legal-compliance assessment, or a kitchen test.

## Status definitions

- **Listed for paper review:** recipe was included in the register. This label alone does not claim that every technical detail was independently verified.
- **Kitchen-tested:** a real trial was performed, all required measurements were recorded in `docs/kitchen-test-log.csv`, and the owner approved the status change.
- **Not tested:** no qualifying trial is recorded. Current qualifying count: **{tested_count} of {n}**.

Ingredient quantities, yields, preparation/cooking times, temperatures and culinary ratios remain estimates unless independently sourced or measured. A paper arithmetic check cannot establish a safe process. Paper review, inclusion in this register and an estimated yield do not establish a successful kitchen trial, microbiological safety, regulatory compliance or a validated shelf life.

**Correction history:** earlier versions of this report added ml and g as though they were interchangeable and described the result as an input weight. That arithmetic was invalid.

## Calculation method and limitations

Input quantities are grouped by their declared units. No conversion between ml, g, pieces, eggs, bunches or other units is assumed. A yield percentage is shown only when every ingredient quantity and the stated output use the same declared unit. Even then, it is a paper comparison, not a measured yield. Mixed-unit recipes are marked "not comparable".

FDA Food Code references are US model-code references, not Egyptian law. Each establishment must follow applicable Egyptian requirements and its approved food-safety/HACCP plan. Temperature/time controls must be checked against the exact food category and process before use.

| Code | Recipe | Inputs grouped by declared unit | Stated yield | Yield comparison | Status | Follow-up |
|---|---|---|---|---|---|---|
'''
    for r in rows:
        status = log_rows[r['code']]['status']
        review += f'| {r["code"]} | {r["en"]} | {input_summary(r)} | {r["yld"]:g} {r.get("unit","")} | {comparable_yield(r)} | {status} | {FIX.get(r["code"], "No recipe-specific correction recorded; trial and source verification still required.")} |\n'
    with open(os.path.join(root, 'recipe-review-2026-12.md'), 'w', encoding='utf-8') as f:
        f.write(review)

    ordered = sorted(rows, key=lambda r: (priority(r['code']), r['code']))
    needs = f'''# Recipes requiring a kitchen trial

All {n - tested_count} recipes remain **not kitchen-tested**. Priority is a scheduling aid, not a safety ranking.

Record ingredient mass and volume separately, finished-product mass, yield basis and exclusions, times, changes, observations and process-specific measurements. Do not add ml, g and piece counts into one total. A measured yield percentage is allowed only when numerator and denominator are compatible; otherwise enter `not-comparable`. Cold/raw foods must not be assigned cooked weights or cooking core temperatures when no cooking step exists. Sensory acidity is not a pH measurement.

| Priority | Code | Recipe | Trial measurements |
|---|---|---|---|
'''
    for r in ordered:
        prefix = r['code'].split('-')[0]
        measure = MEASURE.get(prefix, 'Ingredient quantities by unit, finished mass or volume, times and process-specific observations.')
        if r['code'] in {'CUI-012','CUI-018','RPG-005'}:
            measure = 'Cold/raw preparation: ingredient mass and volume separately, finished mass, portion count, product temperature and cold-holding record; no cooked weight or cooking core temperature.'
        needs += f'| {priority(r["code"])} | {r["code"]} | {r["en"]} | {measure} |\n'
    with open(os.path.join(root, 'recipes-needing-kitchen-test.md'), 'w', encoding='utf-8') as f:
        f.write(needs)

    with open(log_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction='ignore', lineterminator='\n')
        writer.writeheader()
        for code in sorted(log_rows):
            writer.writerow(log_rows[code])
    print(f'{n} recipes; {sum(priority(r["code"]) == 1 for r in rows)} priority 1; {sum(priority(r["code"]) == 2 for r in rows)} priority 2; {tested_count} kitchen-tested')

if __name__ == '__main__':
    main()
