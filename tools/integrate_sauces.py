"""One-time record: applies the P4 additions in content_sauces_ext.ORIG to the hand-written
sauces-emulsions.html (12 chapters x EN/AR). Learning objectives go after the 'Learning outcome'
paragraph; the rest goes at the end of each chapter. Refuses to run twice."""
import re, sys
sys.path.insert(0, 'tools')
import content_sauces_ext as X

path = 'sauces-emulsions.html'
src = open(path, encoding='utf-8').read()
assert 'Learning objectives' not in src and 'أهداف التعلم' not in src, 'already applied'
starts = [m.start() for m in re.finditer(r'\{t:"\d\d · ', src)]
assert len(starts) == 24
# English chapters are starts[0:12], Arabic starts[12:24]; the end of the Arabic block is the end of the array.
bounds = starts + [src.index('</script>', starts[-1])]
edits = []
for k in range(24):
    lang = 0 if k < 12 else 1
    num = (k % 12) + 1
    s, e = bounds[k], bounds[k + 1]
    region = src[s:e]
    close = region.rindex('`}')
    html = X.ORIG[num][lang]
    cut = html.index('</ul>') + len('</ul>')
    obj, rest = html[:cut], html[cut:]
    first_p = region.index('</p>', region.index('b:`')) + len('</p>')
    edits.append((s + close, rest))
    edits.append((s + first_p, obj))
for pos, text in sorted(edits, reverse=True):
    src = src[:pos] + text + src[pos:]
open(path, 'w', encoding='utf-8').write(src)
print('applied', len(edits), 'insertions')
