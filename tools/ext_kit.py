"""Small helper for extension modules: add(OBJ, EXT, slug, objectives, body, mistakes, recommendation)."""
from content_safety_ext import objectives, mistakes, advice

def add(OBJ, EXT, slug, objs, body='', miss=(), rec=None):
    OBJ[slug] = objectives(*objs)
    EXT[slug] = body + (mistakes(*miss) if miss else '') + (advice(*rec) if rec else '')

def build_quiz(old, distractors, extra):
    base = []
    for (q, opts, ans, why), d in zip(old, distractors):
        base.append((q, opts[ans], [o for i, o in enumerate(opts) if i != ans] + [d], why))
    assert len(old) == len(distractors)
    base += list(extra)
    out = []
    for n, (q, correct, others, why) in enumerate(base):
        pos = (n * 3 + 1) % 4
        out.append((q, others[:pos] + [correct] + others[pos:], pos, why))
    assert all(len({x[0] for x in o}) == 4 for _, o, _, _ in out), 'duplicate quiz options'
    return out
