"""Section 18: Glossary, Documentation & Assessment."""
from lib import t, P, H, UL, OL, NOTE, TABLE

CHAPTERS, RECIPES = [], []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

def gloss(slug, en, ar, rows):
    """rows: (English term, Arabic term, English meaning, Arabic meaning)"""
    ch(slug, en, ar, TABLE([('Term','المصطلح'),('Meaning','المعنى')], [[(f'<b>{a}</b>', f'<b>{b}</b> <span dir="ltr">({a})</span>'), (c, d)] for a, b, c, d in rows]))

gloss('methods-terms', 'Cooking methods', 'طرق الطهي', [
 ('Blanch','السلق الخاطف','Brief boiling, usually followed by chilling','غلي قصير يتبعه تبريد غالبًا'),('Braise','التسبيك','Sear, then cook covered in some liquid','تحمير ثم طهي مغطى في بعض السائل'),
 ('Deglaze','فك الرواسب','Dissolve pan residue with liquid','إذابة رواسب المقلاة بسائل'),('Poach','السلق الهادئ','Cook in liquid below a simmer','طهي في سائل دون الغليان'),
 ('Sauté','السوتيه','Fast cooking in a little hot fat','طهي سريع في قليل دهن ساخن'),('Sweat','التذبيل','Soften gently without colour','تليين هادئ دون لون'),
 ('Confit','الكونفي','Slow cooking in fat or syrup','طهي بطيء في دهن أو شراب'),('Sous vide','سو فيد','Vacuum-packed cooking at controlled temperature','طهي مفرغ الهواء بحرارة مضبوطة')])
gloss('french-terms', 'French–English culinary terminology', 'المصطلحات الفرنسية والإنجليزية', [
 ('Mise en place','ميز أون بلاس','Everything in its place: preparation before service','كل شيء في مكانه: التحضير قبل الخدمة'),('Nappé','ناباج','Thick enough to coat a spoon','قوام يكسو الملعقة'),
 ('Monter au beurre','الربط بالزبدة','Whisk cold butter into a sauce to finish','خفق زبدة باردة لإنهاء الصلصة'),('Chinois','شينوا','Fine conical strainer','مصفاة مخروطية دقيقة'),
 ('Julienne','جوليان','Fine matchstick cut','تقطيع أعواد رفيعة'),('Bain-marie','حمام مائي','Water bath for gentle heat','حمام ماء لحرارة لطيفة'),
 ('Fond','الفون','Stock, or browned pan residue','مرق أو رواسب محمرة'),('À la minute','أ لا مينيت','Cooked to order','يطهى عند الطلب'),
 ('Garde manger','جارد مانجيه','Cold kitchen station','محطة المطبخ البارد'),('Entremetier','أنترميتييه','Station for soups, vegetables and starches','محطة الشوربات والخضار والنشويات')])
gloss('equipment-terms', 'Kitchen equipment', 'معدات المطبخ', [
 ('Combi oven','الفرن المدمج','Dry heat, steam or both','حرارة جافة أو بخار أو معًا'),('Blast chiller','المبرد الصدمي','Rapid cooling unit','وحدة تبريد سريع'),
 ('Salamander','السلمندر','Overhead grill for finishing','شواية علوية للإنهاء'),('Bratt pan','المقلاة القلابة','Large tilting pan','مقلاة كبيرة مائلة'),
 ('Mandoline','المندولين','Adjustable slicer; use the guard','مقطعة شرائح يدوية مع الواقي'),('Probe thermometer','ميزان حرارة بمجس','Measures core temperature','يقيس حرارة القلب')])
gloss('ingredient-terms', 'Ingredients', 'المكونات', [
 ('Mirepoix','ميربوا','Onion, carrot, celery','بصل وجزر وكرفس'),('Bouquet garni','باقة الأعشاب','Tied herbs for flavouring','أعشاب مربوطة للنكهة'),
 ('Clarified butter','زبدة مصفاة','Butter fat without water and milk solids','دهن زبدة دون ماء ومواد لبنية'),('Crème fraîche','القشدة الحامضة','Cultured cream','كريمة مزروعة'),
 ('Semolina','السميد','Coarse wheat middlings','جريش قمح'),('Gelatin','الجيلاتين','Animal collagen setting agent; check source','مادة تهلم من الكولاجين، تحقق من المصدر')])
gloss('butchery-terms', 'Butchery', 'الجزارة', [
 ('Primal cut','القطعية الرئيسية','First large division of a carcass','أول تقسيم كبير للذبيحة'),('Trim','التشذيب','Remove excess fat and sinew','إزالة الدهن والأوتار الزائدة'),
 ('Debone','نزع العظم','Remove bones','إزالة العظام'),('Silver skin','الغشاء الفضي','Tough connective membrane','غشاء ضام قاسٍ'),
 ('Marbling','التعريق الدهني','Fat within the muscle','دهن داخل العضلة'),('Yield','العائد','Usable share after trimming or cooking','نسبة الصالح بعد التشذيب أو الطهي')])
gloss('pastry-terms', 'Pastry and bakery', 'الحلويات والمخبوزات', [
 ('Autolyse','الأوتوليز','Rest flour and water before mixing','راحة الدقيق والماء قبل العجن'),('Proofing','التخمير النهائي','Final rise of shaped dough','ارتفاع العجين المشكل الأخير'),
 ('Lamination','التوريق','Folding butter into dough','طي الزبدة في العجين'),('Tempering','تقسية الشوكولاتة','Controlled cooling and warming of chocolate','تبريد وتسخين محكوم للشوكولاتة'),
 ('Ganache','جاناش','Chocolate and cream emulsion','مستحلب شوكولاتة وكريمة'),('Crème anglaise','كريم أنجليز','Stirred egg custard sauce','صلصة كسترد بالبيض')])
gloss('sauce-terms', 'Sauces', 'الصلصات', [
 ('Roux','الرو','Cooked flour and fat','دقيق ودهن مطهوان'),('Liaison','ليزون','Yolk and cream finishing thickener','صفار وكريمة للربط'),('Slurry','المحلول النشوي','Starch dispersed in cold liquid','نشا مذاب في سائل بارد'),
 ('Emulsion','المستحلب','Droplets of one liquid dispersed in another','قطرات سائل معلقة في آخر'),('Jus','الجوس','Light meat juice sauce','صلصة عصارة لحم خفيفة'),('Coulis','الكوليه','Passed fruit or vegetable purée','هريس فاكهة أو خضار مصفى')])
gloss('science-terms', 'Food science', 'علم الغذاء', [
 ('Maillard reaction','تفاعل ميلارد','Browning between amino acids and reducing sugars','تحمير بين الأحماض الأمينية والسكريات المختزلة'),('Caramelisation','الكرملة','Browning of sugar by heat','تغير السكر بالحرارة'),
 ('Gelatinisation','الجلتنة','Starch swells and thickens with heat and water','انتفاخ النشا وتكثيفه بالحرارة والماء'),('Coagulation','التخثر','Proteins set','تماسك البروتين'),
 ('Denaturation','تغير طبيعة البروتين','Protein structure unfolds','انفراد بنية البروتين'),('Retrogradation','ارتجاع النشا','Starch re-orders on cooling; staling','إعادة ترتيب النشا بالتبريد (البيات)'),
 ('Water activity','النشاط المائي','Water available to microbes','الماء المتاح للميكروبات'),('pH','الأس الهيدروجيني','Measure of acidity','مقياس الحموضة')])
ch('abbreviations', 'Abbreviations', 'الاختصارات',
 TABLE([('Abbreviation','الاختصار'),('Meaning','المعنى')], [
  ['HACCP',('Hazard Analysis and Critical Control Point','تحليل المخاطر ونقاط التحكم الحرجة')],['CCP',('Critical Control Point','نقطة تحكم حرجة')],['FIFO / FEFO',('First in (first expiring), first out','الوارد أولًا / الأقرب انتهاءً أولًا')],
  ['GMP',('Good Manufacturing Practice','ممارسات التصنيع الجيدة')],['SOP',('Standard Operating Procedure','إجراء التشغيل القياسي')],['AP / EP',('As purchased / edible portion','كما اشتري / الجزء الصالح')],
  ['KPI',('Key Performance Indicator','مؤشر أداء رئيسي')],['CDP',('Chef de Partie','رئيس محطة')],['TCS',('Time/Temperature Control for Safety food','غذاء يحتاج ضبط الوقت والحرارة للسلامة')],['BEO',('Banquet Event Order','أمر مناسبة الوليمة')]]))

ch('written-exam', 'Written examination', 'الاختبار التحريري',
 P('Part A is the automatic quiz below (pass mark suggested: 80%). Part B is answered in writing and marked by an assessor.','الجزء أ هو الاختبار الآلي أدناه (درجة النجاح المقترحة 80%)، والجزء ب تحريري يصححه المقيّم.'),
 H('Part B (10 marks each)','الجزء ب (10 درجات لكل سؤال)'),
 OL(('Draw a HACCP flow for cook–chill chicken and name two control points with limits.','ارسم مسار هاسب لدجاج مطهو ومبرد وسمِّ نقطتي تحكم بحدودهما.'),
    ('A dish costs 72 and food cost target is 30%. Calculate the minimum price and discuss whether it suits the market.','تكلفة طبق 72 والمستهدف 30%: احسب أقل سعر وناقش ملاءمته للسوق.'),
    ('Explain why a hollandaise splits and give two corrections.','فسر انفصال الهولنديز وقدم تصحيحين.'),
    ('Plan production for a 150-guest buffet, including holding and discard rules.','خطط إنتاج بوفيه لـ150 ضيفًا مع قواعد الحفظ والتخلص.'),
    ('How do you handle an allergic guest’s order from ticket to table?','كيف تدير طلب ضيف لديه حساسية من الورقة حتى المائدة؟')))

ch('practical-exam', 'Practical assessments', 'التقييم العملي',
 TABLE([('Task','المهمة'),('Time','الزمن'),('Evidence','الدليل')], [
  [('Knife cuts: brunoise, julienne, small dice','التقطيع: برونواز وجوليان ومكعبات صغيرة'),'30 min',('Uniformity, yield, safety','التساوي والعائد والأمان')],
  [('One stock-based sauce and one emulsion','صلصة من المرق ومستحلب'),'60 min',('Texture, taste, temperature log','القوام والطعم وسجل الحرارة')],
  [('Protein to target temperature with garnish','بروتين بالحرارة المستهدفة مع زينة'),'45 min',('Core reading, resting, plating','قياس القلب والراحة والتقديم')],
  [('Station set-up and close-down','تجهيز المحطة وإغلاقها'),'30 min',('Labels, separation, cleanliness','البطاقات والفصل والنظافة')]]),
 H('Marking rubric (100)','سلم الدرجات (100)'),
 TABLE([('Criterion','المعيار'),('Marks','الدرجات')], [
  [('Food safety and hygiene (any critical breach = fail)','السلامة والنظافة (أي خرق حرج = رسوب)'),'30'],[('Technique','التقنية'),'25'],[('Taste, texture, temperature','الطعم والقوام والحرارة'),'25'],[('Organisation and time','التنظيم والوقت'),'10'],[('Presentation and waste','التقديم والهدر'),'10']]))

ch('advanced-competency', 'Advanced chef competency assessment', 'تقييم كفاءة الشيف المتقدم',
 P('For sous chef candidates and above. Score each 1–4 (1 learning, 4 can teach) with evidence from observed work over several weeks. These are internal tools and grant no certificate or accreditation.','لمرشحي السوس شيف فأعلى. قيّم كل بند من 1 إلى 4 (1 يتعلم، 4 يستطيع التعليم) بأدلة من عمل ملاحظ عبر أسابيع. هذه أدوات داخلية ولا تمنح شهادة أو اعتمادًا.'),
 TABLE([('Competency','الكفاءة'),('Evidence required','الدليل المطلوب'),('Score','الدرجة')], [
  [('Culinary mastery across stations','إتقان المحطات'),('Tastings and observed services','تذوق وخدمات ملاحظة'),'__'],
  [('Menu development and costing','تطوير القوائم والتكلفة'),('A costed menu with yield tests','قائمة محسوبة مع اختبارات العائد'),'__'],
  [('Food safety system','نظام السلامة'),('HACCP plan review and closed actions','مراجعة خطة الهاسب وإجراءات مغلقة'),'__'],
  [('Production and events','الإنتاج والمناسبات'),('A banquet plan and its review','خطة وليمة ومراجعتها'),'__'],
  [('Leadership and training','القيادة والتدريب'),('Training records and team feedback','سجلات التدريب ورأي الفريق'),'__'],
  [('Financial and waste control','الضبط المالي والهدر'),('Variance report with actions','تقرير انحراف بإجراءات'),'__']]))

import content_glossary_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('“Nappé” means:','«ناباج» تعني:'),[('Coats a spoon','يكسو الملعقة'),('Burnt','محروق'),('Frozen','مجمد')],0,('A consistency term.','مصطلح قوام.')),
 (('CCP stands for:','CCP تعني:'),[('Chef cooking plan','خطة طهي الشيف'),('Critical control point','نقطة تحكم حرجة'),('Cold chain product','منتج سلسلة التبريد')],1,('A HACCP term.','مصطلح هاسب.')),
 (('Retrogradation is linked to:','ارتجاع النشا يرتبط بـ:'),[('Caramel colour','لون الكراميل'),('Staling of bread and rice','بيات الخبز والأرز'),('Gluten forming','تكون الجلوتين')],1,('Starch re-orders.','النشا يعيد ترتيبه.')),
 (('Poultry core temperature (FDA):','حرارة قلب الدواجن (FDA):'),[('63°C','63°م'),('68°C','68°م'),('74°C','74°م')],2,('Follow local law.','راجع القانون المحلي.')),
 (('FEFO means:','FEFO تعني:'),[('First expiring, first out','الأقرب انتهاءً يخرج أولًا'),('First expensive, first out','الأغلى أولًا'),('Freeze early','التجميد مبكرًا')],0,('Stock rotation.','تدوير المخزون.')),
 (('A yield of 750 g from 1 kg is:','750 جم من 1 كجم عائدها:'),[('25%','25%'),('75%','75%'),('133%','133%')],1,('750 ÷ 1000.','750 ÷ 1000.')),
 (('Mirepoix is:','الميربوا:'),[('Onion, carrot, celery','بصل وجزر وكرفس'),('Flour and butter','دقيق وزبدة'),('Cream and yolk','كريمة وصفار')],0,('An aromatic base.','أساس عطري.')),
 (('Cooling stage one is:','المرحلة الأولى للتبريد:'),[('57→21°C within 2 h','57←21°م خلال ساعتين'),('57→5°C within 8 h','57←5°م خلال 8 ساعات'),('No limit','دون حد')],0,('FDA Food Code.','كود الغذاء FDA.')),
]
_DISTRACTOR = [('Whipped','مخفوق'),('Core cooking process','عملية طهي أساسية'),('Fat separation','انفصال الدهن'),('50°C','50°م'),('Fish ends on Friday','السمك ينتهي الجمعة'),('7%','7%'),('Garlic and chilli','ثوم وفلفل'),('No cooling needed','لا حاجة للتبريد')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Uses kitchen terminology correctly in both languages','يستخدم المصطلحات صحيحة باللغتين'),('Completes logs accurately and at the time','يملأ السجلات بدقة وفي وقتها'),('Passes the written and practical assessments','يجتاز التحريري والعملي')]

def F(i, en, ar, *cols): return (i, en, ar, [c.split('|') for c in cols])
FORMS = [
 F('recipe-header','Standard recipe template: identity','نموذج وصفة قياسية: البيانات','Name AR/EN|الاسم ع/إ','Code and version|الكود والإصدار','Yield and portion|العائد والحصة','Prep / cook time|زمن التحضير / الطهي','Allergens|مسببات الحساسية','Approved by|اعتمدها'),
 F('recipe-ingredients','Standard recipe template: ingredients','نموذج وصفة: المكونات','Ingredient|المكون','Quantity g/ml|الكمية جم/مل','Specification / preparation|المواصفة / التجهيز','Price per kg or L|سعر الكجم أو اللتر','Cost|التكلفة'),
 F('recipe-method','Standard recipe template: method and control','نموذج وصفة: الطريقة والضبط','Step|الخطوة','Action|الإجراء','Temperature / time|الحرارة / الزمن','Critical control|نقطة التحكم','Quality check|فحص الجودة'),
 F('production-sheet','Production sheet','ورقة الإنتاج','Item|الصنف','Par|المطلوب','On hand|المتاح','Make|للإنتاج','Owner|المسؤول','Due|الموعد','Done|تم'),
 F('prep-list','Station prep list','قائمة تحضير المحطة','Task|المهمة','Quantity|الكمية','Priority|الأولوية','Start|البدء','Finish|الانتهاء','Initials|التوقيع'),
 F('haccp-plan','HACCP plan form','نموذج خطة الهاسب','Step|الخطوة','Hazard|الخطر','CCP yes/no|نقطة حرجة','Critical limit|الحد الحرج','Monitoring: who and how often|المراقبة: من ومتى','Corrective action|التصحيح','Verification|التحقق'),
 F('temperature-log','Temperature log','سجل الحرارة','Date and time|التاريخ والوقت','Unit or food|الوحدة أو الغذاء','Reading °C|القراءة','Limit|الحد','Action|الإجراء','Signature|التوقيع'),
 F('receiving-log','Receiving log','سجل الاستلام','Date|التاريخ','Supplier|المورد','Product and lot|المنتج والتشغيلة','Temperature °C|الحرارة','Accept / reject|قبول / رفض','Signature|التوقيع'),
 F('cleaning-schedule','Cleaning schedule','جدول التنظيف','Area or item|المنطقة','Frequency|التكرار','Chemical and dilution|المادة والتخفيف','Contact time|زمن التلامس','Done by|المنفذ','Checked by|المراجع'),
 F('inventory','Inventory sheet','ورقة الجرد','Item|الصنف','Unit|الوحدة','Par|القياسي','On hand|المتاح','Unit price|سعر الوحدة','Value|القيمة'),
 F('costing-sheet','Costing sheet (manual)','ورقة التكلفة (يدوية)','Ingredient|المكون','Quantity|الكمية','Price|السعر','Yield %|العائد %','Line cost|تكلفة البند'),
 F('audit-checklist','Kitchen audit checklist','قائمة تدقيق المطبخ','Check point|بند الفحص','Result yes/no|النتيجة','Grade: critical/major/minor|الدرجة','Root cause|السبب','Owner and date|المسؤول والموعد','Verified|تم التحقق'),
 F('assessment-record','Assessment record','سجل التقييم','Candidate|المتدرب','Task|المهمة','Score|الدرجة','Feedback|الملاحظات','Assessor and date|المقيّم والتاريخ'),
]
REFS = [('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1'),
        ('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('U.S. FDA. <i>Food Code 2026</i>.','https://www.fda.gov/media/194741/download?attachment'),
        ('FAO/WHO Codex. <i>General Principles of Food Hygiene</i> (CXC 1-1969).','https://openknowledge.fao.org/handle/20.500.14283/cc6125en')]
REFS += X.EXTRA_REFS
