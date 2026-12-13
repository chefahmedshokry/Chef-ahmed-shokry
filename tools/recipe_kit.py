"""Compact helpers for standardized recipes."""
def I(en, ar, qty, unit='g', pen='', par=''):
    return dict(en=en, ar=ar, qty=qty, unit=unit, pen=pen, par=par)

def R(code, en, ar, cat, yld, portion, prep, cook, ing, method, temp, tex, app, flav, allergens, mistakes, notes, plate, unit='ml', store=None, ccp=None):
    r = dict(code=code, en=en, ar=ar, cat=cat, yld=yld, portion=portion, prep=prep, cook=cook, ing=ing, method=method,
             temp=temp, tex=tex, app=app, flav=flav, allergens=allergens, mistakes=mistakes, notes=notes, plate=plate, unit=unit)
    if store: r['store'] = store
    if ccp: r['ccp'] = ccp
    return r
