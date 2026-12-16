"""Section 01, professional extension. The original eight lessons stay unchanged on the home page."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('terminology', 'Culinary terminology and kitchen organization', 'المصطلحات وتنظيم المطبخ',
 P('This page extends the <a href="index.html#fundamentals">eight original lessons</a>. A shared vocabulary prevents errors: the same word must mean the same action for every cook.',
   'تكمل هذه الصفحة <a href="index.html#fundamentals">الدروس الثمانية الأصلية</a>. اللغة المشتركة تمنع الأخطاء: الكلمة الواحدة يجب أن تعني الفعل نفسه لكل طاهٍ.'),
 TABLE([('Area','المنطقة'),('Work done','العمل'),('Flow rule','قاعدة المسار')], [
  [('Receiving and storage','الاستلام والتخزين'),('Check, label, store','فحص وتعنين وتخزين'),('Raw animal food below ready-to-eat','النيء أسفل الجاهز للأكل')],
  [('Preparation','التحضير'),('Wash, trim, cut, portion','غسل وتشذيب وتقطيع وتقسيم'),('Separate raw and ready-to-eat','فصل النيء عن الجاهز')],
  [('Hot kitchen','المطبخ الساخن'),('Cook and hold','الطهي والحفظ'),('Clear path to the pass','طريق واضح إلى الباس')],
  [('Cold and pastry','البارد والحلواني'),('Ready-to-eat and sweets','الأطعمة الجاهزة والحلويات'),('Cool room, clean tools','مكان بارد وأدوات نظيفة')],
  [('Wash area','الغسل'),('Ware washing and waste','غسل الأواني والمخلفات'),('Dirty never crosses clean','المتسخ لا يقطع مسار النظيف')]]))

ch('mise-time', 'Mise en place, time management and workflow', 'التحضير المسبق وإدارة الوقت ومسار العمل',
 OL(('Read the whole recipe and the event sheet.','اقرأ الوصفة كاملة وورقة المناسبة.'),('List components, quantities and finish times.','اكتب العناصر والكميات ومواعيد الإنهاء.'),('Count back from service: longest and unattended tasks first.','احسب عكسيًا من الخدمة: الأطول وما لا يحتاج مراقبة أولًا.'),('Group similar work, but clean and sanitise between raw and ready-to-eat.','اجمع المتشابه مع التنظيف والتعقيم بين النيء والجاهز.'),('Check at fixed times and hand over what is unfinished.','راجع في أوقات ثابتة وسلّم غير المكتمل.')),
 TABLE([('Time','الوقت'),('Sample station plan (service 13:00)','خطة محطة نموذجية (الخدمة 13:00)')], [
  ['09:00',('Stock on; vegetables washed','وضع المرق وغسل الخضار')],['10:00',('Knife cuts; sauces started','التقطيع وبدء الصلصات')],['11:00',('Braise check; blanching','فحص المسبك والسلق الخاطف')],
  ['12:00',('Taste, set station, temperature log','تذوق وترتيب المحطة وسجل الحرارة')],['12:45',('Briefing and first ticket ready','الاجتماع والاستعداد لأول طلب')]]))

ch('cuts', 'Knife skills and classical cutting dimensions', 'مهارات السكين وأبعاد التقطيع الكلاسيكية',
 P('Even cuts cook evenly. Dimensions below are common classical references; kitchens and textbooks differ slightly, so adopt one chart.','القطع المتساوية تنضج بالتساوي. الأبعاد أدناه مراجع كلاسيكية شائعة وتختلف قليلًا بين المطابخ والكتب، فاعتمد جدولًا واحدًا.'),
 TABLE([('Cut','القطعية'),('Approximate size','المقاس التقريبي'),('Use','الاستخدام')], [
  [('Brunoise','برونواز (مكعبات دقيقة)'),'3 × 3 × 3 mm',('Garnish, sauces','تزيين وصلصات')],[('Small dice','مكعبات صغيرة'),'6 mm',('Sauté, stuffing','سوتيه وحشوات')],
  [('Medium dice','مكعبات متوسطة'),'12 mm',('Soups, stews','شوربات ويخنات')],[('Large dice','مكعبات كبيرة'),'2 cm',('Roasting, mirepoix for long stock','تحمير وميربوا للمرق الطويل')],
  [('Julienne','جوليان'),'3 × 3 mm × 5 cm',('Salads, garnish','سلطات وتزيين')],[('Bâtonnet','باتونيه'),'6 × 6 mm × 6 cm',('Vegetable sticks, fries','أصابع خضار وبطاطس')],
  [('Chiffonade','شيفوناد'),('Fine ribbons','شرائط رفيعة'),('Leaves and herbs','الأوراق والأعشاب')]]),
 UL(('Stable board on a damp cloth; guiding hand in a claw; sharp knife.','لوح ثابت على قطعة مبللة، ويد موجهة على شكل مخلب، وسكين حادة.'),('Never catch a falling knife; carry point down and announce it.','لا تلتقط سكينًا ساقطة، واحملها ورأسها للأسفل ونبه من حولك.')))

ch('methods', 'Heat transfer and dry, moist and combination methods', 'انتقال الحرارة وطرق الطهي الجافة والرطبة والمركبة',
 P('Conduction moves heat by contact, convection by moving air or liquid, radiation by waves. Induction makes the pan itself the heat source. Most methods combine them.','التوصيل ينقل الحرارة بالتلامس، والحمل بحركة الهواء أو السائل، والإشعاع بالموجات. والحث يجعل المقلاة نفسها مصدر الحرارة. وأغلب الطرق تجمعها.'),
 TABLE([('Method','الطريقة'),('Family','العائلة'),('Typical range','المدى المعتاد'),('Suits','يناسب')], [
  [('Poach','السلق الهادئ (بوشيه)'),('Moist','رطبة'),'70–85°C',('Eggs, fish, poultry','البيض والسمك والدواجن')],
  [('Simmer','الغلي الهادئ'),('Moist','رطبة'),'85–96°C',('Stocks, legumes','المرق والبقول')],
  [('Boil','الغلي'),('Moist','رطبة'),'≈100°C',('Pasta, blanching','المكرونة والسلق الخاطف')],
  [('Steam','البخار'),('Moist','رطبة'),'≈100°C',('Vegetables, fish','الخضار والسمك')],
  [('Sauté / pan-fry','سوتيه / تحمير بالمقلاة'),('Dry with fat','جافة بدهن'),('Pan 160–230°C','المقلاة 160–230°م'),('Tender small pieces','القطع الطرية الصغيرة')],
  [('Deep-fry','القلي العميق'),('Dry with fat','جافة بدهن'),'160–190°C',('Coated items, potatoes','المغطاة والبطاطس')],
  [('Roast / bake','الشوي بالفرن / الخبز'),('Dry','جافة'),'120–250°C',('Joints, vegetables, dough','القطع الكبيرة والخضار والعجين')],
  [('Grill / broil','الشواية'),('Dry radiant','إشعاعية جافة'),('High, direct','عالية مباشرة'),('Tender portions','القطع الطرية')],
  [('Braise / stew','التسبيك / اليخني'),('Combination','مركبة'),('Sear, then 90–96°C liquid','تحمير ثم سائل 90–96°م'),('Collagen-rich cuts','القطع الغنية بالكولاجين')]]),
 NOTE('Water boils below 100°C at altitude. Safety is judged by the food’s core temperature, not the method’s temperature.','يغلي الماء دون 100°م في المرتفعات، ويحكم على السلامة بحرارة قلب الطعام لا بحرارة الطريقة.'))

ch('temperature', 'Temperature control', 'ضبط الحرارة',
 TABLE([('Control point','نقطة التحكم'),('Reference (FDA Food Code)','المرجع (كود الغذاء FDA)')], [
  [('Cold holding','الحفظ البارد'),'≤ 5°C'],[('Hot holding','الحفظ الساخن'),'≥ 57°C'],[('Poultry, stuffed foods','الدواجن والمحشوات'),'74°C'],
  [('Minced meat','اللحم المفروم'),('68°C for 17 s','68°م لمدة 17 ثانية')],[('Fish and whole cuts of meat','السمك وقطع اللحم الكاملة'),('63°C for 15 s','63°م لمدة 15 ثانية')],
  [('Cooling','التبريد'),('57→21°C in 2 h; to 5°C within 6 h total','57←21°م خلال ساعتين وإلى 5°م خلال 6 ساعات إجمالًا')],[('Reheating for hot holding','إعادة التسخين'),('74°C for 15 s within 2 h','74°م لمدة 15 ثانية خلال ساعتين')]]),
 NOTE('Your national law or hotel standard prevails where it is stricter or different.','قانون بلدك أو معيار الفندق هو المرجع إذا كان أشد أو مختلفًا.'))

ch('flavour', 'Seasoning, flavour and texture development', 'التتبيل وبناء النكهة والقوام',
 TABLE([('Problem tasted','ما تتذوقه'),('Try first','جرب أولًا')], [
  [('Flat','باهت'),('A little salt, then acid','قليل ملح ثم حمض')],[('Too sharp','حامض زائد'),('Fat or a little sweetness','دهن أو قليل حلاوة')],[('Too sweet','حلو زائد'),('Acid or bitterness','حمض أو مرارة خفيفة')],
  [('Too salty','مالح زائد'),('Increase unsalted volume; do not rely on a potato','زد الكمية غير المملحة ولا تعتمد على البطاطس')],[('Heavy','ثقيل'),('Acid, herbs, a lighter component','حمض وأعشاب وعنصر أخف')]]),
 UL(('Season in stages and taste at serving temperature; reductions concentrate salt.','تبّل على مراحل وتذوق بحرارة التقديم، فالاختزال يركز الملح.'),('Build texture by contrast: creamy, crisp, tender, juicy.','ابنِ القوام بالتباين: كريمي ومقرمش وطري وعصيري.'),('Ingredient preparation: wash, dry, trim to purpose, bring to the right stage (soaked, marinated, tempered safely).','تجهيز المكونات: غسل وتجفيف وتشذيب حسب الغرض والوصول للمرحلة المناسبة (نقع أو تتبيل) بأمان.')))

ch('standardization', 'Recipe standardization', 'توحيد الوصفات',
 OL(('Write name, code, yield, portion and equipment.','اكتب الاسم والكود والعائد والحصة والمعدات.'),('Weigh every ingredient; state its specification and preparation.','زن كل مكون واذكر مواصفته وتجهيزه.'),('Cook it at least three times; record actual yield and time.','اطهُها ثلاث مرات على الأقل وسجل العائد والزمن الفعليين.'),('Add temperatures, control points, allergens, plating photo.','أضف الحرارة ونقاط الضبط والحساسية وصورة التقديم.'),('Approve, date, version and train.','اعتمدها وأرخها ورقم إصدارها ودرّب عليها.')),
 H('Scaling','التوسيع'), P('Factor = required portions × portion size ÷ original yield. Example: 40 × 250 ml = 10,000 ml; original 4,000 ml; factor 2.5. Re-check salt, spice, leavening, pan size, evaporation and cooling time.','المعامل = الحصص المطلوبة × حجم الحصة ÷ العائد الأصلي. مثال: 40 × 250 مل = 10,000 مل، والأصلي 4,000 مل، فالمعامل 2.5. وأعد فحص الملح والتوابل والرافع ومقاس الأواني والتبخير وزمن التبريد.'),
 P('A blank printable template is in <a href="glossary-documentation-assessment.html#forms">Section 18</a>.','يوجد نموذج فارغ قابل للطباعة في <a href="glossary-documentation-assessment.html#forms">القسم 18</a>.'))

def M(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate):
    return R(code,en,ar,cat,yld,portion,prep,cook,[I(*x) for x in ing],method,temp,tex,app,flav,al,mist,note,plate,unit='g',
             ccp=('Cool within FDA two-stage limits; reheat to 74°C.','برّد ضمن حدي المرحلتين وأعد التسخين إلى 74°م.'),
             store=('≤5°C, up to 2 days (kitchen recommendation).','5°م أو أقل حتى يومين (توصية مطبخية).'))
RECIPES = [
 M('FND-001','Roasted Seasonal Vegetables (dry heat)','خضار موسمية محمرة (حرارة جافة)',('Dry heat','حرارة جافة'),1000,125,20,35,
   [('Mixed firm vegetables, 2 cm','خضار صلبة مشكلة 2 سم',1400),('Olive oil','زيت زيتون',50,'ml'),('Salt','ملح',12),('Black pepper','فلفل أسود',3),('Thyme','زعتر',5)],
   [('Heat oven to 210°C.','سخن الفرن إلى 210°م.'),('Dry vegetables; toss with oil and seasoning.','جفف الخضار وقلبها بالزيت والتتبيلة.'),('Spread in one layer; roast, turning once.','افردها طبقة واحدة وحمرها مع تقليبها مرة.'),('Taste and adjust.','تذوق واضبط.')],
   ('Oven 210°C; hold ≥57°C.','الفرن 210°م والحفظ 57°م أو أعلى.'),('Tender with browned edges.','طرية بحواف محمرة.'),('Golden, not wet.','ذهبية غير مبتلة.'),('Sweet, savoury.','حلوة مالحة.'),('None by ingredient.','لا مسببات من المكونات.'),('Crowded trays steam instead of roast.','ازدحام الصينية يسبب التبخير بدل التحمير.'),('Group by cooking time.','صنفها حسب زمن النضج.'),('Warm dish, herbs on top.','طبق دافئ مع أعشاب.')),
 M('FND-002','Poached Chicken Breast (moist heat)','صدر دجاج مسلوق بهدوء (حرارة رطبة)',('Moist heat','حرارة رطبة'),600,150,10,25,
   [('Chicken breast','صدر دجاج',800),('Water or light stock','ماء أو مرق خفيف',2000,'ml'),('Salt','ملح',16),('Onion','بصل',100),('Bay and peppercorns','غار وفلفل حب',3)],
   [('Bring liquid with aromatics to a simmer, then lower to about 80°C.','أوصل السائل بمنكهاته للغليان الهادئ ثم اخفضه إلى نحو 80°م.'),('Add chicken; keep below a simmer.','أضف الدجاج دون غليان.'),('Cook until the thickest point reads 74°C.','اطهُه حتى يقرأ أسمك جزء 74°م.'),('Rest in a little liquid; serve or cool rapidly.','أرحه في قليل من السائل وقدمه أو برده سريعًا.')],
   ('Core ≥74°C.','القلب 74°م أو أعلى.'),('Juicy, tender.','عصيري طري.'),('Pale, intact.','فاتح متماسك.'),('Clean, gently aromatic.','نقي عطري خفيف.'),('Check stock label (celery).','تحقق من المرق (كرفس).'),('Boiling makes it stringy.','الغليان يجعله ليفيًا.'),('Probe every batch.','قس كل دفعة.'),('Sliced across the grain.','شرائح عكس الألياف.')),
 M('FND-003','Braised Beef (combination method)','لحم بقري مسبك (طريقة مركبة)',('Combination','مركبة'),1200,150,30,180,
   [('Beef chuck or shin, pieces','لحم موزة أو كتف قطع',2000),('Onion','بصل',300),('Carrot','جزر',200),('Tomato paste','معجون طماطم',60),('Brown stock','مرق بني',1500,'ml'),('Oil','زيت',60,'ml'),('Salt and spices','ملح وبهارات',25)],
   [('Dry and season the meat; sear in batches.','جفف اللحم وتبله وحمره على دفعات.'),('Colour vegetables and paste; deglaze with stock.','حمر الخضار والمعجون وفك الرواسب بالمرق.'),('Return meat; liquid to about two thirds.','أعد اللحم والسائل حتى ثلثي ارتفاعه.'),('Cover; cook at about 150°C until fork-tender.','غطِّ واطهُ نحو 150°م حتى يطرى بالشوكة.'),('Strain, degrease and reduce sauce.','صفِّ الصلصة وأزل الدهن واختزلها.')],
   ('Simmering liquid; tender beyond 63°C.','سائل هادئ الغليان، والطراوة أعلى من 63°م بكثير.'),('Fork-tender, coating sauce.','يتفكك بالشوكة وصلصة كاسية.'),('Deep brown.','بني غامق.'),('Rich, savoury.','غني مالح.'),('Celery only if in the stock.','الكرفس إن وجد بالمرق.'),('Crowded searing; boiling hard.','تحمير مزدحم أو غلي شديد.'),('Better after correct chilling.','أطيب بعد تبريد صحيح.'),('Sauce over, vegetable garnish.','صلصة فوقه وزينة خضار.')),
]
import content_fund_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('A brunoise is about:','البرونواز تقريبًا:'),[('3 mm cubes','مكعبات 3 مم'),('2 cm cubes','مكعبات 2 سم'),('Long ribbons','شرائط طويلة')],0,('The finest classical dice.','أدق المكعبات الكلاسيكية.')),
 (('Braising is:','التسبيك طريقة:'),[('Dry','جافة'),('Moist only','رطبة فقط'),('Combination','مركبة')],2,('Sear, then cook in liquid.','تحمير ثم طهي في سائل.')),
 (('4,000 ml recipe, need 10,000 ml. Factor:','وصفة 4,000 مل والمطلوب 10,000 مل، المعامل:'),[('0.4','0.4'),('2.5','2.5'),('6','6')],1,('10,000 ÷ 4,000.','10,000 ÷ 4,000.')),
 (('A flat soup: first try','شوربة باهتة: جرب أولًا'),[('Sugar','السكر'),('A little salt, then acid','قليل ملح ثم حمض'),('Flour','الدقيق')],1,('Then taste again.','ثم تذوق ثانية.')),
]
_DISTRACTOR = [('Thin ribbons','شرائط رقيقة'),('Radiant only','إشعاعية فقط'),('0.25','0.25'),('Boil it hard','اغلها بشدة')]

def _build_quiz():
    base = []
    for (q, opts, ans, why), d in zip(_OLD_QUIZ, _DISTRACTOR):
        base.append((q, opts[ans], [o for i, o in enumerate(opts) if i != ans] + [d], why))
    base += list(X.EXTRA_QUIZ)
    out = []
    for n, (q, correct, others, why) in enumerate(base):
        pos = (n * 3 + 1) % 4
        out.append((q, others[:pos] + [correct] + others[pos:], pos, why))
    return out

QUIZ = _build_quiz()
assert len(QUIZ) == 12 and all(len(o) == 4 for _, o, _, _ in QUIZ)

CHECKLIST = [('Writes and follows a station time plan','يكتب خطة زمنية للمحطة ويتبعها'),('Produces the standard cuts evenly','ينتج القطعيات بالتساوي'),('Chooses and controls a dry, moist or combination method','يختار طريقة جافة أو رطبة أو مركبة ويضبطها'),
             ('Probes and logs temperatures','يقيس الحرارة ويسجلها'),('Standardizes and scales a recipe','يوحد وصفة ويوسعها')]
REFS = [('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1'),
        ('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('U.S. FDA. <i>Food Code 2026</i>.','https://www.fda.gov/media/194741/download?attachment')]

REFS += X.EXTRA_REFS
