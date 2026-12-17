"""P6a expansion of Section 10 (Bakery & Bread Science). Additive. Food-safety values are FDA Food Code 2026
(§3-401.11, 3-501.14, 3-501.16, 3-501.17, 3-302.13). Baking ranges are labelled culinary practice."""
from lib import P, TABLE, UL, H
from content_safety_ext import objectives, mistakes, advice

OBJ, EXT = {}, {}
OBJ['flour'] = objectives(('Relate flour protein content to gluten potential and product choice.', 'ربط نسبة بروتين الدقيق بقدرة الجلوتين واختيار المنتج.'),
  ('Read a flour specification and explain why grades differ between countries.', 'قراءة مواصفة الدقيق وتفسير اختلاف الدرجات بين الدول.'))
EXT['flour'] = (P('Protein percentage indicates potential, not quality: gluten also depends on hydration, mixing and rest. Store flour sealed, dry and away from strong odours, and rotate by date (FIFO).',
                  'نسبة البروتين تدل على الإمكانية لا على الجودة: فالجلوتين يعتمد أيضًا على الترطيب والخلط والراحة. احفظ الدقيق محكم الإغلاق جافًا بعيدًا عن الروائح القوية ودوّره بالتاريخ (FIFO).') +
  mistakes(('Using cake flour for a strong bread dough.', 'استخدام دقيق الكيك لعجينة خبز قوية.'), ('Swapping flours one-for-one without adjusting water.', 'استبدال الدقيق بالمثل دون تعديل الماء.')) +
  advice('keep a specification sheet per flour (protein, ash/extraction, supplier) and re-test the formula when the supplier changes.', 'احتفظ بورقة مواصفات لكل دقيق (البروتين والرماد/الاستخلاص والمورد) وأعد اختبار التركيبة عند تغيير المورد.'))
OBJ['percentages'] = objectives(('Calculate baker’s percentages and hydration for any formula.', 'حساب النسب الخبازية والترطيب لأي تركيبة.'),
  ('Calculate water temperature to reach a target dough temperature.', 'حساب حرارة الماء لبلوغ حرارة العجين المستهدفة.'))
EXT['percentages'] = (TABLE([('Ingredient', 'المكوّن'), ('Weight (g)', 'الوزن (جم)'), ('Baker’s %', 'النسبة الخبازية')],
    [[('Flour', 'الدقيق'), '1000', '100%'], [('Water', 'الماء'), '700', '70%'], [('Salt', 'الملح'), '20', '2%'], [('Instant yeast', 'الخميرة الفورية'), '4', '0.4%']]) +
  P('Scaling: to make 3.0 kg of dough from this 1,724 g formula, the factor is 3,000 ÷ 1,724 ≈ 1.74; multiply every weight by it. Salt is commonly 1.8–2.2% of flour weight (culinary practice).',
    'التوسيع: لإنتاج 3.0 كجم عجين من هذه التركيبة (1,724 جم) يكون المعامل 3,000 ÷ 1,724 ≈ 1.74؛ اضرب كل وزن فيه. والملح عادة 1.8–2.2% من وزن الدقيق (ممارسة).') +
  mistakes(('Forgetting that preferment flour counts in total flour.', 'نسيان أن دقيق العجينة المبدئية يحسب ضمن إجمالي الدقيق.'), ('Using volume measures instead of weights.', 'استخدام مكاييل الحجم بدل الأوزان.')) +
  advice('measure dough temperature at the end of mixing every time and log it; adjust next batch’s water by the difference.', 'قس حرارة العجين عند نهاية الخلط في كل مرة وسجّلها وعدّل ماء الدفعة التالية بالفرق.'))
OBJ['fermentation'] = objectives(('Distinguish poolish, biga and sourdough levain.', 'التمييز بين البوليش والبيجا والليفان (العجين المخمّر).'),
  ('Judge proof by finger test, volume and texture, not by clock.', 'الحكم على التخمر باختبار الإصبع والحجم والقوام لا بالساعة.'))
EXT['fermentation'] = (P('Warm dough ferments faster and cold dough slower; retarding in the refrigerator (commonly 2–5°C) slows yeast and develops flavour (culinary practice). Salt slows fermentation; too much sugar also slows yeast.',
    'العجين الدافئ يتخمر أسرع والبارد أبطأ؛ والتخمير المؤجَّل في الثلاجة (عادة 2–5°م) يبطئ الخميرة ويطوّر النكهة (ممارسة). الملح يبطئ التخمر والسكر الزائد يبطئ الخميرة.') +
  mistakes(('Following the recipe clock when the kitchen is hotter or colder.', 'اتباع ساعة الوصفة بينما المطبخ أسخن أو أبرد.'), ('Neglecting to feed and date a sourdough culture.', 'إهمال تغذية وتأريخ مزرعة العجين المخمّر.')) +
  advice('log dough temperature, room temperature and proof time together so you can reproduce a good batch.', 'سجّل حرارة العجين وحرارة الغرفة وزمن التخمير معًا لتكرار الدفعة الجيدة.'))
OBJ['process'] = objectives(('Carry out mixing, folding, shaping and scoring in order.', 'تنفيذ الخلط والطي والتشكيل والشرط بالترتيب.'), ('Apply the windowpane test.', 'تطبيق اختبار الغشاء الرقيق.'))
EXT['process'] = (P('Windowpane test: stretch a small piece gently; if it forms a thin translucent membrane without tearing, gluten is developed. Divide by weight, pre-shape, rest 15–20 minutes, then shape tightly to build surface tension; score with a sharp blade at a shallow angle.',
    'اختبار الغشاء: مدّ قطعة صغيرة برفق؛ فإذا كوّنت غشاءً رقيقًا شفافًا دون تمزق فقد تطور الجلوتين. قسّم بالوزن ثم شكّل مبدئيًا وأرح 15–20 دقيقة ثم شكّل بإحكام لبناء الشد السطحي، واشرط بشفرة حادة بزاوية ضحلة.') +
  mistakes(('Adding flour on the bench until the dough is too dry.', 'إضافة الدقيق على الطاولة حتى يجف العجين.'), ('Scoring with a dull blade, tearing the surface.', 'الشرط بشفرة غير حادة فيتمزق السطح.')) +
  advice('divide by scale, never by eye; equal pieces bake evenly and cost correctly.', 'قسّم بالميزان لا بالعين؛ فالقطع المتساوية تُخبز بانتظام وتُكلَّف بدقة.'))
OBJ['baking'] = objectives(('Explain oven spring, steam, crust colour and crumb set.', 'شرح قفزة الفرن والبخار ولون القشرة وتماسك اللب.'), ('Use a probe to confirm a baked loaf.', 'استخدام المسبار للتأكد من نضج الرغيف.'))
EXT['baking'] = (P('Culinary practice: a lean loaf is commonly judged done at a crumb temperature of about 96–99°C and a hollow sound when tapped on the base; enriched breads are typically done at about 88–93°C. Cool on racks so steam escapes; slicing hot bread gives a gummy crumb. Oven thermometers should verify the dial.',
    'ممارسة طهوية: يُعدّ الرغيف الخفيف ناضجًا عادة عند حرارة لب نحو 96–99°م وصوت أجوف عند النقر على القاعدة؛ والخبز الغني عادة عند نحو 88–93°م. برّد على شبك ليخرج البخار؛ فتقطيع الخبز الساخن يعطي لبًا لزجًا. وتُتحقق حرارة الفرن بميزان حرارة.') +
  mistakes(('Opening the oven early, collapsing the loaf.', 'فتح الفرن مبكرًا فينهار الرغيف.'), ('Loading too many loaves, lowering the oven temperature.', 'تحميل أرغفة كثيرة فتنخفض حرارة الفرن.'), ('Burns from steam and hot stones.', 'حروق البخار والحجر الساخن.')) +
  advice('use heat-resistant gloves, release steam away from the face and keep a written bake profile per product.', 'استخدم قفازات مقاومة للحرارة وأطلق البخار بعيدًا عن الوجه واحتفظ بملف خبز مكتوب لكل منتج.'))
OBJ['enriched-flat'] = objectives(('Describe how fat, sugar, egg and milk change dough behaviour.', 'وصف كيف تغيّر الدهون والسكر والبيض والحليب سلوك العجين.'), ('Store and declare bakery products correctly.', 'تخزين منتجات المخبز والإعلان عنها بصورة صحيحة.'))
EXT['enriched-flat'] = (P('Fillings and toppings with eggs, dairy, meat or cream are time and temperature controlled: hold cold at 5°C or below and hot at 57°C or above (FDA Food Code §3-501.16). Eggs used in an egg wash for products sold raw-dough are not a ready-to-eat risk once baked, but wash hands and surfaces after handling. Date prepared ready-to-eat fillings held refrigerated with Day 1 as the preparation day, maximum 7 days (§3-501.17).',
    'الحشوات والإضافات التي تحتوي بيضًا أو ألبانًا أو لحمًا أو كريمة تخضع لضبط الوقت والحرارة: احفظ البارد عند 5°م أو أقل والساخن عند 57°م أو أكثر (قانون FDA البند 3-501.16). وبعد الخبز لا يشكل دهان البيض خطرًا، لكن اغسل اليدين والأسطح بعد التعامل معه. أرّخ الحشوات الجاهزة المبردة باليوم الأول يوم التحضير وبحد أقصى 7 أيام (البند 3-501.17).') +
  mistakes(('Leaving cream-filled products at room temperature during display.', 'ترك منتجات محشوة بالكريمة في حرارة الغرفة أثناء العرض.'), ('Unlabelled allergens (gluten, milk, egg, sesame, nuts, soy).', 'عدم وسم مسببات الحساسية (جلوتين وحليب وبيض وسمسم ومكسرات وصويا).')) +
  advice('keep a refrigerated display or a written time limit of no more than 4 hours for filled products (time as a public health control, §3-501.19).', 'استخدم عرضًا مبردًا أو حدًا زمنيًا مكتوبًا لا يتجاوز 4 ساعات للمنتجات المحشوة (الوقت كضابط للصحة العامة، البند 3-501.19).'))
OBJ['troubleshooting'] = objectives(('Diagnose a faulty loaf from symptoms.', 'تشخيص رغيف معيب من الأعراض.'), ('Set measurable quality standards for a product.', 'وضع معايير جودة قابلة للقياس لمنتج.'))
EXT['troubleshooting'] = (P('Write each standard as a measurable item: weight tolerance (for example ±2%), dough temperature at mixing end, proof time range, bake time, internal temperature and crust colour reference. Change one variable at a time when troubleshooting.',
    'اكتب كل معيار كبند قابل للقياس: تفاوت الوزن (مثلًا ±2%) وحرارة العجين عند نهاية الخلط ومدى زمن التخمير وزمن الخبز والحرارة الداخلية ومرجع لون القشرة. وغيّر متغيرًا واحدًا في كل مرة عند حل المشكلات.') +
  mistakes(('Changing flour, hydration and time at once.', 'تغيير الدقيق والترطيب والزمن معًا.'), ('Not recording the batch that worked.', 'عدم تسجيل الدفعة الناجحة.')) +
  advice('photograph and weigh a reference loaf each day; it is the fastest training tool.', 'صوّر ووزن رغيفًا مرجعيًا كل يوم؛ فهو أسرع أداة تدريب.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('flour',
  H('Raw flour is a raw food (FDA guidance)', 'الدقيق النيئ غذاء نيئ (إرشاد FDA)') +
  P('The FDA states that flour is a raw food: the grain is grown outdoors, can carry harmful bacteria such as Salmonella and pathogenic E. coli, and milling does not kill them. Never taste raw flour, dough or batter. Only cooking makes flour products safe, and the FDA advises against heat-treating flour at home because that may not kill all bacteria. Flour spreads easily, so keep it and raw eggs apart from ready-to-eat food, and wash hands, bowls, pans, boards and benches with warm soapy water after use.',
    'تذكر FDA أن الدقيق غذاء نيئ: فالحبوب تُزرع في العراء وقد تحمل بكتيريا ضارة مثل السالمونيلا وإشريكية قولونية ممرضة، ولا يقتلها الطحن. لا تتذوق الدقيق أو العجين أو الخليط النيئ أبدًا. الطهي وحده يجعل منتجات الدقيق آمنة، وتنصح FDA بعدم المعالجة الحرارية للدقيق في المنزل لأنها قد لا تقتل كل البكتيريا. ولأن الدقيق ينتشر بسهولة فأبعده وأبعد البيض النيئ عن الأغذية الجاهزة للأكل، واغسل الأيدي والأوعية والصواني والألواح والأسطح بماء دافئ وصابون بعد الاستعمال.') +
  UL(('Do not use raw-flour products such as cake mix in ready-to-eat items (milkshakes, or raw cookie dough in ice cream).', 'لا تستعمل منتجات الدقيق النيئ مثل خليط الكيك في أطعمة جاهزة للأكل (ميلك شيك أو عجين كوكيز نيئ في الآيس كريم).'),
     ('Refrigerate dough as the package directs, with the refrigerator at 5°C (40°F) or below, checked with a thermometer.', 'برّد العجين كما تحدد العبوة ببراد عند 5°م (40°ف) أو أقل مع التحقق بمقياس حرارة.'),
     ('Discard recalled flour.', 'أتلف الدقيق المسحوب من السوق.')))

_ins('enriched-flat',
  H('The nine major allergens (FDA)', 'مسببات الحساسية الرئيسة التسعة (FDA)') +
  P('The FDA lists nine major food allergens: milk, eggs, fish, crustacean shellfish, tree nuts, peanuts, wheat, soybeans and sesame. Sesame became the ninth on 1 January 2023, which matters in bakery because of seeded breads, buns and flatbreads. Baking does not remove an allergen, so declare each one present in a product.',
    'تحدد FDA تسعة مسببات رئيسة للحساسية: الحليب والبيض والسمك والقشريات والمكسرات الشجرية والفول السوداني والقمح وفول الصويا والسمسم. وأصبح السمسم التاسع في 1 يناير 2023، وهذا مهم في المخبز بسبب الخبز والبيتزا والفطائر المرشوشة بالسمسم. والخبز لا يزيل المسبب، فأعلن عن كل مسبب موجود في المنتج.'))

EXTRA_QUIZ = [
 (('Hydration of 1,000 g flour and 700 g water:', 'ترطيب 1,000 جم دقيق و700 جم ماء:'), ('70%', '70%'), [('30%', '30%'), ('143%', '143%'), ('7%', '7%')], ('Water ÷ flour × 100.', 'الماء ÷ الدقيق × 100.')),
 (('A well-developed dough passes the:', 'العجين المتطور جيدًا ينجح في اختبار:'), ('Windowpane test', 'الغشاء الرقيق'), [('Float test only', 'الطفو فقط'), ('Colour test', 'اللون'), ('Smell test only', 'الرائحة فقط')], ('A thin translucent membrane.', 'غشاء رقيق شفاف.')),
 (('Higher protein flour generally gives:', 'الدقيق الأعلى بروتينًا يعطي عادة:'), ('More gluten potential', 'قدرة جلوتين أكبر'), [('Less water absorption', 'امتصاصًا أقل للماء'), ('A softer cake crumb', 'لب كيك أنعم'), ('No gluten', 'لا جلوتين')], ('Strong flour suits bread.', 'القوي يناسب الخبز.')),
 (('Cream-filled pastries must be held:', 'المعجنات المحشوة بالكريمة تحفظ:'), ('At 5°C or below', 'عند 5°م أو أقل'), [('At 25°C all day', 'عند 25°م طوال اليوم'), ('At 40°C', 'عند 40°م'), ('Any temperature if covered', 'أي حرارة إن غُطيت')], ('FDA §3-501.16.', 'البند 3-501.16.')),
 (('Why cool bread before slicing?', 'لماذا يُبرَّد الخبز قبل التقطيع؟'), ('Steam leaves and the crumb sets', 'يخرج البخار ويتماسك اللب'), [('To add moisture', 'لإضافة رطوبة'), ('To kill yeast', 'لقتل الخميرة'), ('To darken the crust', 'لتغميق القشرة')], ('Hot slicing gives gummy crumb.', 'التقطيع الساخن يعطي لبًا لزجًا.')),
 (('Salt in a bread dough is typically about:', 'الملح في عجين الخبز عادة نحو:'), ('2% of flour weight', '2% من وزن الدقيق'), [('10%', '10%'), ('0.1%', '0.1%'), ('20%', '20%')], ('Culinary practice 1.8–2.2%.', 'ممارسة 1.8–2.2%.')),
 (('A dough weighs 1,724 g; you need 3,000 g. Factor is about:', 'عجين وزنه 1,724 جم والمطلوب 3,000 جم. المعامل نحو:'), ('1.74', '1.74'), [('0.57', '0.57'), ('2.5', '2.5'), ('1.0', '1.0')], ('3,000 ÷ 1,724.', '3,000 ÷ 1,724.')),
 (('Which should be declared on bakery labels?', 'ما الذي يجب الإعلان عنه على ملصقات المخبز؟'), ('Gluten, milk, egg, sesame, nuts, soy', 'الجلوتين والحليب والبيض والسمسم والمكسرات والصويا'), [('Only the date', 'التاريخ فقط'), ('Only the price', 'السعر فقط'), ('Nothing if baked', 'لا شيء بعد الخبز')], ('Baking does not remove allergens.', 'الخبز لا يزيل مسببات الحساسية.')),
]
EXTRA_REFS = [('U.S. FDA. <i>Handling Flour Safely: What You Need to Know</i> (content current 5 March 2024).', 'https://www.fda.gov/food/buy-store-serve-safe-food/handling-flour-safely-what-you-need-know'),
 ('U.S. FDA. <i>FASTER Act: Sesame Is the Ninth Major Food Allergen</i>.', 'https://www.fda.gov/food/food-allergies/faster-act-sesame-ninth-major-food-allergen'),
 ('U.S. FDA. <i>Food Code 2026</i> (§§3-501.16, 3-501.17, 3-501.19).', 'https://www.fda.gov/media/194741/download?attachment')]
