"""Small helpers: every piece of text is an (English, Arabic) pair, so both languages stay equivalent."""
import html

def t(en, ar=None):
    if ar is None:                      # language-neutral (numbers, codes)
        return html.escape(str(en), quote=False)
    return f'<span lang="en" dir="ltr">{en}</span><span lang="ar" dir="rtl">{ar}</span>'

def cell(c):
    return t(*c) if isinstance(c, tuple) else t(c)

def P(en, ar): return f'<p>{t(en, ar)}</p>'
def H(en, ar): return f'<h3>{t(en, ar)}</h3>'
def UL(*items): return '<ul>' + ''.join(f'<li>{t(*i)}</li>' for i in items) + '</ul>'
def OL(*items): return '<ol>' + ''.join(f'<li>{t(*i)}</li>' for i in items) + '</ol>'
def NOTE(en, ar): return f'<div class="callout">{t(en, ar)}</div>'
def TABLE(head, rows):
    h = ''.join(f'<th scope="col">{cell(c)}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{cell(c)}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="scroll"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def page(filename, title_en, title_ar, desc, body, crumbs=(), extra_js=()):
    nav = [('index.html', 'Home', 'الرئيسية'), ('library.html', 'Library Index', 'فهرس الموسوعة'),
           ('sauces-emulsions.html', 'Sauces', 'الصلصات'), ('stocks-broths-consommes.html', 'Stocks', 'المرق'),
           ('food-safety-haccp.html', 'Safety', 'السلامة'), ('menu-engineering-costing.html', 'Costing', 'التكلفة'), ('tools.html', 'Calculators', 'الحاسبات'), ('search.html', 'Search', 'البحث')]
    links = ''.join(f'<a href="{u}"{" aria-current=\"page\"" if u == filename else ""}>{t(e, a)}</a>' for u, e, a in nav)
    bc = ''
    if crumbs:
        bc = '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(
            f'<a href="{u}">{t(e, a)}</a>' if u else f'<span aria-current="page">{t(e, a)}</span>' for u, e, a in crumbs) + '</nav>'
    scripts = ''.join(f'<script src="assets/js/{s}"></script>' for s in ('library.js',) + tuple(extra_js))
    return f'''<!doctype html>
<html lang="en" dir="ltr" data-lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} | Chef Ahmed Shokry</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{title_en} | Chef Ahmed Shokry"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website">
<link rel="canonical" href="https://chef-ahmed-shokry.vercel.app/{filename}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/library.css">
</head>
<body data-title-en="{title_en} | Chef Ahmed Shokry" data-title-ar="{title_ar} | الشيف أحمد شكري">
<a class="skip" href="#main">{t("Skip to content", "انتقل إلى المحتوى")}</a>
<header class="site"><div class="wrap bar"><a class="brand" href="index.html">CHEF AHMED SHOKRY<small>{t("THE INTERNATIONAL CULINARY KNOWLEDGE LIBRARY", "موسوعة المعرفة الدولية في فنون الطهي")}</small></a>
<nav class="navlinks" aria-label="Main">{links}<button type="button" id="langBtn">العربية</button></nav></div></header>
<main id="main" class="wrap">{bc}
{body}
</main>
<footer class="site-foot"><div class="wrap"><strong>CHEF AHMED SHOKRY</strong><p>{t("KNOWLEDGE. CRAFT. INNOVATION.", "المعرفة. الحرفة. الابتكار.")}</p>
<p>{t("Educational reference. Not an accreditation or a legal code; follow local law and your approved HACCP plan.", "مرجع تعليمي. ليس اعتمادًا رسميًا ولا تشريعًا؛ اتبع القانون المحلي وخطة الهاسب المعتمدة.")}</p></div></footer>
<a href="#main" class="totop" aria-label="Back to top">↑</a>
{scripts}
</body></html>
'''
