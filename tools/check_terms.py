"""Terminology governance (P11): find English terms rendered with more than one Arabic wording across the generated
content modules. Looks at ('English','Arabic') pairs with a short English side. Differences that are only the Arabic
definite article, tanwin/diacritics, or one form containing the other (plural/singular, 'x' vs 'x y') are accepted.
Genuine alternatives that are deliberate are listed in ALLOW with a reason. Exit code 1 when a new conflict appears."""
import re, glob, sys, collections
PAIR = re.compile(r"\(\s*'([A-Za-z][A-Za-z \-’'/&]{1,40}?)'\s*,\s*'([؀-ۿ][؀-ۿ \-()/،]{1,50}?)'\s*[,)]")

def norm(a):
    a = re.sub(r'[ً-ْ]', '', a)
    a = re.sub(r'\(.*?\)', '', a).strip()
    a = re.sub(r'(^| )ال', r'\1', a)
    a = re.sub(r'^[بلو](?=\S{3,})', '', a) if a.startswith('بال') else a
    a = a.replace('ً', '')
    a = re.sub(r'[اةهيى]$', '', a)
    return a

def close(x, y):
    return x == y or x in y or y in x

# Deliberate alternatives: english term -> reason
ALLOW = {
 'item': 'goods item (الصنف) vs checklist item (البند/العنصر): different meanings',
 'time': 'column heading: الوقت (clock time) vs الزمن (duration) in the glossary',
 'control': 'الضابط (control measure) vs الضبط (control as an activity)',
 'mise en place': 'transliteration in the glossary, translation elsewhere',
 'botulism': 'transliteration plus the common Arabic name',
 'by eye': 'both fine',
 'overcooked': 'descriptive, per context',
 'dry': 'gender agreement',
 'cream': 'cream (noun) vs creamy (adjective)',
 'frozen': 'verb vs adjective forms in quiz options',
 'boil': 'verb/noun forms',
 'steam': 'noun/verb forms',
 'no limit': 'quiz wording',
 'chef de partie': 'with/without article',
 'milk': 'with/without prefix',
 'too salty': 'adjective forms', 'too sweet': 'adjective forms', 'too sharp': 'adjective forms',
 'reheating for hot holding': 'short heading vs full heading',
 'preparation': 'noun with/without article',
}

def scan():
    d = collections.defaultdict(lambda: collections.defaultdict(set))
    for f in sorted(glob.glob('tools/content_*.py')):
        s = open(f, encoding='utf-8').read()
        for m in PAIR.finditer(s):
            en = m.group(1).strip().lower(); ar = m.group(2).strip()
            d[en][ar].add(f.split('content_')[1][:-3])
    bad = []
    for en, v in d.items():
        forms = list(v)
        groups = []
        for a in forms:
            n = norm(a)
            for g in groups:
                if any(close(n, norm(b)) for b in g):
                    g.append(a); break
            else:
                groups.append([a])
        if len(groups) > 1 and en not in ALLOW:
            bad.append((en, {a: sorted(v[a]) for a in forms}))
    return bad

if __name__ == '__main__':
    bad = scan()
    for en, v in sorted(bad):
        print('CONFLICT', en, '=>', v)
    print('terminology conflicts:', len(bad))
    sys.exit(1 if bad else 0)
