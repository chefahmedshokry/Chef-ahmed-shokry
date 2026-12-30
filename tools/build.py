#!/usr/bin/env python3
"""Regenerates the library pages and the search index.  Usage:  python3 tools/build.py  (needs Python 3 and Node)."""
import html, json, re, subprocess, pathlib
from lib import t, page
import content_stocks as S
import content_safety as F
import content_costing as C
import content_soups as SO
import content_meat as ME
import content_fish as FI
import content_vegetables as VG
import content_grains as GR
import content_garde as GD
import content_bakery as BK
import content_pastry as PA
import content_modernist as MO
import content_cuisines as CU
import content_management as MG
import content_production as PR
import content_fundamentals as FN
import content_sauces as SA
import content_glossary as GL

ROOT = pathlib.Path(__file__).resolve().parent.parent
def write(name, text): (ROOT / name).write_text(text, encoding='utf-8')

# Defaults for recipes outside the stock section.
EQ_GENERAL = ('Scale, measuring jug, probe thermometer, knives and boards, pans or trays suited to the method','ميزان ومكيال وميزان حرارة بمجس وسكاكين وألواح وأواني مناسبة لطريقة الطهي')
MISE_GENERAL = ('Read the recipe, weigh every ingredient, prepare and label components, and set up the equipment before cooking.','اقرأ الوصفة، وزن كل المكونات، وجهّز العناصر وعنونها، ورتب المعدات قبل الطهي.')

# ---------- Section 03 ----------
def _noccp(c):
    return tuple(x.removeprefix('CCP: ').removeprefix('نقطة حرجة: ') for x in c)

def recipe_html(r):
    u = r.get('unit', 'ml'); ul = ('g','جم') if u == 'g' else ('ml','مل')
    store = r.get('store', S.STORE); plate = r.get('plate', S.PLATE)
    hm = lambda m: (f'{m//60} h {m%60:02d} min', f'{m//60} س {m%60:02d} د') if m >= 60 else (f'{m} min', f'{m} دقيقة')
    portions = r['yld'] // r['portion']
    facts = [(('Recipe code','كود الوصفة'), t(r['code'])), (('Category','التصنيف'), t(*r['cat'])),
             (('Portions','عدد الحصص'), t(f'{portions}')), (('Portion size','حجم الحصة'), t(f"{r['portion']} {ul[0]}", f"{r['portion']} {ul[1]}")),
             (('Preparation','التحضير'), t(*hm(r['prep']))), (('Cooking','الطهي'), t(*hm(r['cook']))), (('Total, excluding cooling','الإجمالي دون التبريد'), t(*hm(r['prep']+r['cook'])))]
    facts = ''.join(f'<div><b>{t(*k)}</b>{v}</div>' for k, v in facts)
    rows = ''.join(
        f'<tr data-qty="{i["qty"]}"><td>{t(i["en"], i["ar"])}</td><td><span class="qty">{i["qty"]}</span> {t(i["unit"], {"g":"جم","ml":"مل"}[i["unit"]])}</td>'
        f'<td>{t(i["pen"], i["par"]) if i["pen"] else "—"}</td>'
        f'<td><input class="price" type="text" inputmode="decimal" data-num autocomplete="off" aria-label="Price per kg or L: {html.escape(i["en"])}"></td><td class="line">—</td></tr>' for i in r['ing'])
    def row(k_en, k_ar, v): return f'<tr><th scope="row">{t(k_en, k_ar)}</th><td>{t(*v)}</td></tr>'
    head = ''.join(f'<th scope="col">{t(a, b)}</th>' for a, b in [('Ingredient','المكوّن'),('Quantity','الكمية'),('Preparation','التجهيز'),('Price per kg or L','سعر الكجم أو اللتر'),('Cost','التكلفة')])
    steps = ''.join(f'<li>{t(*s)}</li>' for s in r['method'])
    stock = r['code'].startswith('STK')
    equip = r.get('equip', S.EQ_STOCK if stock else EQ_GENERAL); mise = S.MISE if stock else MISE_GENERAL
    spec = (row('Equipment','المعدات', equip) + row('Mise en place','التحضير المسبق', mise) + row('Temperatures','درجات الحرارة', r['temp'])
            + row('Critical control points','نقاط التحكم الحرجة', _noccp(r.get('ccp', S.CCP))) + row('Texture','القوام', r['tex']) + row('Appearance','المظهر', r['app'])
            + row('Flavour profile','النكهة', r['flav']) + row('Plating','التقديم', plate) + row('Storage','التخزين', store)
            + row('Allergens','مسببات الحساسية', r['allergens']) + row('Common mistakes','الأخطاء الشائعة', r['mistakes']) + row("Chef's notes",'ملاحظات الشيف', r['notes']))
    return f'''<article class="recipe" id="{r['code'].lower()}" data-yield="{r['yld']}">
<span class="tag">{r['code']}</span><h2>{t(r['en'], r['ar'])}</h2><div class="callout recipe-status"><b>{t('Recipe status','حالة الوصفة')}</b><ul><li>{t('Review: paper review only (December 2026): arithmetic, method order and food-safety limits checked against the FDA Food Code 2026.','المراجعة: مراجعة ورقية فقط (ديسمبر 2026): الحساب وترتيب الطريقة وحدود سلامة الغذاء قورنت بقانون FDA 2026.')}</li><li>{t('Kitchen test: none recorded. This recipe has not been cooked and weighed.','الاختبار المطبخي: لا يوجد اختبار مسجل. لم تُطهَ هذه الوصفة وتُوزن فعليًا.')}</li><li>{t('Quantities, times and temperatures: estimates from standard practice, not tested and not source-verified. Trial a small batch, record the real yield and adjust before menu use.','الكميات والأوقات والحرارات: تقديرات من الممارسة المعتادة، غير مختبرة وغير موثقة بمصدر. جرّب دفعة صغيرة وسجّل العائد الفعلي وعدّل قبل إدراجها في القائمة.')}</li></ul></div><div class="facts">{facts}</div>
<p><b>{t('Expected yield (estimate, not weighed)','العائد المتوقع (تقدير، لم يُوزن)')}:</b> <span class="yield">{r['yld']}</span> {t(*ul)}</p>
<label class="noprint">{t('Scale factor','معامل التوسيع')} <input class="scale" type="text" inputmode="decimal" data-num autocomplete="off" value="1"></label> <span class="scalewarn" role="alert"></span>
<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>
<p>{t('Ingredients priced','مكونات مسعّرة')}: <span class="priced"></span> · {t('Total cost','إجمالي التكلفة')}: <b class="total">—</b> · {t('Cost per kg','تكلفة الكيلو') if u == 'g' else t('Cost per litre','تكلفة اللتر')}: <b class="perlitre">—</b></p>
<h3 class="sub">{t('Method','طريقة العمل')}</h3><ol>{steps}</ol>
<div class="scroll"><table><tbody>{spec}</tbody></table></div>
<button type="button" class="print-recipe">{t('Print this recipe','اطبع هذه الوصفة')}</button></article>'''

def section(file, num, title, intro, M, crumb, desc, extra=(), extra_js=(), after_lead=''):
    """Shared layout: contents list, chapters, extra blocks (recipes, tools, forms), assessment and references."""
    toc = [(s, en, ar) for s, en, ar, _ in M.CHAPTERS] + [(x[0], x[1], x[2]) for x in extra] + [('assessment','Knowledge assessment','تقييم المعرفة'), ('references','References','المراجع')]
    toc_html = '<ul class="toc">' + ''.join(f'<li><a href="#{s}">{n:02d} · {t(en, ar)}</a></li>' for n, (s, en, ar) in enumerate(toc, 1)) + '</ul>'
    body = f'<div class="tag">{t("SECTION "+num,"القسم "+num)}</div><h1>{t(*title)}</h1><p class="lead">{t(*intro)}</p>{after_lead}{toc_html}'
    for n, (s, en, ar, blocks) in enumerate(M.CHAPTERS, 1):
        body += f'<section class="chapter" id="{s}"><h2>{n:02d} · {t(en, ar)}</h2>{blocks}</section>'
    body += ''.join(x[3] for x in extra)
    qs = ''
    for n, (q, opts, ans, why) in enumerate(M.QUIZ, 1):
        o = ''.join(f'<label><input type="radio" name="q{n}" value="{i}"> {t(*x)}</label>' for i, x in enumerate(opts))
        qs += f'<fieldset data-answer="{ans}"><legend>{n}. {t(*q)} <b class="mark"></b></legend>{o}<p class="why" hidden>{t("Answer","الإجابة")}: {t(*opts[ans])}. {t(*why)}</p></fieldset>'
    checks = ''.join(f'<label><input type="checkbox"> {t(*c)}</label>' for c in M.CHECKLIST)
    body += f'''<section class="chapter" id="assessment"><h2>{t("Knowledge assessment","تقييم المعرفة")}</h2><form id="quiz">{qs}<button type="submit">{t("Check answers","تحقق من الإجابات")}</button> <button type="reset">{t("Reset","إعادة")}</button> <b id="score" aria-live="polite"></b></form>
<h3>{t("Practical assessment checklist","قائمة التقييم العملي")}</h3>{checks}<p>{t("Candidate: ____________   Assessor: ____________   Date: ________", "المتدرب: ____________   المقيّم: ____________   التاريخ: ________")}</p></section>'''
    refs = ''.join('<li dir="ltr">' + txt + (f' <a href="{u}" rel="noopener">{u}</a>' if u else '') + '</li>' for txt, u in M.REFS)
    body += f'<section class="chapter" id="references"><h2>{t("References","المراجع")}</h2><ul style="overflow-wrap:anywhere">{refs}</ul><p>{t("Books without a link are cited by title and publisher. Practice guidance should be validated in your kitchen. Online references accessed December 2026.", "الكتب دون رابط مذكورة بالعنوان والناشر. يجب التحقق من الإرشادات العملية في مطبخك. تاريخ الاطلاع على المراجع الإلكترونية ديسمبر 2026.")}</p></section>'
    write(file, page(file, title[0], title[1], desc, body, crumbs=[('index.html','Home','الرئيسية'), ('library.html','Library Index','فهرس الموسوعة'), (None, *crumb)], extra_js=extra_js))

def sheet_buttons():
    return f'<p class="noprint"><button type="button" class="add">{t("Add row","أضف سطرًا")}</button> <button type="button" class="print-sheet">{t("Print","طباعة")}</button> <button type="button" class="csv">{t("Download CSV","تنزيل CSV")}</button></p>'
def field(label): return f'<td><input type="text" dir="auto" aria-label="{label}"></td>'
def forms_html(forms):
    out = ''
    for fid, en, ar, cols in forms:
        head = ''.join(f'<th scope="col">{t(*c)}</th>' for c in cols)
        row = '<tr>' + ''.join(field(c[0]) for c in cols) + '</tr>'
        out += f'<div class="chapter sheet" id="{fid}" data-sheet="form"><h3>{t(en, ar)}</h3><div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{row*5}</tbody></table></div>{sheet_buttons()}</div>'
    return f'<section id="forms" class="forms"><h2>{t("Editable forms","نماذج قابلة للتعديل")}</h2><p class="lead">{t("Entries stay in this browser tab only and are not saved. Print or download before leaving.", "تبقى البيانات في هذه الصفحة فقط ولا تُحفظ. اطبع أو نزّل قبل المغادرة.")}</p>{out}</section>'

def glossary():
    section('glossary-documentation-assessment.html', '18', ('Glossary, Documentation & Assessment','المعجم والنماذج والتقييم'),
        ('Bilingual dictionary, printable working forms and written, practical and competency assessments.','معجم ثنائي اللغة ونماذج عمل قابلة للطباعة وتقييمات تحريرية وعملية وكفاءة.'), GL, ('Glossary','المعجم'),
        'Arabic-English culinary glossary, printable kitchen forms and chef assessments.',
        extra=[('forms','Editable forms','نماذج قابلة للتعديل', forms_html(GL.FORMS))], extra_js=['sheets.js'])

def cost_tools():
    def num(label, v=''): return f'<td><input type="text" inputmode="decimal" data-num autocomplete="off" value="{v}" aria-label="{label}"></td>'
    def txt(label, v=''): return f'<td><input type="text" dir="auto" value="{v}" aria-label="{label}"></td>'
    head = lambda cols: ''.join(f'<th scope="col">{t(*c)}</th>' for c in cols)
    rows = ''.join('<tr>' + txt('Ingredient', n) + num('Quantity g or ml', q) + num('Price per kg or L', p) + num('Yield %', y) + '<td class="calc">—</td></tr>'
                   for n, q, p, y in [('Onion','500','30','90'), ('Chicken','1000','150','65'), ('','','','')])
    costing = f'''<div class="chapter sheet" id="recipe-costing" data-sheet="costing"><h3>{t("Recipe costing sheet","ورقة تكلفة الوصفة")}</h3>
<label>{t("Number of portions","عدد الحصص")} <input class="portions" type="text" inputmode="decimal" data-num autocomplete="off" value="10"></label>
<div class="scroll"><table><thead><tr>{head([('Ingredient','المكوّن'),('Quantity (g or ml)','الكمية (جم أو مل)'),('Price per kg or L','سعر الكجم أو اللتر'),('Yield %','العائد %'),('Line cost','تكلفة البند')])}</tr></thead><tbody>{rows}</tbody></table></div>
<p>{t("Total","الإجمالي")}: <b class="total"></b> · {t("Per portion","للحصة")}: <b class="per"></b></p>{sheet_buttons()}</div>'''
    items = ''.join('<tr>' + txt('Item', n) + num('Price', p) + num('Cost', c) + num('Units sold', q) + '<td class="cm"></td><td class="mix"></td><td class="class"></td></tr>'
                    for n, p, c, q in [('A',480,150,120), ('B',320,80,260), ('C',520,210,60), ('D',260,100,60)])
    menu = f'''<div class="chapter sheet" id="menu-analysis"><h3>{t("Menu engineering analyser","محلل هندسة القوائم")}</h3><p>{t("Analyse one category at a time. The example values can be replaced.","حلل فئة واحدة في كل مرة. يمكنك استبدال القيم التوضيحية.")}</p>
<div class="scroll"><table><thead><tr>{head([('Item','الصنف'),('Price','السعر'),('Food cost','التكلفة'),('Units sold','المباع'),('CM','الهامش'),('Mix','المزيج'),('Class','التصنيف')])}</tr></thead><tbody>{items}</tbody></table></div>
<button type="button" class="add">{t("Add item","أضف صنفًا")}</button><output aria-live="polite"></output></div>'''
    return f'<section id="templates" class="forms"><h2>{t("Calculation templates","قوالب الحساب")}</h2>{costing}{menu}</section>'

def stocks():
    recipes = f'<section id="recipes"><h2>{t("Standardized recipes","الوصفات القياسية")}</h2><p class="lead">{t("Quantities are net of trimming. Yields are estimates until you test them on your own equipment. Price fields are not saved.", "الكميات صافية بعد التشذيب. العائد تقديري حتى تختبره على معداتك. خانات الأسعار لا تُحفظ.")}</p>' + ''.join(recipe_html(r) for r in S.RECIPES) + '</section>'
    section('stocks-broths-consommes.html', '03', ('Stocks, Broths & Consommés','المرق والمرقات والكونسوميه'),
        ('The liquid foundations of the professional kitchen: what to do, why it works, how to judge it and how to correct it.','الأسس السائلة للمطبخ الاحترافي: ماذا تفعل، ولماذا ينجح، وكيف تقيّمه وتصححه.'), S, ('Stocks','المرق'),
        'Professional bilingual guide to stocks, broths, fumet and consommé: science, safety, yield, costing and standardized recipes.',
        extra=[('recipes','Standardized recipes','الوصفات القياسية', recipes)])

def recipe_block(M):
    return ('recipes','Standardized recipes','الوصفات القياسية', f'<section id="recipes"><h2>{t("Standardized recipes","الوصفات القياسية")}</h2><p class="lead">{t("Yields and times are estimates until tested in your kitchen. Price fields are not saved.", "العائد والمدد تقديرية حتى تختبرها في مطبخك. خانات الأسعار لا تُحفظ.")}</p>' + ''.join(recipe_html(r) for r in M.RECIPES) + '</section>')

COOKING = [
 (FN, 'cooking-fundamentals-advanced.html', '01', ('Cooking Fundamentals: Professional Extension','أساسيات الطهي: التوسعة المهنية'), ('Fundamentals extension','توسعة الأساسيات'),
  ('Organization, mise en place, cuts, methods, temperature, flavour and recipe standardization.','التنظيم والتحضير المسبق والتقطيع وطرق الطهي والحرارة والنكهة وتوحيد الوصفات.')),
 (SA, 'sauces-advanced.html', '02', ('Sauces & Emulsions: Professional Extension','الصلصات والمستحلبات: التوسعة المهنية'), ('Sauces extension','توسعة الصلصات'),
  ('Derivative tables, thickener doses and standardized sauce recipes to use with the twelve chapters.','جداول المشتقات وجرعات المكثفات ووصفات قياسية للصلصات تستخدم مع الفصول الاثني عشر.')),
 (SO, 'soups-veloutes.html', '04', ('Soups, Veloutés & Soup Design','الشوربات والفيلوتيه وتصميمها'), ('Soups','الشوربات'),
  ('Classification, method, texture, balance and production of professional soups.','تصنيف الشوربات وطريقتها وقوامها وتوازنها وإنتاجها.')),
 (ME, 'meat-poultry-game.html', '05', ('Meat, Poultry & Game','اللحوم والدواجن والطرائد'), ('Meat','اللحوم'),
  ('From anatomy and butchery to doneness, safety and yield.','من التشريح والجزارة إلى درجات النضج والسلامة والعائد.')),
 (FI, 'fish-seafood.html', '06', ('Fish & Seafood','الأسماك والمأكولات البحرية'), ('Fish','الأسماك'),
  ('Selection, fabrication, cooking and seafood safety.','الاختيار والتجهيز والطهي وسلامة المأكولات البحرية.')),
 (VG, 'vegetables-plant-based.html', '07', ('Vegetables & Plant-Based Cuisine','الخضراوات والمطبخ النباتي'), ('Vegetables','الخضراوات'),
  ('Structure, handling, cooking, colour and plant-based menus.','التركيب والتداول والطهي واللون والقوائم النباتية.')),
 (GR, 'rice-pasta-grains.html', '08', ('Rice, Pasta & Grains','الأرز والمكرونة والحبوب'), ('Grains','الحبوب'),
  ('Starch science, rice and pasta methods, grains and safe holding.','علم النشا وطرق الأرز والمكرونة والحبوب والحفظ الآمن.')),
 (GD, 'garde-manger-cold-kitchen.html', '09', ('Garde Manger & Cold Kitchen','المطبخ البارد'), ('Cold Kitchen','المطبخ البارد'),
  ('Salads, emulsions, canapés, terrines, preservation and buffets.','السلطات والمستحلبات والكانابيه والتيرين والحفظ والبوفيه.')),
 (BK, 'bakery-bread-science.html', '10', ('Bakery & Bread Science','المخبوزات وعلم الخبز'), ('Bakery','المخبوزات'),
  ('Flour, gluten, fermentation, baking and troubleshooting.','الدقيق والجلوتين والتخمر والخبز ومعالجة العيوب.')),
 (PA, 'pastry-desserts-chocolate.html', '11', ('Pastry, Desserts & Chocolate','الحلويات والشوكولاتة'), ('Pastry','الحلويات'),
  ('Ingredient functionality, creams, doughs, frozen desserts and chocolate.','وظائف المكونات والكريمات والعجائن والمجمدات والشوكولاتة.')),
 (MO, 'modernist-cuisine.html', '12', ('Modernist Cuisine & Molecular Techniques','المطبخ الحديث والتقنيات الجزيئية'), ('Modernist','المطبخ الحديث'),
  ('Hydrocolloids, spherification, foams and precision, with their limits and hazards.','الغرويات والتكوير والرغاوي والدقة، مع حدودها ومخاطرها.')),
 (CU, 'international-cuisines.html', '13', ('International Cuisines & Culinary Identity','المطابخ العالمية والهوية'), ('Cuisines','المطابخ العالمية'),
  ('Twenty cuisines: history, regions, pantry, technique, repertoire, authenticity and a standardized recipe for each.','عشرون مطبخًا: التاريخ والأقاليم والمؤونة والتقنيات والأطباق والأصالة ووصفة قياسية لكل منها.')),
 (MG, 'kitchen-management-leadership.html', '16', ('Kitchen Management & Leadership','إدارة المطبخ والقيادة'), ('Management','الإدارة'),
  ('Brigade, leadership, hiring, training, performance, scheduling and labour cost.','البريجاد والقيادة والتوظيف والتدريب والأداء والجدولة وتكلفة العمالة.')),
 (PR, 'production-quality-systems.html', '17', ('Production, Quality & Kitchen Systems','الإنتاج والجودة ونظم المطبخ'), ('Production','الإنتاج'),
  ('Production planning, service systems, equipment, quality control, waste, audits and KPIs.','تخطيط الإنتاج وأنظمة الخدمة والمعدات وضبط الجودة والهدر والتدقيق ومؤشرات الأداء.')),
]
def cooking():
    for M, file, num, title, crumb, intro in COOKING:
        section(file, num, title, intro, M, crumb, intro[0] + (' Bilingual, with standardized recipes.' if M.RECIPES else ' Bilingual professional guide.'), extra=[recipe_block(M)] if M.RECIPES else [])

def safety():
    section('food-safety-haccp.html', '14', ('Food Safety, HACCP & Hygiene','سلامة الغذاء والهاسب والنظافة'),
        ('Hazards, hygiene, temperature control and HACCP for professional kitchens. Legal limits differ by country.','المخاطر والنظافة وضبط الحرارة والهاسب في المطابخ الاحترافية. الحدود القانونية تختلف بين الدول.'), F, ('Food Safety','سلامة الغذاء'),
        'Bilingual professional food safety and HACCP guide with temperature references, allergen management and editable logs.',
        extra=[('forms','Editable forms','نماذج قابلة للتعديل', forms_html(F.FORMS))], extra_js=['sheets.js'],
        after_lead='<div class="callout"><b>'+t('HACCP operational records','سجلات الهاسب التشغيلية')+'</b><p>'+t('Open the bilingual logbook to record receiving, temperatures, cleaning, allergens, corrective actions and verification.','افتح دفتر السجلات ثنائي اللغة لتوثيق الاستلام ودرجات الحرارة والتنظيف ومسببات الحساسية والإجراءات التصحيحية والتحقق.')+'</p><p><a href="haccp-records.html">'+t('Open HACCP Records →','افتح سجلات الهاسب ←')+'</a></p></div>')

def costing():
    section('menu-engineering-costing.html', '15', ('Menu Engineering, Costing & Purchasing','هندسة القوائم والتكلفة والمشتريات'),
        ('From butcher test to profit report: worked examples and working templates. All prices are illustrative and currency-neutral.','من اختبار الجزارة إلى تقرير الربحية: أمثلة محسوبة وقوالب عملية. جميع الأسعار افتراضية ودون عملة محددة.'), C, ('Costing','التكلفة'),
        'Bilingual guide to recipe costing, yield, menu engineering, purchasing, inventory and food cost variance with working templates.',
        extra=[('templates','Calculation templates','قوالب الحساب', cost_tools()), ('forms','Editable forms','نماذج قابلة للتعديل', forms_html(C.FORMS))], extra_js=['sheets.js'])

# ---------- index of all 18 sections ----------
SECTIONS = [
 ('Cooking Fundamentals','أساسيات الطهي','index.html#fundamentals','existing'), ('Sauces & Emulsions','الصلصات والمستحلبات','sauces-emulsions.html','existing'),
 ('Stocks, Broths & Consommés','المرق والكونسوميه','stocks-broths-consommes.html','new'), ('Soups, Veloutés & Soup Design','الشوربات والفيلوتيه وتصميمها','soups-veloutes.html','new'),
 ('Meat, Poultry & Game','اللحوم والدواجن والطرائد','meat-poultry-game.html','new'), ('Fish & Seafood','الأسماك والمأكولات البحرية','fish-seafood.html','new'), ('Vegetables & Plant-Based Cuisine','الخضراوات والمطبخ النباتي','vegetables-plant-based.html','new'),
 ('Rice, Pasta & Grains','الأرز والمكرونة والحبوب','rice-pasta-grains.html','new'), ('Garde Manger & Cold Kitchen','المطبخ البارد','garde-manger-cold-kitchen.html','new'), ('Bakery & Bread Science','المخبوزات وعلم الخبز','bakery-bread-science.html','new'),
 ('Pastry, Desserts & Chocolate','الحلويات والشوكولاتة','pastry-desserts-chocolate.html','new'), ('Modernist Cuisine & Molecular Techniques','المطبخ الحديث والتقنيات الجزيئية','modernist-cuisine.html','new'), ('International Cuisines & Culinary Identity','المطابخ العالمية والهوية','international-cuisines.html','new'),
 ('Food Safety, HACCP & Hygiene','سلامة الغذاء والهاسب والنظافة','food-safety-haccp.html','new'), ('Menu Engineering, Costing & Purchasing','هندسة القوائم والتكلفة والمشتريات','menu-engineering-costing.html','new'), ('Kitchen Management & Leadership','إدارة المطبخ والقيادة','kitchen-management-leadership.html','new'),
 ('Production, Quality & Kitchen Systems','الإنتاج والجودة ونظم المطبخ','production-quality-systems.html','new'), ('Glossary, Documentation & Assessment','المعجم والنماذج والتقييم','glossary-documentation-assessment.html','new')]
def library():
    status = {'existing':('Available · original content','متاح · المحتوى الأصلي'), 'new':('Available · new','متاح · جديد'), '':('In preparation','قيد الإعداد')}
    extension = {n: f'<p><a href="{u}">{t("Professional extension and recipes","التوسعة المهنية والوصفات")}</a></p>' for n, u in ((1, 'cooking-fundamentals-advanced.html'), (2, 'sauces-advanced.html'))}
    extension[14] = f'<p><a href="food-safety-haccp.html">{t("Full HACCP guide","دليل الهاسب الكامل")}</a></p>'
    items = ''
    for n, (en, ar, url, st) in enumerate(SECTIONS, 1):
        # The index sends section 14 to the HACCP centre; SECTIONS keeps the chapter page for search grouping.
        label, href = en, url
        if url == 'food-safety-haccp.html':
            label, href = 'HACCP &amp; Food Safety Centre', 'haccp-center.html'
        name = f'<a href="{href}">{t(label, ar)}</a>' if url else t(en, ar)
        items += f'<li class="{"" if url else "pending"}"><span class="tag">{n:02d}</span><h3>{name}</h3><p>{t(*status[st])}</p>{extension.get(n, "")}</li>'
    body = f'<h1>{t("Library Index","فهرس الموسوعة")}</h1><p class="lead">{t("Eighteen sections. Only sections marked available have published content.", "ثمانية عشر قسمًا. الأقسام الموسومة «متاح» فقط لها محتوى منشور.")}</p><h2 class="sr">{t("Sections","الأقسام")}</h2><ul class="card-list">{items}</ul>'
    write('library.html', page('library.html','Library Index','فهرس الموسوعة','Section index of the Chef Ahmed Shokry International Culinary Knowledge Library.', body,
          crumbs=[('index.html','Home','الرئيسية'), (None,'Library Index','فهرس الموسوعة')], base='https://www.chefahmedshokry.com/'))

# ---------- calculators ----------
def tools():
    def inp(i, en, ar, v=''): return f'<label for="{i}">{t(en, ar)}</label><input id="{i}" type="text" inputmode="decimal" data-num autocomplete="off"{" data-neg" if i == "t-val" else ""} value="{v}">'
    def box(k, en, ar, inner, out): return f'<section class="chapter" data-calc="{k}" id="{k}"><h2>{t(en, ar)}</h2>{inner}<output id="{out}" aria-live="polite" style="white-space:pre-line"></output>{'<div id="s-warn" class="warnbox" role="alert" hidden></div>' if k == "scale" else ""}</section>'
    body = f'<h1>{t("Kitchen Calculators","حاسبات المطبخ")}</h1><p class="lead">{t("Calculations run in your browser; nothing is sent or saved.", "تتم الحسابات داخل متصفحك ولا يُرسل أو يُحفظ شيء.")}</p><div class="tool-grid">'
    body += box('yield','Yield and edible portion cost','العائد وتكلفة الجزء الصالح', inp('y-ap','As-purchased weight (g)','الوزن المشترى (جم)',1000)+inp('y-ep','Edible weight (g)','وزن الجزء الصالح (جم)',750)+inp('y-price','Purchase price per kg','سعر شراء الكجم',120)+inp('y-need','Edible weight needed (g)','الوزن الصالح المطلوب (جم)',3000), 'y-out')
    body += box('food','Food cost and selling price','تكلفة الطعام وسعر البيع', inp('c-cost','Plate ingredient cost','تكلفة خامات الطبق',60)+inp('c-price','Selling price (before tax and service)','سعر البيع (قبل الضريبة والخدمة)',200)+inp('c-target','Target food cost %','نسبة تكلفة الطعام المستهدفة %',30), 'c-out')
    body += box('scale','Recipe scaling','توسيع الوصفة', inp('s-from','Original portions','الحصص الأصلية',10)+inp('s-to','Required portions','الحصص المطلوبة',25)+f'<label for="s-list">{t("One ingredient per line: name quantity unit","مكوّن في كل سطر: الاسم ثم الكمية ثم الوحدة")}</label><textarea id="s-list" rows="5" style="width:100%;font:inherit;background:#0f1411;color:inherit;border:1px solid var(--line)" dir="auto">Onion 500 g\nWater 2000 ml</textarea><p>{t("Scaling is linear. Check seasoning, evaporation, pan size and cooking time separately.","التوسيع خطي؛ راجع التتبيل والتبخر وحجم الوعاء ووقت الطهي كلًا على حدة.")}</p>', 's-out')
    body += box('temp','Temperature conversion','تحويل الحرارة', inp('t-val','Temperature','درجة الحرارة',74)+f'<label for="t-unit">{t("From","من")}</label><select id="t-unit"><option value="C">°C</option><option value="F">°F</option></select>', 't-out') + '</div>'
    write('tools.html', page('tools.html','Kitchen Calculators','حاسبات المطبخ','Yield, food cost, recipe scaling and temperature calculators for professional kitchens.', body,
          crumbs=[('index.html','Home','الرئيسية'), (None,'Calculators','الحاسبات')], extra_js=['tools.js']))

# ---------- search ----------
def strip(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def lang_only(s, lang):
    other = 'ar' if lang == 'en' else 'en'
    return strip(re.sub(rf'<span lang="{other}" dir="\w+">.*?</span>(?=(?:<span lang=)|[^<]|<|$)', ' ', s, flags=re.S))

def existing(file, expr):
    """Read the original bilingual data straight out of the existing pages, so search always matches them."""
    src = (ROOT / file).read_text(encoding='utf-8')
    script = src[src.index('<script>') + 8 : src.index("let lang=")]
    return json.loads(subprocess.check_output(['node', '-e', script + f';console.log(JSON.stringify({expr}))']))

def section_files():
    extra = {1: 'cooking-fundamentals-advanced.html', 2: 'sauces-advanced.html'}
    return [[n, en, ar, [url.split('#')[0]] + ([extra[n]] if n in extra else [])] for n, (en, ar, url, st) in enumerate(SECTIONS, 1) if url]

def search():
    idx = []
    mods = existing('index.html', 'content')
    for i, (e, a) in enumerate(zip(mods['en']['modules'], mods['ar']['modules'])):
        idx.append(dict(url=f'index.html#lesson-{i+1}', **{l: dict(title=m['title'], section=s, text=strip(m['sub']+' '+m['body'])) for l, m, s in (('en',e,'Cooking Fundamentals'),('ar',a,'أساسيات الطهي'))}))
    chs = existing('sauces-emulsions.html', 'chapters')
    for i, (e, a) in enumerate(zip(chs['en'], chs['ar'])):
        idx.append(dict(url=f'sauces-emulsions.html#chapter-{i+1}', **{l: dict(title=m['t'], section=s, text=strip(m['s']+' '+m['b'])) for l, m, s in (('en',e,'Sauces & Emulsions'),('ar',a,'الصلصات والمستحلبات'))}))
    def add(anchor, en, ar, markup):
        idx.append(dict(url='stocks-broths-consommes.html#'+anchor, en=dict(title=en, section='Stocks, Broths & Consommés', text=lang_only(markup,'en')), ar=dict(title=ar, section='المرق والكونسوميه', text=lang_only(markup,'ar'))))
    for s, en, ar, blocks in S.CHAPTERS: add(s, en, ar, blocks)
    for r in S.RECIPES: add(r['code'].lower(), r['code']+' · '+r['en'], r['code']+' · '+r['ar'], recipe_html(r))
    for file, M, en_s, ar_s in (('food-safety-haccp.html', F, 'Food Safety & HACCP', 'سلامة الغذاء والهاسب'), ('menu-engineering-costing.html', C, 'Menu Engineering & Costing', 'هندسة القوائم والتكلفة'), ('glossary-documentation-assessment.html', GL, 'Glossary & Assessment', 'المعجم والتقييم')):
        for slug, en, ar, blocks in M.CHAPTERS:
            idx.append(dict(url=f'{file}#{slug}', en=dict(title=en, section=en_s, text=lang_only(blocks,'en')), ar=dict(title=ar, section=ar_s, text=lang_only(blocks,'ar'))))
    for M, file, num, title, crumb, intro in COOKING:
        for slug, en, ar, blocks in M.CHAPTERS:
            idx.append(dict(url=f'{file}#{slug}', en=dict(title=en, section=title[0], text=lang_only(blocks,'en')), ar=dict(title=ar, section=title[1], text=lang_only(blocks,'ar'))))
        for r in M.RECIPES:
            markup = recipe_html(r)
            idx.append(dict(url=f'{file}#{r["code"].lower()}', en=dict(title=r['code']+' · '+r['en'], section=title[0], text=lang_only(markup,'en')), ar=dict(title=r['code']+' · '+r['ar'], section=title[1], text=lang_only(markup,'ar'))))
    idx.append(dict(url='haccp-records.html', en=dict(title='HACCP Records & Logbook', section='Food Safety & HACCP', text='Records logbook: receiving, temperatures, cooling, cleaning, allergens, corrective actions, traceability'), ar=dict(title='سجلات الهاسب وسجل المتابعة', section='سلامة الغذاء والهاسب', text='سجلات الاستلام ودرجات الحرارة والتبريد والتنظيف ومسببات الحساسية والإجراءات التصحيحية والتتبع')))
    write('assets/js/search-index.js', 'window.SEARCH_INDEX=' + json.dumps(idx, ensure_ascii=False) + ';\n')
    body = f'<h1>{t("Search the Library","ابحث في الموسوعة")}</h1><div role="search" data-sections="{html.escape(json.dumps(section_files(), ensure_ascii=False))}"><label for="q">{t("Words in English or Arabic","كلمات بالعربية أو الإنجليزية")}</label><input id="q" type="search" style="width:100%" autocomplete="off" aria-controls="results"></div><p id="count" aria-live="polite"></p><ul id="results" class="results"></ul><noscript>Search needs JavaScript. Use the Library Index.</noscript>'
    write('search.html', page('search.html','Search','البحث','Search all published sections of the library in Arabic and English.', body,
          crumbs=[('index.html','Home','الرئيسية'), (None,'Search','البحث')], extra_js=['search-index.js','search-core.js','search.js'], haccp_nav=True))
    return len(idx)

stocks(); cooking(); safety(); costing(); glossary(); library(); tools(); n = search()
urls = ['', 'sauces-emulsions.html', 'stocks-broths-consommes.html', 'soups-veloutes.html', 'meat-poultry-game.html', 'fish-seafood.html', 'vegetables-plant-based.html', 'rice-pasta-grains.html', 'garde-manger-cold-kitchen.html', 'bakery-bread-science.html', 'pastry-desserts-chocolate.html', 'modernist-cuisine.html', 'international-cuisines.html', 'food-safety-haccp.html', 'haccp-center.html', 'haccp-records.html', 'menu-engineering-costing.html', 'kitchen-management-leadership.html', 'production-quality-systems.html', 'glossary-documentation-assessment.html', 'cooking-fundamentals-advanced.html', 'sauces-advanced.html', 'library.html', 'tools.html', 'profile.html', 'career-center/']
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>https://www.chefahmedshokry.com/{u}</loc></url>' for u in urls) + '</urlset>\n')
print('search entries', n)
