from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('flour', 'Flour types, wheat structure and gluten', 'أنواع الدقيق وتركيب القمح والجلوتين',
 P('A wheat kernel has <b>bran</b>, <b>germ</b> and <b>endosperm</b>. White flour is mainly endosperm; wholemeal keeps all three. When hydrated and worked, the proteins glutenin and gliadin form <b>gluten</b>, which gives elasticity and extensibility and holds gas.', 'تتكون حبة القمح من <b>النخالة</b> و<b>الجنين</b> و<b>السويداء</b>. الدقيق الأبيض معظمه سويداء، والكامل يحتفظ بالثلاثة. وعند ترطيب بروتيني الجلوتينين والجليادين وعجنهما يتكون <b>الجلوتين</b> الذي يمنح المرونة والمطاطية ويحتجز الغاز.'),
 TABLE([('Flour','الدقيق'),('Protein, approx.','البروتين تقريبًا'),('Use','الاستخدام')], [
  [('Cake','دقيق الكيك'),'7–9%',('Sponge, tender cakes','الإسفنج والكيك الطري')],[('Pastry','دقيق الحلواني'),'8–10%',('Shortcrust','العجائن القصيرة')],[('All-purpose','متعدد الاستخدام'),'10–12%',('General','عام')],[('Bread / strong','دقيق الخبز القوي'),'12–14%',('Bread, croissants','الخبز والكرواسون')],[('Wholemeal','الدقيق الكامل'),'11–15%',('Hearty breads; absorbs more','خبز غني ويمتص ماء أكثر')]]),
 P('Labels and grading systems differ (Egyptian extraction grades, Italian 00, French T55). Read the specification.', 'تختلف التسميات ونظم التصنيف (نسب الاستخلاص المصرية و00 الإيطالي وT55 الفرنسي)، فاقرأ المواصفة.'))

ch('percentages', 'Baker’s percentage, hydration and dough temperature', 'النسبة الخبازية والترطيب وحرارة العجين',
 P('In <b>baker’s percentage</b>, flour is 100% and every other ingredient is its weight ÷ flour weight × 100. <b>Hydration</b> is water ÷ flour: 1000 g flour with 700 g water is 70%. Flour in a preferment counts in the total.', 'في <b>النسبة الخبازية</b> يكون الدقيق 100% وكل مكون = وزنه ÷ وزن الدقيق × 100. و<b>الترطيب</b> = الماء ÷ الدقيق: 1000 جم دقيق مع 700 جم ماء = 70%. ويحسب دقيق العجينة المبدئية ضمن الإجمالي.'),
 P('<b>Water temperature</b> controls dough temperature. A common working rule for straight dough: water = (target dough × 3) − room − flour − friction. Example: (25 × 3) − 24 − 23 − 10 = 18°C. Measure your mixer’s friction factor.', '<b>حرارة الماء</b> تضبط حرارة العجين. قاعدة عملية للعجين المباشر: الماء = (الحرارة المستهدفة × 3) − الغرفة − الدقيق − الاحتكاك. مثال: (25 × 3) − 24 − 23 − 10 = 18°م. قس معامل احتكاك عجانك.'))

ch('fermentation', 'Yeast, preferments, sourdough and fermentation', 'الخميرة والعجائن المبدئية والعجين الحامض والتخمر',
 TABLE([('Leaven','الرافع'),('Description','الوصف')], [
  [('Fresh / instant yeast','خميرة طازجة / فورية'),('About 3 g fresh replaces 1 g instant','نحو 3 جم طازجة تعادل 1 جم فورية')],[('Poolish','بوليش'),('Equal flour and water with a little yeast; loose','دقيق وماء متساويان وقليل خميرة، رخو')],[('Biga','بيجا'),('Stiff preferment, about 50–60% water','عجينة مبدئية متماسكة بماء 50–60%')],[('Levain / sourdough','ليفان / العجين الحامض'),('Culture of wild yeast and lactic acid bacteria, fed regularly','مزرعة خمائر برية وبكتيريا حمض اللاكتيك تغذى بانتظام')]]),
 P('Fermentation produces carbon dioxide, alcohol and acids, building volume and flavour. Judge by volume, texture and the finger test, not the clock: under-proofed dough springs back fast; well proofed returns slowly and keeps a slight dent; over-proofed collapses.', 'ينتج التخمر ثاني أكسيد الكربون والكحول والأحماض فيبني الحجم والنكهة. احكم بالحجم والملمس واختبار الإصبع لا بالساعة: العجين الناقص يرتد سريعًا، والمناسب يعود ببطء ويبقى أثر خفيف، والزائد ينهار.'),
 NOTE('Fermented doughs contain traces of alcohol that largely evaporate in baking. Refer religious questions to your halal authority.', 'تحتوي العجائن المتخمرة على آثار كحول يتبخر معظمها بالخبز، وترجع المسائل الشرعية لجهة الحلال المعتمدة.'))

ch('process', 'Mixing, kneading, folding, shaping and scoring', 'الخلط والعجن والطي والتشكيل والتشريط',
 OL(('Weigh all ingredients.','زن جميع المكونات.'),('Mix flour and water; an optional autolyse rest of 20–60 minutes improves extensibility.','اخلط الدقيق والماء، وراحة «أوتوليز» اختيارية 20–60 دقيقة تحسن المطاطية.'),('Knead or fold until a thin membrane can be stretched.','اعجن أو اطوِ حتى يمكن مد غشاء رقيق.'),('Bulk ferment, folding if the dough is wet.','خمر أوليًا مع الطي للعجائن الرطبة.'),('Divide by weight, pre-shape, rest.','قسم بالوزن وشكل مبدئيًا وأرِح.'),('Shape with surface tension; proof.','شكل بشد السطح ثم خمر.'),('Score with a sharp blade just before baking to direct expansion.','شرط بشفرة حادة قبل الخبز مباشرة لتوجيه التمدد.')))

ch('baking', 'Baking: temperature, steam, crust and crumb', 'الخبز: الحرارة والبخار والقشرة واللب',
 P('In the oven, gas expands (oven spring), yeast dies, starch gelatinises and proteins set. <b>Steam</b> at the start keeps the surface flexible and gives a glossy crisp crust; release it for colour. Lean breads bake at about 220–250°C; enriched at 170–200°C. Lean loaves are usually done at a core of 93–99°C. Cool on a rack so the crumb sets.', 'في الفرن يتمدد الغاز (القفزة) وتموت الخميرة ويتهلم النشا وتتماسك البروتينات. <b>البخار</b> في البداية يبقي السطح مرنًا ويعطي قشرة لامعة مقرمشة ثم يصرف للتلوين. الخبز الخالي من الدسم يخبز عند 220–250°م تقريبًا والغني 170–200°م. وينضج الخبز البسيط غالبًا عند قلب 93–99°م. برده على شبكة ليستقر اللب.'))

ch('enriched-flat', 'Enriched doughs, flatbreads and artisan breads', 'العجائن الغنية والخبز المسطح والحرفي',
 UL(('<b>Enriched</b> (brioche, challah-style, sweet rolls): fat, sugar, egg or milk soften crumb and slow fermentation.','<b>الغنية</b> (البريوش والخبز الحلو): الدهن والسكر والبيض والحليب تطري اللب وتبطئ التخمر.'),('<b>Flatbreads:</b> Egyptian baladi and pita puff from very high heat; naan, lavash, focaccia vary in fat and hydration.','<b>المسطحة:</b> العيش البلدي والشامي ينتفخ بالحرارة العالية جدًا، ويختلف النان واللافاش والفوكاتشا في الدهن والترطيب.'),('<b>Artisan:</b> long fermentation, little yeast, hearth baking.','<b>الحرفية:</b> تخمر طويل وخميرة قليلة وخبز على الحجر.')),
 H('Safety and storage','السلامة والتخزين'),
 P('Declare gluten, milk, egg, sesame, nuts and soy. Control flour dust (respiratory sensitiser). Raw flour and dough are not ready to eat. Store bread covered at room temperature for the day; freeze for longer. Cream or meat fillings need refrigeration.', 'أعلن الجلوتين والحليب والبيض والسمسم والمكسرات والصويا. تحكم في غبار الدقيق (مهيج تنفسي). الدقيق والعجين النيئان لا يؤكلان. يحفظ الخبز مغطى بحرارة الغرفة ليومه ويجمد لمدة أطول، والحشوات الكريمية واللحمية تحفظ مبردة.'))

ch('troubleshooting', 'Quality standards and troubleshooting', 'معايير الجودة ومعالجة العيوب',
 TABLE([('Fault','العيب'),('Likely cause','السبب المرجح'),('Correction','التصحيح')], [
  [('Dense crumb','لب كثيف'),('Under-proofed, weak gluten, dead yeast','تخمر ناقص أو جلوتين ضعيف أو خميرة ميتة'),('Extend proof; check yeast; develop more','أطل التخمير وافحص الخميرة وطور العجين')],[('Collapsed','منهار'),('Over-proofed','تخمر زائد'),('Shorten; cooler proof','قصر المدة وبرد الجو')],[('Pale crust','قشرة باهتة'),('Low heat, over-fermented','حرارة منخفضة أو تخمر زائد'),('Raise heat; shorten ferment','ارفع الحرارة وقصر التخمر')],[('Burnt outside, raw inside','محترق خارجًا ونيء داخلًا'),('Too hot for size','حرارة عالية للحجم'),('Lower heat, longer','خفض الحرارة وأطل')],[('Side bursts','انفجار جانبي'),('Poor scoring, little steam','تشريط ضعيف أو بخار قليل'),('Score deeper; add steam','عمق التشريط وأضف بخارًا')]]))

BS = ('Day of baking at room temperature; freeze for longer.','يوم الخبز بحرارة الغرفة ويجمد لأطول.')
BC = ('Bake through; cool on racks protected from contamination.','اخبز تمامًا وبرد على شبكة محمية من التلوث.')
def B(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate,store=BS):
    return R(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate,unit='g',ccp=BC,store=store)
RECIPES = [
 B('BKY-001','Lean Crusty Bread (poolish)','خبز مقرمش بالبوليش',('Lean bread','خبز بسيط'),1500,500,60,35,[I('Flour for poolish','دقيق البوليش',300),I('Water for poolish','ماء البوليش',300,'ml'),I('Instant yeast for poolish','خميرة البوليش',1),I('Flour, final dough','دقيق العجينة النهائية',700),I('Water, final dough','ماء العجينة النهائية',400,'ml'),I('Salt','ملح',20),I('Instant yeast, final','خميرة العجينة',4)],
  [('Mix poolish; ferment 10–14 h at cool room temperature.','اخلط البوليش وخمره 10–14 ساعة بجو معتدل البرودة.'),('Add remaining ingredients; mix and develop to 24–26°C.','أضف الباقي واعجن حتى 24–26°م.'),('Bulk 90 minutes with two folds.','خمر 90 دقيقة مع طيتين.'),('Divide into 3, shape, proof 45–60 minutes.','قسم 3 وشكل وخمر 45–60 دقيقة.'),('Score; bake with steam at 240°C 10 minutes, then 220°C about 20–25 minutes.','شرط واخبز ببخار 240°م 10 دقائق ثم 220°م نحو 20–25 دقيقة.')],('240 then 220°C','240 ثم 220°م'),('Crisp crust, open crumb','قشرة مقرمشة ولب مفتوح'),('Deep golden','ذهبي غامق'),('Wheaty, mild tang','قمحي بحموضة خفيفة'),('Gluten','الجلوتين'),('Cutting hot; no steam.','التقطيع ساخنًا أو دون بخار.'),('About 70% hydration. Yield is after bake loss, approximate.','ترطيب نحو 70% والعائد تقريبي بعد فقد الخبز.'),('3 loaves of about 500 g.','3 أرغفة نحو 500 جم.')),
 B('BKY-002','Egyptian Baladi Bread','العيش البلدي المصري',('Flatbread','خبز مسطح'),1280,105,30,8,[I('Wholemeal or baladi flour','دقيق بلدي أو أسمر',800),I('Bran for dusting','ردة للرش',60),I('Water','ماء',600,'ml'),I('Instant yeast','خميرة فورية',8),I('Salt','ملح',14)],
  [('Mix a soft sticky dough.','اعجن عجينة طرية لزجة.'),('Ferment about 45 minutes.','خمر نحو 45 دقيقة.'),('Divide into 12; place on bran and rest 20 minutes.','قسم 12 على الردة وأرِح 20 دقيقة.'),('Flatten to 15 cm discs.','افرد أقراصًا 15 سم.'),('Bake on a preheated stone at the highest oven setting until puffed, 2–4 minutes.','اخبز على حجر محمى بأعلى حرارة حتى ينتفخ 2–4 دقائق.')],('270°C or higher','270°م أو أعلى'),('Soft with pocket','طري بجيب'),('Spotted brown','منقط بالبني'),('Wholewheat','قمح كامل'),('Gluten','الجلوتين'),('Cool oven: no puff.','فرن غير ساخن فلا ينتفخ.'),('Traditional ovens are far hotter. Dough weighs 1,422 g before baking (about 75% hydration; the bran for dusting is not counted). Yield assumes roughly 10% bake loss, an estimate: weigh a real batch and correct it.','الأفران البلدية أسخن بكثير. وزن العجين 1,422 جم قبل الخبز (ترطيب نحو 75% ولا تُحسب ردة الرش). العائد يفترض فاقد خبز نحو 10% وهو تقدير: زن دفعة فعلية وصحّحه.'),('One round per person.','رغيف للفرد.')),
 B('BKY-003','Brioche','بريوش',('Enriched','عجين غني'),1000,50,45,18,[I('Strong flour','دقيق قوي',500),I('Eggs','بيض',275),I('Sugar','سكر',60),I('Salt','ملح',10),I('Instant yeast','خميرة فورية',8),I('Butter, soft','زبدة طرية',250),I('Milk','حليب',30,'ml')],
  [('Mix all but butter until well developed.','اعجن الكل عدا الزبدة حتى التطور.'),('Add butter gradually until smooth and elastic.','أضف الزبدة تدريجيًا حتى النعومة والمطاطية.'),('Ferment 1 h, then chill overnight.','خمر ساعة ثم برد ليلة.'),('Shape 20 pieces cold; proof at about 26°C until doubled.','شكل 20 قطعة باردة وخمر عند نحو 26°م حتى التضاعف.'),('Egg wash; bake 180°C 15–18 minutes.','ادهن بالبيض واخبز 180°م 15–18 دقيقة.')],('180°C','180°م'),('Tender, feathery','طري ريشي'),('Glossy mahogany','بني لامع'),('Buttery, sweet','زبدي حلو'),('Gluten, egg, milk','الجلوتين والبيض والحليب'),('Warm dough melting butter.','عجين دافئ يذيب الزبدة.'),('Proof below butter melting point.','التخمير دون حرارة ذوبان الزبدة.'),('One 50 g bun.','قطعة 50 جم.')),
]
import content_bakery_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('1000 g flour, 650 g water. Hydration?','1000 جم دقيق و650 جم ماء. الترطيب؟'),[('35%','35%'),('65%','65%'),('154%','154%')],1,('Water ÷ flour.','الماء ÷ الدقيق.')),
 (('A poolish is:','البوليش هو:'),[('A stiff dough','عجينة متماسكة'),('A loose equal flour-water preferment','عجينة مبدئية رخوة متساوية'),('A glaze','دهان')],1,('Biga is the stiff one.','البيجا هي المتماسكة.')),
 (('Steam at the start of baking:','البخار في بداية الخبز:'),[('Lets the loaf expand and gloss','يسمح بالتمدد واللمعان'),('Stops all browning permanently','يمنع التلوين نهائيًا'),('Kills gluten','يقتل الجلوتين')],0,('Release it later for colour.','يصرف لاحقًا للتلوين.')),
 (('Over-proofed dough tends to:','العجين زائد التخمر:'),[('Spring higher','يقفز أكثر'),('Collapse','ينهار'),('Stay unchanged','لا يتغير')],1,('Gas structure is exhausted.','استُنفدت البنية.')),
]
_DISTRACTOR = [('200%','200%'),('A fruit glaze','دهان فواكه'),('Raises crust gloss only','يرفع لمعان القشرة فقط'),('Rise more','ترتفع أكثر')]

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

CHECKLIST = [('Calculates baker’s percentages','يحسب النسب الخبازية'),('Judges gluten development and proof','يقيم تطور العجين والتخمير'),('Shapes and scores consistently','يشكل ويشرط بثبات'),('Records dough temperature and bake','يسجل حرارة العجين والخبز')]
REFS = [('Hamelman, J. <i>Bread: A Baker’s Book of Techniques and Recipes</i>. Wiley.',None),('Gisslen, W. <i>Professional Baking</i>. Wiley.',None),('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None)]

REFS += X.EXTRA_REFS
