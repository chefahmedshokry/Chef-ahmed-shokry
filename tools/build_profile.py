"""Writes profile.html, the professional profile. It writes no other file, so it can be run on its own.

Photographs are picked up automatically (see assets/portfolio/README.md).
The contact details in CONTACT were approved for publication by the website owner (14 December 2026).
"""
import json, pathlib
from lib import t, page, BASE

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORTRAIT = 'assets/profile/portrait.jpg'
CONTACT = {
    'email': 'ahmed-shokry1@outlook.com',
    'phone_uae': '+971 55 396 3532',
    'phone_eg': '+20 103 766 5375',
    'whatsapp_uae': '+971 55 396 3532',
    'whatsapp_eg': '+20 103 766 5375',
    'linkedin': 'https://linkedin.com/in/ahmed-shokry-3b03a8170',
    'facebook': 'https://www.facebook.com/kr.yakw',
}

def L(pairs): return '<ul>' + ''.join(f'<li>{t(*p)}</li>' for p in pairs) + '</ul>'

def section(slug, en, ar, inner):
    return f'<section class="chapter" id="{slug}" aria-labelledby="h-{slug}"><h2 id="h-{slug}">{t(en, ar)}</h2>{inner}</section>'

def portrait():
    if (ROOT / PORTRAIT).exists():
        return (f'<figure class="portrait"><img src="{PORTRAIT}" width="800" height="1000" alt="Portrait of Chef Ahmed Shokry" '
                'data-alt-en="Portrait of Chef Ahmed Shokry" data-alt-ar="صورة الشيف أحمد شكري"></figure>')
    return ('<figure class="portrait empty"><span class="monogram" aria-hidden="true">AS</span>'
            f'<figcaption>{t("Official portrait to be added", "تُضاف الصورة الرسمية لاحقًا")}</figcaption></figure>')

SUMMARY = [
 ('Chef Ahmed Shokry is a culinary professional with more than 10 years of experience in luxury hospitality, international restaurants and high-volume food service in the United Arab Emirates and Egypt.',
  'الشيف أحمد شكري محترف طهي يمتلك خبرة تتجاوز عشر سنوات في الضيافة الفاخرة والمطاعم العالمية وخدمات الأغذية ذات الإنتاج الكبير في الإمارات العربية المتحدة ومصر.'),
 ('His background covers kitchen leadership and operational management, luxury hotel kitchens, airport food service, and Main Kitchen and À la Carte operations.',
  'تشمل خبرته قيادة المطبخ وإدارة عملياته، ومطابخ الفنادق الفاخرة، وخدمات الأغذية في المطارات، وتشغيل المطبخ الرئيسي ومطابخ الخدمة حسب الطلب (À la Carte).'),
 ('He works across menu engineering and complete menu development, in Arabic, Middle Eastern, Mediterranean and international fusion cuisine, with a focus on food cost control and profitability, inventory and purchasing, team development, and food safety, hygiene and HACCP.',
  'ويعمل في هندسة قوائم الطعام وتطويرها بالكامل، في المطبخ العربي والشرق أوسطي والمتوسطي والعالمي المدمج، مع تركيز على ضبط تكلفة الطعام وتحقيق الربحية، وإدارة المخزون والمشتريات، وتطوير فرق العمل، وسلامة الغذاء والنظافة ونظام الهاسب (HACCP).'),
]

SOUS = ('Sous Chef', 'سو شيف'); CDP = ('Chef de Partie', 'شيف دي بارتي (رئيس قسم)')
DUBAI = ('Dubai, UAE', 'دبي، الإمارات'); DXB = ('Dubai International Airport, UAE', 'مطار دبي الدولي، الإمارات')
JOBS = [
 (SOUS, 'One&Only Royal Mirage', DUBAI, ('July 2024 – November 2026', 'يوليو 2024 – نوفمبر 2026'), [
   ('Supervised and led a team of 25 chefs.', 'الإشراف على فريق من 25 طاهيًا وقيادته.'),
   ('Main Kitchen operations.', 'تشغيل المطبخ الرئيسي.'), ('À la Carte service.', 'خدمة الطلب من القائمة (À la Carte).'),
   ('Production planning and kitchen organization.', 'تخطيط الإنتاج وتنظيم المطبخ.'), ('Staff scheduling and shift management.', 'جدولة العاملين وإدارة الورديات.'),
   ('Purchasing and inventory control.', 'المشتريات ومراقبة المخزون.'), ('Food cost management and waste reduction.', 'إدارة تكلفة الطعام وتقليل الهدر.'),
   ('Menu development and recipe standardization.', 'تطوير قوائم الطعام وتوحيد الوصفات.'), ('Staff training and performance evaluation.', 'تدريب العاملين وتقييم الأداء.'),
   ('Maintaining culinary quality and operational standards.', 'الحفاظ على جودة الطهي ومعايير التشغيل.')]),
 (SOUS, 'Avolta', DXB, ('June 2023 – July 2024', 'يونيو 2023 – يوليو 2024'), [
   ('Managed kitchen operations and supervised 35 chefs.', 'إدارة عمليات المطبخ والإشراف على 35 طاهيًا.'),
   ('Full kitchen operational responsibility.', 'المسؤولية الكاملة عن تشغيل المطبخ.'), ('Staff scheduling and shift management.', 'جدولة العاملين وإدارة الورديات.'),
   ('Purchasing and inventory management.', 'إدارة المشتريات والمخزون.'), ('Food cost control and waste management.', 'ضبط تكلفة الطعام وإدارة الهدر.'),
   ('Staff training and development.', 'تدريب العاملين وتطويرهم.'), ('Menu development and quality control.', 'تطوير قوائم الطعام ومراقبة الجودة.')]),
 (CDP, 'Autogrill Middle East', DXB, ('October 2019 – June 2023', 'أكتوبر 2019 – يونيو 2023'), []),
 (CDP, 'Rawabina Restaurant & Sweets', DUBAI, ('October 2017 – October 2019', 'أكتوبر 2017 – أكتوبر 2019'), []),
 (('Demi Chef de Partie', 'ديمي شيف دي بارتي'), 'Al Arrab', DUBAI, ('November 2016 – October 2017', 'نوفمبر 2016 – أكتوبر 2017'), []),
 (('Commis Chef', 'مساعد طاهٍ (Commis)'), 'Radisson', ('Egypt', 'مصر'), ('January 2014 – October 2016', 'يناير 2014 – أكتوبر 2016'), []),
]

RESULTS = [
 ('15%', ('Reduction in annual kitchen food costs', 'خفض التكلفة السنوية لأغذية المطبخ')),
 ('20%', ('Contributed to an increase in customer traffic following a new menu launch', 'المساهمة في زيادة إقبال العملاء بعد إطلاق قائمة طعام جديدة')),
 ('25%', ('Contributed to an increase in revenue following the new menu launch', 'المساهمة في زيادة الإيرادات بعد إطلاق القائمة الجديدة')),
 ('30%', ('Increase in event-based revenue', 'زيادة إيرادات الفعاليات والمناسبات')),
]
MORE = [
 ('10', ('Junior chefs trained and mentored', 'طهاة مبتدئون تم تدريبهم وتوجيههم')),
 ('2', ('Trained chefs who progressed to Sous Chef positions', 'من المتدربين وصلا إلى منصب سو شيف')),
 ('4.9★', ('Google and Yelp rating associated with kitchen operations he contributed to', 'تقييم على Google وYelp مرتبط بعمليات مطبخ ساهم فيها')),
 ('Excel', ('Created inventory-tracking spreadsheets in Microsoft Excel', 'إعداد جداول لمتابعة المخزون على Microsoft Excel')),
]

def cards(items):
    return '<ul class="stats">' + ''.join(f'<li><strong dir="ltr">{n}</strong>{t(*label)}</li>' for n, label in items) + '</ul>'

SPECIALTIES = [
 (('Cuisine specialties', 'التخصصات المطبخية'), [('Arabic & Middle Eastern cuisine', 'المطبخ العربي والشرق أوسطي'), ('Mediterranean cuisine', 'المطبخ المتوسطي'), ('International & fusion cuisine', 'المطبخ العالمي والمدمج'), ('Pastry & desserts', 'المعجنات والحلويات')]),
 (('Kitchen operations', 'عمليات المطبخ'), [('Main Kitchen', 'المطبخ الرئيسي'), ('À la Carte', 'الطلب من القائمة (À la Carte)'), ('Buffet', 'البوفيه'), ('VIP dining', 'ضيافة كبار الشخصيات'), ('Airport food service operations', 'خدمات الأغذية في المطارات')]),
 (('Professional competencies', 'الكفاءات المهنية'), [('Culinary leadership', 'القيادة في فنون الطهي'), ('Kitchen management', 'إدارة المطبخ'), ('Menu engineering', 'هندسة قوائم الطعام'), ('Complete menu creation & development', 'ابتكار قوائم الطعام وتطويرها بالكامل'), ('Recipe innovation', 'ابتكار الوصفات'), ('Recipe standardization', 'توحيد الوصفات'), ('Food cost control', 'ضبط تكلفة الطعام'), ('Profitability management', 'إدارة الربحية'), ('Inventory management', 'إدارة المخزون'), ('Purchasing', 'المشتريات'), ('Team training & development', 'تدريب الفرق وتطويرها'), ('Food safety & HACCP', 'سلامة الغذاء ونظام الهاسب'), ('Quality control', 'مراقبة الجودة'), ('Plating & presentation', 'التنسيق وفن التقديم')]),
]

# Listed as supplied by the chef. No accreditation claim is added beyond what was supplied.
CERTS = [
 (('Professional culinary certifications', 'الشهادات المهنية في الطهي'), [
   ('Certified Sous Chef (CSC) — Worldchefs (World Association of Chefs’ Societies)', 'سو شيف معتمد (CSC) — الاتحاد العالمي لجمعيات الطهاة (Worldchefs)'),
   ('Certified USA Cheese Specialist — USA Cheese Guild', 'أخصائي معتمد في الأجبان الأمريكية — USA Cheese Guild')]),
 (('Food safety & workplace training', 'سلامة الغذاء وتدريب بيئة العمل'), [
   ('Basic Food Hygiene Training: Food and Nutrition — UAE, May 2023', 'التدريب الأساسي على صحة الغذاء: الأغذية والتغذية — الإمارات، مايو 2023'),
   ('PIC Level 3', 'المسؤول عن سلامة الغذاء (PIC) — المستوى 3'), ('Fire Safety Training', 'التدريب على السلامة من الحريق'), ('First Aid Training', 'التدريب على الإسعافات الأولية'),
   ('First Aid Certificate — Faculty of Medicine, Tanta', 'شهادة الإسعافات الأولية — كلية الطب، طنطا')]),
 (('Culinary workshops & programmes', 'ورش العمل وبرامج الطهي'), [
   ('Unlocking the Potential of U.S. Poultry (2024)', 'ورشة Unlocking the Potential of U.S. Poultry للدواجن الأمريكية (2024)'),
   ('U.S. Rice Chef Training Workshop — U.S. Rice Producers Association with ICCA Dubai', 'ورشة تدريب الطهاة على الأرز الأمريكي — رابطة منتجي الأرز الأمريكي مع ICCA دبي'),
   ('Culinary Arts Study Program — Egyptian Chefs Association', 'برنامج دراسة فنون الطهي — جمعية الطهاة المصريين'),
   ('Unilever Food Solutions Certificate', 'شهادة Unilever Food Solutions'), ('Edraak Certificate', 'شهادة من منصة إدراك')]),
 (('Worldchefs & sustainability', 'Worldchefs والاستدامة'), [
   ('Education for Culinary Professionals — Worldchefs Academy (2026)', 'Education for Culinary Professionals — أكاديمية Worldchefs (2026)'),
   ('Art & Science Goes Digital: Future — Worldchefs Organization (2023)', 'Art & Science Goes Digital: Future — منظمة Worldchefs (2023)'),
   ('Understanding the Food Systems and Reducing Impact Through Operations — Mindful Kitchen Series, FoodChoices4LIFE (2026)', 'فهم النظم الغذائية وتقليل الأثر من خلال العمليات — Mindful Kitchen Series، ‏FoodChoices4LIFE (2026)')]),
 (('Egyptian professional documents', 'المستندات المهنية المصرية'), [
   ('Ministry of Labour, Egypt: Trade Practice Card — Kitchen Worker, occupational code 512003, issued 22 September 2026', 'وزارة العمل المصرية: كارنيه مزاولة المهنة — عامل مطبخ، الرمز المهني 512003، صادر في 22 سبتمبر 2026'),
   ('Skill Measurement Certificate — Kitchen Worker, General Skilled, issued 22 September 2026', 'شهادة قياس مستوى المهارة — عامل مطبخ، ماهر عام، صادرة في 22 سبتمبر 2026')]),
 (('Memberships & industry service', 'العضويات وخدمة المهنة'), [
   ('Senior Member — Emirates Culinary Guild', 'عضو أول (Senior Member) — نقابة الطهاة الإماراتية (Emirates Culinary Guild)'),
   ('Member — Egyptian Chefs Association', 'عضو — جمعية الطهاة المصريين'),
   ('Marshal — International Emirates Salon Culinaire 2025, Certificate of Appreciation', 'مشرف تنظيم (Marshal) — صالون الإمارات الدولي للطهي 2025، شهادة تقدير')]),
]

GALLERY = [('main-courses', 'Main courses & meat', 'الأطباق الرئيسية واللحوم'), ('fish-seafood', 'Fish & seafood', 'الأسماك والمأكولات البحرية'),
           ('appetizers-salads', 'Appetizers & salads', 'المقبلات والسلطات'), ('desserts-pastry', 'Desserts & pastry', 'الحلويات والمعجنات'),
           ('cold-kitchen', 'Cold kitchen & canapés', 'المطبخ البارد والكانابيه')]

def gallery():
    out = []
    for slug, en, ar in GALLERY:
        folder = ROOT / 'assets' / 'portfolio' / slug
        photos = sorted(p for p in folder.glob('*') if p.suffix.lower() in ('.jpg', '.jpeg', '.webp', '.png')) if folder.exists() else []
        if photos:
            tiles = ''.join(f'<img src="assets/portfolio/{slug}/{p.name}" loading="lazy" width="600" height="450" alt="{en} — photograph {i}" data-alt-en="{en} — photograph {i}" data-alt-ar="{ar} — صورة {i}">' for i, p in enumerate(photos, 1))
        else:
            tiles = f'<div class="slot">{t("Placeholder: the chef’s own photographs will be added", "مكان محجوز: تُضاف صور أطباق الشيف الأصلية")}</div>'
        out.append(f'<div class="gallery-group"><h3>{t(en, ar)}</h3><div class="shots">{tiles}</div></div>')
    return ''.join(out)

def contact():
    if not CONTACT:
        return (f'<p>{t("Chef Ahmed Shokry is open to international opportunities.", "الشيف أحمد شكري متاح للفرص المهنية الدولية.")}</p>'
                f'<div class="callout">{t("Contact details will be published here after final approval.", "تُنشر بيانات التواصل هنا بعد الموافقة النهائية.")}</div>')
    labels = {'email': ('Email', 'البريد الإلكتروني', 'mailto:'), 'phone_uae': ('Phone (UAE)', 'هاتف الإمارات', 'tel:'), 'phone_eg': ('Phone (Egypt)', 'هاتف مصر', 'tel:'),
              'whatsapp_uae': ('WhatsApp (UAE)', 'واتساب الإمارات', 'https://wa.me/'), 'whatsapp_eg': ('WhatsApp (Egypt)', 'واتساب مصر', 'https://wa.me/'),
              'linkedin': ('LinkedIn', 'LinkedIn', ''), 'facebook': ('Facebook', 'Facebook', '')}
    rows = ''
    for key, value in CONTACT.items():
        en, ar, scheme = labels[key]
        href = scheme + (''.join(c for c in value if c.isdigit()) if scheme.startswith('https') else value.replace(' ', ''))
        rows += f'<li><b>{t(en, ar)}</b> <a href="{href}" rel="noopener"><bdi dir="ltr">{value.removeprefix("https://").removeprefix("www.")}</bdi></a></li>'
    intro = t("Chef Ahmed Shokry is open to international opportunities.", "الشيف أحمد شكري متاح للفرص المهنية الدولية.")
    return f'<p>{intro}</p><ul class="contacts">{rows}</ul>'

def build():
    jobs = ''.join(
        f'<li><p class="when">{t(*dates)}</p><h3>{t(*role)}</h3><p class="where"><bdi>{org}</bdi> · {t(*place)}</p>{L(duties) if duties else ""}</li>'
        for role, org, place, dates, duties in JOBS)
    blocks = lambda data: '<div class="columns">' + ''.join(f'<div><h3>{t(*title)}</h3>{L(items)}</div>' for title, items in data) + '</div>'
    toc = [('about', 'About', 'نبذة'), ('experience', 'Experience', 'الخبرة'), ('achievements', 'Achievements', 'الإنجازات'), ('specialties', 'Specialties', 'التخصصات'),
           ('certifications', 'Certifications', 'الشهادات'), ('education', 'Education', 'التعليم'), ('portfolio', 'Portfolio', 'معرض الأعمال'), ('contact', 'Contact', 'التواصل')]
    person = {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Ahmed Shokry', 'alternateName': ['Chef Ahmed Shokry', 'الشيف أحمد شكري'],
              'jobTitle': 'Sous Chef', 'nationality': 'Egyptian', 'url': BASE + 'profile.html', 'sameAs': [CONTACT['linkedin'], CONTACT['facebook']],
              'memberOf': [{'@type': 'Organization', 'name': 'Emirates Culinary Guild'}, {'@type': 'Organization', 'name': 'Egyptian Chefs Association'}],
              'knowsAbout': ['Kitchen management', 'Menu engineering', 'Food cost control', 'HACCP', 'Arabic and Middle Eastern cuisine', 'Mediterranean cuisine']}
    body = f'''<div class="hero-profile">{portrait()}
<div><p class="status">{t("Open to international opportunities", "متاح للفرص المهنية الدولية")}</p>
<h1>{t("Chef Ahmed Shokry", "الشيف أحمد شكري")}</h1>
<p class="headline">{t("Executive Sous Chef | Chef de Cuisine | Kitchen Manager", "مساعد الشيف التنفيذي | رئيس المطبخ (Chef de Cuisine) | مدير مطبخ")}</p>
<dl class="keyfacts"><div><dt>{t("Experience", "الخبرة")}</dt><dd>{t("10+ years · UAE and Egypt", "أكثر من 10 سنوات · الإمارات ومصر")}</dd></div>
<div><dt>{t("Availability", "مكان العمل")}</dt><dd>{t("Available internationally", "متاح للعمل دوليًا")}</dd></div>
<div><dt>{t("Nationality", "الجنسية")}</dt><dd>{t("Egyptian", "مصري")}</dd></div></dl>
<p><a class="btn" href="#experience">{t("Career history", "المسيرة المهنية")}</a> <a class="btn" href="#contact">{t("Contact", "التواصل")}</a></p></div></div>
<nav class="sections" aria-label="Profile sections">{"".join(f'<a href="#{i}">{t(e, a)}</a>' for i, e, a in toc)}</nav>
{section("about", "Professional profile", "النبذة المهنية", "".join(f"<p>{t(*p)}</p>" for p in SUMMARY))}
{section("experience", "Professional experience", "الخبرة العملية", f'<ol class="timeline">{jobs}</ol>')}
{section("achievements", "Selected achievements", "أبرز الإنجازات", f'<h3>{t("At One&Only Royal Mirage", "في One&Only Royal Mirage")}</h3><p class="lead">{t("Results achieved as part of the kitchen and hotel team.", "نتائج تحققت ضمن فريق المطبخ والفندق.")}</p>{cards(RESULTS)}<h3>{t("Across his career", "خلال مسيرته المهنية")}</h3>{cards(MORE)}')}
{section("specialties", "Culinary specialties", "التخصصات في فنون الطهي", blocks(SPECIALTIES))}
{section("certifications", "Certifications and professional development", "الشهادات والتطوير المهني", blocks(CERTS))}
{section("education", "Education", "التعليم", f'<h3>{t("Secondary School Certificate, Literary Specialization", "شهادة الثانوية — القسم الأدبي")}</h3><p>{t("Sharia and Law Secondary School, Cairo, Egypt · August 2014 · Result: Very Good", "مدرسة الشريعة والقانون الثانوية، القاهرة، مصر · أغسطس 2014 · التقدير: جيد جدًا")}</p><p>{t("Distinction in Restaurant and Food Services Management", "تميّز في إدارة المطاعم وخدمات الأغذية")}</p>')}
{section("portfolio", "Culinary portfolio", "معرض أعمال الطهي", gallery())}
{section("contact", "Contact and opportunities", "التواصل والفرص المهنية", contact())}
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>'''
    html = page('profile.html', 'Professional Profile', 'الملف المهني',
                'Chef Ahmed Shokry: Sous Chef with 10+ years in luxury hospitality, airport food service and restaurants in the UAE and Egypt. Open to international opportunities.',
                body, crumbs=[('index.html', 'Home', 'الرئيسية'), (None, 'Professional Profile', 'الملف المهني')])
    html = html.replace('<link rel="stylesheet" href="assets/css/library.css">', '<link rel="stylesheet" href="assets/css/library.css">\n<link rel="stylesheet" href="assets/css/profile.css">')
    html = html.replace('property="og:type" content="website"', 'property="og:type" content="profile"')
    # The educational-reference disclaimer belongs to the library pages, not to a personal profile.
    start = html.index('<p><span lang="en" dir="ltr">Educational reference.')
    html = html[:start] + html[html.index('</p>', start) + 4:]
    html = html.replace('</body>', '<script src="assets/js/profile.js"></script>\n</body>')
    (ROOT / 'profile.html').write_text(html, encoding='utf-8')

if __name__ == '__main__':
    build()
    print('profile.html written')
