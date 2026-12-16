"""One-time record: applies the P5 additions in content_fund_ext.ORIG to the 8 hand-written lessons
(EN + AR) of index.html. Objectives go after the 'Learning outcome' paragraph; the rest goes at the end
of each lesson. Refuses to run twice."""
import re, sys
sys.path.insert(0, 'tools')
import content_fund_ext as X

path = 'index.html'
src = open(path, encoding='utf-8').read()
assert 'Learning objectives' not in src and 'أهداف التعلم' not in src, 'already applied'
starts = [m.start() for m in re.finditer(r"\{n:'0\d',title:", src)]
assert len(starts) == 16, len(starts)
bounds = starts + [src.index('</script>', starts[-1])]
edits = []
for k in range(16):
    lang, num = (0 if k < 8 else 1), (k % 8) + 1
    s, e = bounds[k], bounds[k + 1]
    region = src[s:e]
    close = region.index('`}', region.index('body:`'))
    html = X.ORIG[num][lang]
    cut = html.index('</ul>') + len('</ul>')
    obj, rest = html[:cut], html[cut:]
    first_p = region.index('</p>', region.index('body:`')) + len('</p>')
    edits += [(s + close, rest), (s + first_p, obj)]
for pos, text in sorted(edits, reverse=True):
    src = src[:pos] + text + src[pos:]
open(path, 'w', encoding='utf-8').write(src)
print('applied', len(edits))
