"""Phase P5 expansion of Section 01 (Cooking Fundamentals): the hand-written home page lessons
(index.html, 8 lessons x EN/AR, applied by tools/integrate_fundamentals.py) and the generated
cooking-fundamentals-advanced.html. Existing text is kept; blocks are added.
Verified in FDA Food Code 2026: 3-401.11 (63C/15 s, 68C/17 s, 74C), 3-403.11, 3-501.14, 3-501.16,
3-501.17, 3-302.13. Culinary temperature ranges are labelled as typical practice, not regulation."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from content_safety_ext import objectives, mistakes, advice

def li(items, i):
    return ''.join('<li>' + x[i] + '</li>' for x in items)

def block(objs, body, miss, rec):
    out = []
    for i, (lo, lm, lr) in enumerate((('Learning objectives', 'Common mistakes', 'Professional recommendation'),
                                      ('أهداف التعلم', 'الأخطاء الشائعة', 'توصية مهنية'))):
        s = f'<h4>{lo}</h4><ul>{li(objs, i)}</ul>'
        s += ''.join(b[i] for b in body)
        s += f'<h4>{lm}</h4><ul>{li(miss, i)}</ul>'
        s += f'<p><b>{lr}:</b> {rec[i]}</p>'
        out.append(s)
    return tuple(out)

def tbl(head, rows):
    res = []
    for i in (0, 1):
        h = ''.join(f'<th>{c[i]}</th>' for c in head)
        r = ''.join('<tr>' + ''.join(f'<td>{c[i]}</td>' for c in row) + '</tr>' for row in rows)
        res.append(f'<table><tr>{h}</tr>{r}</table>')
    return tuple(res)

def sec(title, en, ar):
    return (f'<h4>{title[0]}</h4>{en}', f'<h4>{title[1]}</h4>{ar}')

ORIG = {}

ORIG[1] = block(
    [('Set up a station with a written prep list and par levels.', 'تجهيز محطة بقائمة تحضير مكتوبة ومستويات مخزون مرجعية.'),
     ('Label, date and rotate stock using first in, first out (FIFO).', 'وسم المخزون وتأريخه وتدويره بنظام الوارد أولًا يصرف أولًا (FIFO).'),
     ('Run a clean-as-you-go workflow.', 'العمل بنظام التنظيف أثناء العمل.')],
    [sec(('Practical application: opening checklist', 'تطبيق عملي: قائمة الافتتاح'),
         '<ol><li>Wash hands; uniform and hair covered.</li><li>Sanitise the work surface; set boards by colour.</li><li>Read the prep list; check par levels and what is short.</li><li>Fetch ingredients from the cold room in one trip; keep them chilled until needed.</li><li>Label every container with name, date and use-by; prepared ready-to-eat items held over 24 hours at 5°C or below are dated with the preparation day as Day 1 and kept no more than 7 days (FDA Food Code §3-501.17).</li><li>Place a sanitiser cloth and a waste container within reach.</li></ol>',
         '<ol><li>اغسل يديك؛ الزي نظيف والشعر مغطى.</li><li>طهّر سطح العمل وجهّز الألواح حسب اللون.</li><li>اقرأ قائمة التحضير وافحص مستويات المخزون والنواقص.</li><li>أحضر المكونات من غرفة التبريد دفعة واحدة وأبقها باردة حتى الحاجة.</li><li>وسِم كل وعاء بالاسم والتاريخ وآخر استخدام؛ والجاهز للأكل المحفوظ أكثر من 24 ساعة عند 5°م أو أقل يُؤرَّخ بيوم التحضير اليوم الأول ولا يتجاوز 7 أيام (قانون FDA البند 3-501.17).</li><li>ضع قطعة مسح مطهّرة وحاوية نفايات في متناول اليد.</li></ol>')],
    [('Starting service without a written prep list.', 'بدء الخدمة بلا قائمة تحضير مكتوبة.'), ('Unlabelled containers.', 'أوعية بلا ملصقات.'), ('Storing new stock in front of old stock.', 'وضع المخزون الجديد أمام القديم.')],
    ('Write the prep list the night before from the forecast, and tick items off as they are finished; a list not used is a decoration.', 'اكتب قائمة التحضير في الليلة السابقة من التوقعات وضع علامة عند إنجاز كل بند؛ فالقائمة غير المستخدمة زينة.'))

ORIG[2] = block(
    [('Explain conduction, convection and radiation.', 'شرح التوصيل والحمل والإشعاع.'),
     ('Classify cooking methods as dry, moist or combination and choose one for a given ingredient.', 'تصنيف طرق الطهي إلى جافة ورطبة ومركبة واختيار طريقة لمكوّن معيّن.'),
     ('Work safely with hot oil, steam and open flame.', 'العمل بأمان مع الزيت الساخن والبخار واللهب.')],
    [tbl([('Method', 'الطريقة'), ('Typical liquid temperature (culinary practice)', 'حرارة السائل المعتادة (ممارسة طهوية)'), ('Use', 'الاستخدام')],
         [[('Poaching', 'السلق الهادئ (بوشيه)'), ('About 70–80°C', 'نحو 70–80°م'), ('Eggs, delicate fish', 'البيض والسمك الرقيق')],
          [('Simmering', 'الغلي الهادئ'), ('About 85–95°C', 'نحو 85–95°م'), ('Stocks, stews, soups', 'المرق واليخني والشوربات')],
          [('Boiling', 'الغليان'), ('100°C at sea level; lower at altitude', '100°م عند مستوى البحر وأقل في المرتفعات'), ('Pasta, vegetables', 'المعكرونة والخضار')],
          [('Deep-frying', 'القلي العميق'), ('Commonly 160–190°C; never above the oil’s smoke point', 'عادة 160–190°م؛ ولا يتجاوز نقطة تدخين الزيت'), ('Crisp coatings, potatoes', 'قشور مقرمشة والبطاطس')]])] ,
    [('Boiling when a simmer is needed, toughening proteins.', 'الغليان حيث يلزم غلي هادئ فتقسو البروتينات.'), ('Putting wet food into hot oil: it spits and splashes.', 'وضع طعام مبلل في زيت ساخن فيتطاير.'), ('Throwing water on an oil fire.', 'صب الماء على حريق زيت.')],
    ('Choose the method from the ingredient: tender cuts for fast dry heat, tough cuts for slow moist heat; the ranges above are typical practice and need adjusting for your equipment.', 'اختر الطريقة من المكوّن: القطع الطرية للحرارة الجافة السريعة والقاسية للحرارة الرطبة البطيئة؛ والنطاقات أعلاه ممارسة معتادة وتُعدَّل بحسب معداتك.'))

ORIG[3] = block(
    [('Hone and sharpen a knife and know the difference.', 'سنّ السكين وتشحيذها ومعرفة الفرق.'),
     ('Score a cut test for consistency, yield and time.', 'تقييم اختبار التقطيع بالاتساق والعائد والزمن.'),
     ('Prevent cuts and cross-contamination at the board.', 'منع الجروح والتلوث المتبادل عند اللوح.')],
    [sec(('Honing, sharpening and first aid', 'التسوية والسنّ والإسعاف'),
         '<p>Honing realigns a slightly bent edge; sharpening removes metal to form a new edge. Hone often, sharpen when honing no longer restores the edge. If a cut happens: stop, wash, apply pressure and a waterproof dressing, wear a blue or brightly coloured glove, and report it; seek medical help for a deep cut.</p>',
         '<p>التسوية تعيد استقامة حد منحنٍ قليلًا؛ والسنّ يزيل معدنًا لتكوين حد جديد. سوِّ كثيرًا واسنّ حين لا تعيد التسوية الحد. عند الجرح: توقف واغسل واضغط وضع ضمادة مقاومة للماء وقفازًا ملونًا زاهيًا وأبلغ؛ واطلب مساعدة طبية للجرح العميق.</p>'),
     sec(('Cut test scoring', 'تقييم اختبار التقطيع'),
         '<p>Score uniform size (1–5), yield (usable weight ÷ purchase weight × 100) and time. Example: 1.0 kg carrots give 0.75 kg usable, a yield of 75%.</p>',
         '<p>قيّم تساوي الحجم (1–5) والعائد (الوزن الصالح ÷ وزن الشراء × 100) والزمن. مثال: 1.0 كجم جزر أعطى 0.75 كجم صالحًا فالعائد 75%.</p>')],
    [('A dull knife slipping off the surface.', 'سكين غير حادة تنزلق عن السطح.'), ('Catching a falling knife.', 'محاولة التقاط سكين ساقطة.'), ('Using one board for raw and ready-to-eat food.', 'استخدام لوح واحد للنيئ والجاهز للأكل.')],
    ('Time every cut test and record it; speed with accuracy is what separates a commis from a chef de partie.', 'احسب زمن كل اختبار تقطيع وسجّله؛ فالسرعة مع الدقة تفرّق الكوميه عن شيف الجزء.'))

ORIG[4] = block(
    [('Taste systematically and adjust one variable at a time.', 'التذوق المنهجي وتعديل متغير واحد في كل مرة.'),
     ('Correct an over-salted, flat, sharp or sweet dish.', 'تصحيح طبق مالح أو باهت أو حاد أو حلو.'),
     ('Declare allergens in seasonings and blends.', 'الإعلان عن مسببات الحساسية في التوابل والخلطات.')],
    [tbl([('Problem', 'المشكلة'), ('First correction', 'أول تصحيح')],
         [[('Flat', 'باهت'), ('A little salt, then taste; then a few drops of acid', 'قليل من الملح ثم تذوق ثم بضع قطرات حمض')],
          [('Too salty', 'مالح'), ('Dilute with unsalted base; add fat or sweetness only to soften', 'خفّف بقاعدة غير مملحة؛ وأضف دهنًا أو حلاوة للتلطيف فقط')],
          [('Too acidic', 'حامض'), ('Add fat or a pinch of sugar; balance, do not mask', 'أضف دهنًا أو رشة سكر؛ وازن ولا تُخفِ')],
          [('Too sweet', 'حلو'), ('Add acid or salt in small steps', 'أضف حمضًا أو ملحًا بخطوات صغيرة')],
          [('Bitter', 'مر'), ('Salt, fat or a little sweetness; check for burnt elements', 'ملح أو دهن أو قليل حلاوة؛ وافحص المحروق')]]),
     sec(('Allergens in seasoning', 'مسببات الحساسية في التوابل'),
         '<p>Spice blends, stock cubes, soy sauce, mustard, curry pastes and tahini-based mixes can contain wheat, soy, celery, mustard, sesame, nuts, milk or fish. Read every label at each delivery; formulations change.</p>',
         '<p>قد تحتوي خلطات التوابل ومكعبات المرق وصلصة الصويا والخردل ومعاجين الكاري والخلطات الطحينية على قمح وصويا وكرفس وخردل وسمسم ومكسرات وحليب وسمك. اقرأ كل ملصق عند كل توريد؛ فالتركيبات تتغير.</p>')],
    [('Salting only at the end, or only at the beginning.', 'التمليح في النهاية فقط أو في البداية فقط.'), ('Tasting from the same spoon twice.', 'التذوق بالملعقة نفسها مرتين.'), ('Adjusting several things at once.', 'تعديل عدة أشياء دفعة واحدة.')],
    ('Use a clean tasting spoon each time, and write the final correction on the recipe so the next cook starts from it.', 'استخدم ملعقة تذوق نظيفة كل مرة، واكتب التصحيح النهائي على الوصفة ليبدأ منه الطباخ التالي.'))

ORIG[5] = block(
    [('Distinguish Maillard browning from caramelisation.', 'التمييز بين تحمير ميلارد والكرملة.'),
     ('Control surface moisture, pan heat and crowding to brown well.', 'ضبط رطوبة السطح وحرارة المقلاة والازدحام للحصول على تحمير جيد.'),
     ('Limit acrylamide in browned starchy foods.', 'الحد من الأكريلاميد في الأغذية النشوية المحمّرة.')],
    [sec(('Practical application: a good sear', 'تطبيق عملي: تشويح جيد'),
         '<ol><li>Pat the surface dry; wet surfaces steam instead of brown.</li><li>Heat the pan until a drop of oil shimmers.</li><li>Place the food away from you; do not crowd.</li><li>Leave it until it releases naturally.</li><li>Deglaze the fond with liquid for sauces.</li></ol>',
         '<ol><li>جفف السطح؛ فالأسطح المبللة تتبخر ولا تتحمر.</li><li>سخّن المقلاة حتى يلمع الزيت.</li><li>ضع الطعام بعيدًا عنك ولا تزاحم.</li><li>اتركه حتى ينفصل طبيعيًا.</li><li>أذب الفوند بسائل للصلصات.</li></ol>'),
     sec(('Acrylamide', 'الأكريلاميد'),
         '<p>Acrylamide can form when starchy foods such as potatoes and bread are fried, roasted or baked at high temperature. Aim for a golden rather than dark brown colour, and avoid over-browning chips, toast and roast potatoes.</p>',
         '<p>قد يتكون الأكريلاميد عند قلي أو تحميص أو خبز أغذية نشوية كالبطاطس والخبز على حرارة عالية. استهدف لونًا ذهبيًا لا بنيًا داكنًا، وتجنب الإفراط في تحمير الشيبس والتوست والبطاطس المحمرة.</p>')],
    [('Crowding the pan.', 'ازدحام المقلاة.'), ('Starting with a cold pan.', 'البدء بمقلاة باردة.'), ('Moving the food too soon, tearing the crust.', 'تحريك الطعام مبكرًا فتتمزق القشرة.')],
    ('Brown in batches; time lost browning is cheaper than a pale dish.', 'حمّر على دفعات؛ فالوقت المبذول في التحمير أرخص من طبق باهت.'))

ORIG[6] = block(
    [('Make a clear stock by simmering, skimming and straining.', 'تحضير مرق صافٍ بالغلي الهادئ وإزالة الرغوة والتصفية.'),
     ('Cool and store stock within FDA limits.', 'تبريد المرق وتخزينه ضمن حدود FDA.'),
     ('Declare allergens present in stocks.', 'الإعلان عن مسببات الحساسية في المرق.')],
    [sec(('Cooling a stock safely (FDA Food Code §3-501.14)', 'تبريد المرق بأمان'),
         '<p>Cool from 57°C to 21°C within 2 hours, then to 5°C within 4 more hours (6 hours in total). Use shallow pans, an ice bath or a cooling paddle, and stir. Log time and temperature at the start, at 2 hours and at the end. Label with name, date and time.</p>',
         '<p>برّد من 57°م إلى 21°م خلال ساعتين ثم إلى 5°م خلال 4 ساعات أخرى (6 ساعات إجمالًا). استخدم أواني ضحلة وحمام ثلج أو مجدافًا مبردًا وقلّب. سجّل الزمن والحرارة عند البداية وعند ساعتين وعند النهاية. وسِم بالاسم والتاريخ والوقت.</p>'),
     sec(('Allergens', 'مسببات الحساسية'),
         '<p>Stocks may carry celery, fish, shellfish, wheat, milk or soy. Declare them and keep fish and shellfish stocks apart.</p>',
         '<p>قد تحمل المرق كرفسًا وسمكًا وقشريات وقمحًا وحليبًا وصويا. أعلن عنها وافصل مرق السمك والقشريات.</p>')],
    [('Boiling a stock hard so it turns cloudy.', 'غلي المرق بشدة فيتعكر.'), ('Cooling a full pot in the cold room.', 'تبريد قدر ممتلئ في غرفة التبريد.'), ('Salting a stock that will be reduced.', 'تمليح مرق سيُختزل.')],
    ('Start bones in cold water, bring to a bare simmer, skim early; leave stock unsalted so it can be seasoned later.', 'ابدأ بالعظام في ماء بارد وأوصل إلى غلي هادئ جدًا واغرف الرغوة مبكرًا؛ واترك المرق بلا ملح ليُتبَّل لاحقًا.'))

ORIG[7] = block(
    [('Explain protein coagulation, starch gelatinisation and dairy curdling.', 'شرح تخثر البروتين وتهلم النشا وتجبن الألبان.'),
     ('Handle eggs safely, including pasteurised egg for raw-egg dishes.', 'التعامل مع البيض بأمان ومنه البيض المبستر للأطباق النيئة.')],
    [sec(('Egg safety (FDA Food Code §3-401.11, §3-302.13)', 'سلامة البيض'),
         '<p>Eggs cooked to order for immediate service may be served as requested under the code; otherwise cook them to 63°C for 15 seconds. Use pasteurised eggs or egg products in raw-egg preparations such as mayonnaise, hollandaise, Caesar dressing and meringue. Keep eggs refrigerated; wash hands after handling.</p>',
         '<p>يجوز تقديم البيض المطهو حسب الطلب للتقديم الفوري كما يطلب الضيف بحسب القانون؛ وفي غير ذلك اطهُه إلى 63°م لمدة 15 ثانية. واستخدم بيضًا مبسترًا أو منتجات بيض في الأطعمة النيئة مثل المايونيز والهولنديز وتتبيلة سيزر والميرينج. احفظ البيض مبردًا واغسل يديك بعد التعامل معه.</p>'),
     sec(('Allergens', 'مسببات الحساسية'),
         '<p>Egg, milk and wheat are among the main allergens: bind, glaze and thicken with care and declare them.</p>',
         '<p>البيض والحليب والقمح من المسببات الرئيسية: اربط وزجّج وثخّن بحذر وأعلن عنها.</p>')],
    [('Boiling a liaison or custard so the yolk scrambles.', 'غلي ليزون أو كاسترد فيتخثر الصفار.'), ('Adding acid to hot milk too fast so it curdles.', 'إضافة الحمض إلى حليب ساخن بسرعة فيتجبن.'), ('Adding starch directly to hot liquid.', 'إضافة النشا مباشرة لسائل ساخن.')],
    ('Temper egg mixtures by adding hot liquid slowly to them; and stir the custard continuously over gentle heat.', 'عدّل حرارة خليط البيض بإضافة السائل الساخن إليه ببطء؛ وقلّب الكاسترد باستمرار على حرارة لطيفة.'))

ORIG[8] = block(
    [('State the FDA minimum internal temperatures by food type.', 'ذكر الحدود الدنيا لحرارة القلب في FDA حسب نوع الطعام.'),
     ('Calibrate and use a probe correctly.', 'معايرة المسبار واستخدامه استخدامًا صحيحًا.'),
     ('Keep hot food hot and cold food cold during service.', 'إبقاء الساخن ساخنًا والبارد باردًا أثناء الخدمة.')],
    [tbl([('Food', 'الغذاء'), ('Minimum internal temperature (FDA Food Code §3-401.11)', 'الحد الأدنى لحرارة القلب (البند 3-401.11)')],
         [[('Poultry, stuffed foods, reheated leftovers (§3-403.11)', 'الدواجن والأغذية المحشوة والمتبقي المعاد تسخينه'), ('74°C', '74°م')],
          [('Minced or non-intact meat and fish', 'اللحم والسمك المفروم أو غير السليم'), ('68°C for 17 s', '68°م لمدة 17 ثانية')],
          [('Intact meat, fish, eggs for service', 'اللحم السليم والسمك والبيض للتقديم'), ('63°C for 15 s', '63°م لمدة 15 ثانية')],
          [('Hot holding (§3-501.16)', 'الحفظ الساخن'), ('57°C or above', '57°م أو أكثر')],
          [('Cold holding', 'الحفظ البارد'), ('5°C or below', '5°م أو أقل')]]),
     sec(('Probe calibration', 'معايرة المسبار'),
         '<p>Ice-point check: fill a container with crushed ice and a little water, stir, immerse the probe tip for about 30 seconds without touching the sides; it should read 0°C. Adjust or replace if it does not. Check at the start of each shift and after a drop.</p>',
         '<p>فحص نقطة الثلج: املأ وعاءً بثلج مجروش وقليل من الماء وقلّب وغمر طرف المسبار نحو 30 ثانية دون ملامسة الجوانب؛ يجب أن يقرأ 0°م. اضبطه أو استبدله إن لم يفعل. افحصه عند بداية كل وردية وبعد أي سقوط.</p>')],
    [('Probing the pan, not the food.', 'قياس الوعاء لا الطعام.'), ('Not cleaning the probe between foods.', 'عدم تنظيف المسبار بين الأطعمة.'), ('Trusting colour alone for doneness.', 'الاعتماد على اللون وحده للنضج.')],
    ('Keep culinary doneness (what the guest wants) and the legal minimum (what the code allows) separate on the recipe card.', 'افصل في بطاقة الوصفة بين النضج الطهوي (ما يريده الضيف) والحد القانوني الأدنى (ما يسمح به القانون).'))

# ======================================================= generated page cooking-fundamentals-advanced
OBJ, EXT = {}, {}
OBJ['terminology'] = objectives(('Use professional kitchen terms correctly in both languages.', 'استخدام مصطلحات المطبخ المهنية صحيحًا بالعربية والإنجليزية.'), ('Describe brigade roles from commis to executive chef.', 'وصف أدوار الجوقة من الكوميه إلى الشيف التنفيذي.'))
EXT['terminology'] = (mistakes(('Using slang that colleagues from other kitchens do not understand.', 'استخدام ألفاظ عامية لا يفهمها زملاء من مطابخ أخرى.'), ('Calling out orders without repeating them back.', 'نداء الطلبات دون تكرارها للتأكيد.')) +
    advice('require every cook to repeat an order back; it removes most call errors at no cost.', 'اشترط على كل طباخ تكرار الطلب؛ فهذا يزيل معظم أخطاء النداء بلا تكلفة.'))
OBJ['mise-time'] = objectives(('Plan a shift backwards from service time.', 'تخطيط الوردية عكسيًا من وقت الخدمة.'), ('Sequence tasks by longest lead time.', 'ترتيب المهام حسب أطول زمن إنجاز.'))
EXT['mise-time'] = (mistakes(('Starting quick jobs first and leaving long ones late.', 'البدء بالمهام السريعة وتأخير الطويلة.'), ('No time buffer before service.', 'غياب هامش زمني قبل الخدمة.')) +
    advice('list each task with its duration and work back from the first order time.', 'اكتب كل مهمة بمدتها وأرجع عكسيًا من وقت أول طلب.'))
OBJ['cuts'] = objectives(('Produce classical cuts to size.', 'إنتاج التقطيعات الكلاسيكية بالقياس.'), ('Keep records of yield and trim.', 'حفظ سجلات العائد والقصاصات.'))
EXT['cuts'] = (mistakes(('Inconsistent sizes that cook unevenly.', 'أحجام غير متساوية تنضج بصورة غير متساوية.'), ('Wasting trim that could go into stock where policy allows.', 'إهدار قصاصات يمكن استخدامها في المرق حيث تسمح السياسة.')) +
    advice('measure a sample cut against a ruler at the start of every shift.', 'قس عينة من التقطيع بمسطرة عند بداية كل وردية.'))
OBJ['methods'] = objectives(('Explain conduction, convection and radiation.', 'شرح التوصيل والحمل والإشعاع.'), ('Match method to ingredient.', 'مطابقة الطريقة بالمكوّن.'))
EXT['methods'] = (P('Typical culinary ranges (not regulatory limits): poaching about 70–80°C, simmering about 85–95°C, boiling 100°C at sea level, deep-frying commonly 160–190°C below the oil’s smoke point.',
                    'نطاقات طهوية معتادة (وليست حدودًا تنظيمية): السلق الهادئ نحو 70–80°م، والغلي الهادئ نحو 85–95°م، والغليان 100°م عند مستوى البحر، والقلي العميق عادة 160–190°م دون نقطة تدخين الزيت.') +
    mistakes(('Putting wet food in hot oil.', 'وضع طعام مبلل في زيت ساخن.'), ('Choosing fast heat for tough cuts.', 'اختيار حرارة سريعة لقطع قاسية.')) +
    advice('fit a thermometer to every fryer and record the oil temperature at the start of service.', 'ركّب ميزان حرارة في كل قلاية وسجّل حرارة الزيت عند بداية الخدمة.'))
OBJ['temperature'] = objectives(('Apply FDA limits for cooking, cooling, reheating and holding.', 'تطبيق حدود FDA للطهي والتبريد وإعادة التسخين والحفظ.'), ('Calibrate a probe by the ice-point method.', 'معايرة المسبار بطريقة نقطة الثلج.'))
EXT['temperature'] = (P('FDA Food Code 2026: hold hot at 57°C or above and cold at 5°C or below; cook poultry to 74°C, minced meat to 68°C for 17 s, intact meat and fish to 63°C for 15 s; cool from 57°C to 21°C in 2 h and to 5°C within 6 h in total; reheat to 74°C for 15 s within 2 h.',
                        'قانون FDA 2026: احفظ الساخن عند 57°م أو أكثر والبارد عند 5°م أو أقل؛ اطهُ الدواجن إلى 74°م والمفروم إلى 68°م لمدة 17 ثانية والسليم والسمك إلى 63°م لمدة 15 ثانية؛ برّد من 57°م إلى 21°م في ساعتين وإلى 5°م خلال 6 ساعات إجمالًا؛ وأعد التسخين إلى 74°م لمدة 15 ثانية خلال ساعتين.') +
    mistakes(('Measuring the container rather than the food.', 'قياس الوعاء لا الطعام.'), ('Using an uncalibrated probe.', 'استخدام مسبار غير معاير.')) +
    advice('post the limits at the pass and tie each to a named log.', 'علّق الحدود عند منفذ الخدمة واربط كل حد بسجل مسمّى.'))
OBJ['flavour'] = objectives(('Build flavour in layers and taste systematically.', 'بناء النكهة على طبقات والتذوق المنهجي.'), ('Correct common seasoning faults.', 'تصحيح عيوب التتبيل الشائعة.'))
EXT['flavour'] = (mistakes(('Salting only at the end.', 'التمليح في النهاية فقط.'), ('Adjusting several variables at once.', 'تعديل عدة متغيرات دفعة واحدة.')) +
    advice('taste with a clean spoon, adjust one variable, and write the correction on the recipe.', 'تذوق بملعقة نظيفة وعدّل متغيرًا واحدًا واكتب التصحيح على الوصفة.'))
OBJ['standardization'] = objectives(('Convert and scale recipes by a factor.', 'تحويل الوصفات وتوسيعها بمعامل.'), ('Calculate yield percentage.', 'حساب نسبة العائد.'))
EXT['standardization'] = (P('Yield % = edible portion weight ÷ as-purchased weight × 100. Example: 4.0 kg as purchased gives 3.0 kg edible, a yield of 75%. Scaling factor = required yield ÷ recipe yield (for example 10,000 ÷ 4,000 = 2.5). Taste and adjust seasoning, because spices and salt do not always scale linearly.',
                           'العائد % = وزن الجزء الصالح ÷ وزن الشراء × 100. مثال: 4.0 كجم شراء أعطت 3.0 كجم صالحة فالعائد 75%. ومعامل التوسيع = العائد المطلوب ÷ عائد الوصفة (مثلًا 10,000 ÷ 4,000 = 2.5). تذوّق وعدّل التتبيل لأن التوابل والملح لا تتوسع دائمًا خطيًا.') +
    mistakes(('Scaling spice and salt linearly without tasting.', 'توسيع التوابل والملح خطيًا دون تذوق.'), ('Mixing units, for example grams with millilitres.', 'خلط الوحدات مثل الجرام مع المللتر.')) +
    advice('write every standard recipe in weights and keep a version number and date.', 'اكتب كل وصفة قياسية بالأوزان مع رقم إصدار وتاريخ.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('temperature',
  H('Cooking temperatures in full (FDA Food Code 2026 §3-401.11)', 'حرارة الطهي كاملة (قانون FDA 2026 البند 3-401.11)') +
  TABLE([('Food', 'الغذاء'), ('Requirement', 'المطلوب')], [
    [('Fish, intact meat, game (commercially raised or inspected), eggs broken to order for immediate service', 'السمك واللحم السليم والصيد (المربّى تجاريًا أو المفحوص) والبيض المكسور لطلب الزبون للتقديم الفوري'), ('63°C (145°F) for 15 s, all parts', '63°م (145°ف) لمدة 15 ثانية في كل الأجزاء')],
    [('Non-intact or minced meat, comminuted fish or game, ratites, eggs not served immediately', 'اللحم غير السليم أو المفروم والسمك أو الصيد المفروم والنعام والبيض غير المقدم فورًا'), ('68°C (155°F) for 17 s, or 63°C for 3 min, 66°C for 1 min, or 70°C instantly', '68°م (155°ف) لمدة 17 ثانية أو 63°م 3 دقائق أو 66°م دقيقة أو 70°م فورًا')],
    [('Poultry, stuffed fish, meat, pasta or poultry (including the stuffing)', 'الدواجن والسمك أو اللحم أو المعكرونة أو الدواجن المحشوة (مع الحشو)'), ('74°C (165°F), instantly', '74°م (165°ف) فورًا')],
  ]) +
  P('Whole meat roasts (beef, corned beef, lamb, pork, cured pork) may instead follow the time-temperature chart in §3-401.11(B), from 54.4°C held 112 minutes down to 70°C with no hold, provided the oven is preheated and set according to roast weight. That route needs the chart, a calibrated probe and a record; do not improvise it.',
    'يجوز لقطع اللحم الكاملة المحمّرة (بقر ولحم مقدد وضأن وخنزير ولحم مقدد معالج) اتباع جدول الزمن والحرارة في 3-401.11(B)، من 54.4°م لمدة 112 دقيقة نزولًا إلى 70°م بلا مدة تثبيت، بشرط تسخين الفرن مسبقًا وضبطه بحسب وزن القطعة. وهذا المسار يتطلب الجدول ومسبارًا معايرًا وسجلًا؛ فلا يُرتجل.') +
  H('Probe requirements', 'متطلبات المسبار') +
  UL(('A thin-probe device must be available for thin foods such as patties and fish fillets (§4-302.12).', 'يجب توفير مسبار رفيع للأغذية الرقيقة مثل أقراص اللحم وشرائح السمك (4-302.12).'),
     ('Devices must be accurate to ±1°C in the intended range (§4-203.11) and read in increments no greater than 1°C (§4-204.112).', 'يجب أن تكون الأجهزة دقيقة إلى ±1°م في النطاق المقصود (4-203.11) وأن تُقرأ بتدرج لا يتجاوز 1°م (4-204.112).'),
     ('Calibrate as necessary according to the manufacturer’s specifications (§4-502.11).', 'تُعاير عند الحاجة وفق مواصفات الشركة المصنعة (4-502.11).')) +
  H('Microwave cooking and slacking', 'الطهي بالميكروويف وإذابة التجميد الجزئية') +
  P('Microwaving raw animal food (§3-401.12): rotate or stir midway, cover to retain surface moisture, heat all parts to at least 74°C (165°F) and let it stand covered for 2 minutes. Slacking frozen TCS food (§3-501.12) must happen under refrigeration at 5°C or below, or at any temperature as long as the food stays frozen.',
    'الطهي بالميكروويف للأغذية الحيوانية النيئة (3-401.12): دوّر أو حرّك في منتصف الطهي، وغطِّ للحفاظ على رطوبة السطح، وسخّن كل الأجزاء إلى 74°م (165°ف) على الأقل، واتركها مغطاة دقيقتين. أما إذابة التجميد الجزئية للأغذية الخاضعة للتحكم بالزمن والحرارة (3-501.12) فتتم تحت التبريد عند 5°م أو أقل، أو عند أي درجة ما دام الغذاء متجمدًا.') +
  H('Worked scenario', 'سيناريو تطبيقي') +
  P('A chicken-and-rice stuffed pepper reads 71°C in the centre. Stuffed foods containing poultry need 74°C instantly, so keep cooking and re-probe the centre; 71°C is not a pass even though it is above the 68°C minced-meat limit.',
    'فلفل محشو بالدجاج والأرز يقرأ 71°م في المركز. الأغذية المحشوة المحتوية على دواجن تحتاج 74°م فورًا، فتابع الطهي وأعد قياس المركز؛ 71°م ليست نجاحًا رغم أنها فوق حد المفروم 68°م.'))

EXTRA_QUIZ = [
 (('What minimum internal temperature does the FDA Food Code set for poultry?', 'ما الحد الأدنى لحرارة القلب للدواجن في قانون FDA؟'), ('74°C', '74°م'), [('63°C', '63°م'), ('57°C', '57°م'), ('50°C', '50°م')], ('Minced meat is 68°C for 17 s.', 'والمفروم 68°م لمدة 17 ثانية.')),
 (('An ice-point probe check should read:', 'فحص نقطة الثلج للمسبار يجب أن يقرأ:'), ('0°C', '0°م'), [('5°C', '5°م'), ('10°C', '10°م'), ('−5°C', '−5°م')], ('Adjust or replace if it does not.', 'اضبطه أو استبدله إن لم يفعل.')),
 (('Good browning needs:', 'التحمير الجيد يحتاج:'), ('A dry surface and a hot pan', 'سطحًا جافًا ومقلاة ساخنة'), [('A wet surface', 'سطحًا مبللًا'), ('A crowded pan', 'مقلاة مزدحمة'), ('A cold pan', 'مقلاة باردة')], ('Wet food steams instead of browning.', 'الطعام المبلل يتبخر ولا يتحمر.')),
 (('A stock leaves 57°C. By when must it reach 21°C?', 'يبدأ مرق التبريد من 57°م. متى يجب أن يبلغ 21°م؟'), ('Within 2 hours', 'خلال ساعتين'), [('Within 30 minutes', 'خلال 30 دقيقة'), ('Within 4 hours', 'خلال 4 ساعات'), ('Overnight', 'طوال الليل')], ('Then 5°C within 6 hours in total.', 'ثم 5°م خلال 6 ساعات إجمالًا.')),
 (('A small dice is about:', 'المكعب الصغير تقريبًا:'), ('6 mm', '6 مم'), [('3 mm', '3 مم'), ('12 mm', '12 مم'), ('20 mm', '20 مم')], ('A brunoise is about 3 mm.', 'والبرونواز نحو 3 مم.')),
 (('A soup is too salty. The first step is to:', 'شوربة مالحة. أول خطوة:'), ('Dilute with unsalted base', 'تخفيفها بقاعدة غير مملحة'), [('Add more salt', 'إضافة ملح'), ('Add flour', 'إضافة دقيق'), ('Boil hard', 'الغلي الشديد')], ('Sweetness or fat only soften it.', 'والحلاوة أو الدهن يلطفانها فقط.')),
 (('FIFO means:', 'FIFO تعني:'), ('First in, first out: use older stock first', 'الوارد أولًا يصرف أولًا: استخدم الأقدم أولًا'), [('Fresh ingredients first', 'المكونات الطازجة أولًا'), ('Fry in fat only', 'القلي بالدهن فقط'), ('Final inspection form', 'نموذج الفحص النهائي')], ('It reduces waste and expiry.', 'يقلل الهدر والانتهاء.')),
 (('4.0 kg as purchased gives 3.0 kg usable. The yield is:', '4.0 كجم شراء أعطت 3.0 كجم صالحة. العائد:'), ('75%', '75%'), [('25%', '25%'), ('133%', '133%'), ('43%', '43%')], ('Usable ÷ purchased × 100.', 'الصالح ÷ المشتَرى × 100.')),
]
EXTRA_REFS = []  # FDA Food Code 2026 is cited in the page REFS (edition updated from 2022)
