"""P9a expansion of Section 07 (Vegetables & Plant-Based Cooking). Additive. FDA Food Code 2026: §3-501.16,
§3-501.17, §3-501.14, §3-403.11, §3-301.11. Roasting range and similar are culinary practice."""
from lib import P, TABLE, H, UL
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('classification', [('Classify vegetables by plant part and predict their cooking behaviour.', 'تصنيف الخضار حسب جزء النبات وتوقع سلوكها في الطهي.'), ('Explain the role of pectin, cellulose and starch in texture.', 'شرح دور البكتين والسليلوز والنشا في القوام.')],
  miss=[('Cooking roots and leaves for the same time.', 'طهي الجذور والأوراق بالمدة نفسها.'), ('Undercooking taro or other tubers that must be fully cooked.', 'عدم إنضاج القلقاس أو الدرنات التي يجب طهيها تمامًا.')],
  rec=('group vegetables by density and cut them to match so each pan cooks evenly.', 'جمّع الخضار حسب الكثافة وقطّعها بما يناسب لينضج كل وعاء بانتظام.'))
A('season-storage', [('Store vegetables at the right temperature and apart from raw animal food.', 'تخزين الخضار بالحرارة المناسبة وبعيدًا عن الأغذية الحيوانية النيئة.'), ('Wash produce correctly.', 'غسل المنتجات الطازجة بصورة صحيحة.')],
  body=P('Cut leafy greens, cut tomatoes and cut melons are held at 5°C or below (FDA Food Code §3-501.16). Prepared ready-to-eat vegetable dishes held at 5°C are date-marked with the preparation day as Day 1 and kept no more than 7 days (§3-501.17); the 3-day recipe figure is a conservative house policy.',
         'تُحفظ الخضروات الورقية المقطعة والطماطم المقطعة والبطيخ المقطع عند 5°م أو أقل (قانون FDA البند 3-501.16). والأطباق الجاهزة للأكل من الخضار المحفوظة عند 5°م تؤرَّخ بيوم التحضير اليوم الأول وبحد أقصى 7 أيام (البند 3-501.17)؛ ورقم 3 أيام في الوصفات سياسة داخلية متحفظة.'),
  miss=[('Storing onions and potatoes together.', 'تخزين البصل والبطاطس معًا.'), ('Washing leaves in a standing sink with no change of water.', 'غسل الأوراق في حوض ساكن دون تغيير الماء.'), ('Placing produce under raw meat in the cold room.', 'وضع الخضار تحت اللحم النيئ في غرفة التبريد.')],
  rec=('wash leafy vegetables in fresh, potable water, lifting them out so grit stays behind, and use a sanitizer only as labelled.', 'اغسل الخضار الورقية بماء صالح للشرب جديد وارفعها حتى تبقى الشوائب، ولا تستخدم المطهر إلا حسب الملصق.'))
A('cuts', [('Produce standard vegetable cuts to size.', 'إنتاج تقطيعات الخضار القياسية بالمقاس.'), ('Calculate trim yield.', 'حساب عائد القصاصات.')],
  body=P('Yield example: 5.0 kg whole carrots peeled and trimmed give 3.9 kg usable, a yield of 78%; for 3.9 kg needed, buy 3.9 ÷ 0.78 = 5.0 kg.',
         'مثال العائد: 5.0 كجم جزر كامل بعد التقشير والتشذيب أعطت 3.9 كجم صالحة أي عائد 78%؛ ولاحتياج 3.9 كجم يُشترى 3.9 ÷ 0.78 = 5.0 كجم.'),
  miss=[('Uneven cuts that cook at different speeds.', 'تقطيعات غير متساوية تنضج بسرعات مختلفة.'), ('Cutting too early so vegetables dry or brown.', 'التقطيع مبكرًا فتجف الخضار أو تسمر.')],
  rec=('keep cut vegetables covered and chilled and cut close to service; check a sample against a ruler.', 'احفظ الخضار المقطعة مغطاة ومبردة وقطّع قرب الخدمة؛ وقس عينة بالمسطرة.'))
A('cooking', [('Choose blanching, steaming, roasting, grilling or sautéing for a vegetable.', 'اختيار السلق السريع أو البخار أو التحميص أو الشوي أو التشويح لخضار معين.'), ('Prevent soggy, burnt and waterlogged results.', 'منع النتائج الطرية والمحروقة والمشبعة بالماء.')],
  body=P('Starchy vegetables browned at high heat (roast potatoes, chips) can form acrylamide; aim for golden rather than dark brown. A calibrated fryer thermometer controls oil temperature.',
         'قد تكوّن الخضار النشوية المحمّرة على حرارة عالية (بطاطس محمّرة وشيبس) الأكريلاميد؛ استهدف لونًا ذهبيًا لا بنيًا داكنًا. وميزان حرارة معاير للقلاية يضبط حرارة الزيت.'),
  miss=[('Crowding the tray so vegetables steam.', 'ازدحام الصينية فتتبخر الخضار.'), ('Leaving blanched vegetables in ice water.', 'ترك الخضار المسلوقة في ماء الثلج.')],
  rec=('salt the blanching water generously, time from the return to the boil, and chill briefly.', 'ملّح ماء السلق بسخاء وقِس الزمن من عودة الغليان وبرّد لوقت قصير.'))
A('colour-nutrients', [('Explain how acid and alkali change vegetable pigments.', 'شرح كيف يغير الحمض والقلوي أصباغ الخضار.'), ('Retain colour and nutrients in practice.', 'الحفاظ على اللون والعناصر الغذائية عمليًا.')],
  miss=[('Adding bicarbonate to keep greens green.', 'إضافة بيكربونات للحفاظ على خضرة الخضار.'), ('Dressing green vegetables with acid long before service.', 'تتبيل الخضار الخضراء بالحمض قبل الخدمة بوقت طويل.')],
  rec=('cook green vegetables briefly and dress them at the last moment.', 'اطهُ الخضار الخضراء لوقت قصير وتبّلها في اللحظة الأخيرة.'))
A('proteins-mushrooms', [('Cook legumes, tofu and mushrooms safely and well.', 'طهي البقوليات والتوفو والفطر بأمان وجودة.'), ('Declare soy, sesame, nuts and gluten in plant-based dishes.', 'الإعلان عن الصويا والسمسم والمكسرات والجلوتين في الأطباق النباتية.')],
  body=P('Cooked legume dishes are cooled like any cooked food: 57°C to 21°C within 2 hours and to 5°C within 6 hours in total (§3-501.14), and reheated to 74°C for 15 seconds within 2 hours (§3-403.11). Only use mushrooms from an approved supplier; do not serve foraged wild mushrooms unless identified by a qualified expert and permitted by local law.',
         'تُبرَّد أطباق البقوليات المطبوخة كأي طعام مطبوخ: من 57°م إلى 21°م خلال ساعتين وإلى 5°م خلال 6 ساعات إجمالًا (البند 3-501.14)، وتُعاد تسخينها إلى 74°م لمدة 15 ثانية خلال ساعتين (البند 3-403.11). ولا تستخدم إلا فطرًا من مورد معتمد، ولا تقدّم فطرًا برّيًا مجموعًا إلا إذا حدّده خبير مؤهل وسمح به القانون المحلي.'),
  miss=[('Slow-cooking kidney beans from raw.', 'الطهي البطيء للفاصوليا الحمراء من الحالة النيئة.'), ('Using seitan in a “gluten-free” dish.', 'استخدام السيتان في طبق «خالٍ من الجلوتين».')],
  rec=('label every plant-based dish with its major allergens; plant-based does not mean allergen-free.', 'ضع على كل طبق نباتي مسببات الحساسية الرئيسية؛ فالنباتي لا يعني خاليًا من المسببات.'))
A('menus', [('Design a balanced vegan or vegetarian plate.', 'تصميم طبق نباتي أو لاحم متوازن.'), ('Avoid hidden animal ingredients and cross-contact.', 'تجنب المكونات الحيوانية الخفية والتلوث المتبادل.')],
  miss=[('Cooking vegan dishes in shared fryer oil.', 'طهي أطباق نباتية في زيت قلاية مشتركة.'), ('Using animal stock, gelatin or ghee in a “vegan” dish.', 'استخدام مرق حيواني أو جيلاتين أو سمن في طبق «نباتي».')],
  rec=('read every ingredient label at each delivery; formulations change.', 'اقرأ ملصق كل مكوّن عند كل توريد؛ فالتركيبات تتغير.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('season-storage',
  H('Washing raw produce (FDA Food Code 2026 §3-302.15)', 'غسل الخضار والفواكه النيئة (قانون FDA 2026 البند 3-302.15)') +
  P('Raw fruits and vegetables must be thoroughly washed in water to remove soil and other contaminants before they are cut, combined with other ingredients, cooked, served or offered ready to eat. Whole raw produce that the consumer will wash is exempt. A chemical wash is allowed only when a test kit or device verifies the concentration of the active ingredient, and an on-site chemical generator must be used as the manufacturer directs.',
    'يجب غسل الفواكه والخضار النيئة جيدًا بالماء لإزالة التراب والملوثات قبل تقطيعها أو خلطها مع مكونات أخرى أو طهيها أو تقديمها أو عرضها جاهزة للأكل. ويُستثنى المنتج النيئ الكامل الذي سيغسله المستهلك. ويُسمح بالغسل الكيميائي فقط إذا كان اختبار أو جهاز يتحقق من تركيز المادة الفعالة، ويجب استخدام المولّد الكيميائي في الموقع وفق تعليمات الشركة المصنعة.') +
  UL(('Wash before cutting, not after: the knife carries surface soil into the flesh.', 'اغسل قبل التقطيع لا بعده: فالسكين تنقل أتربة السطح إلى اللب.'),
     ('If you use a chemical wash, keep the test kit at the sink and log each reading.', 'إن استعملت غسلًا كيميائيًا فأبقِ شريط الاختبار عند الحوض وسجّل كل قراءة.')))

EXTRA_QUIZ = [
 (('Cut leafy greens are held at:', 'تحفظ الخضروات الورقية المقطعة عند:'), ('5°C or below', '5°م أو أقل'), [('15°C', '15°م'), ('25°C', '25°م'), ('Room temperature', 'حرارة الغرفة')], ('FDA §3-501.16.', 'البند 3-501.16.')),
 (('5.0 kg carrots give 3.9 kg usable. Yield:', '5.0 كجم جزر أعطت 3.9 كجم صالحة. العائد:'), ('78%', '78%'), [('22%', '22%'), ('128%', '128%'), ('39%', '39%')], ('3.9 ÷ 5.0.', '3.9 ÷ 5.0.')),
 (('Why not add bicarbonate to green vegetables?', 'لماذا لا تضاف البيكربونات إلى الخضار الخضراء؟'), ('It destroys texture and vitamins', 'تفسد القوام والفيتامينات'), [('It adds protein', 'تضيف بروتينًا'), ('It prevents all cooking', 'تمنع الطهي'), ('It makes them crisp', 'تجعلها مقرمشة')], ('Alkali softens cell walls.', 'القلوي يلين جدر الخلايا.')),
 (('A “vegan” dish may contain:', 'الطبق «النباتي» قد يحتوي:'), ('Only plant ingredients, checked on labels', 'مكونات نباتية فقط مع فحص الملصقات'), [('Ghee', 'سمنًا'), ('Gelatin', 'جيلاتينًا'), ('Chicken stock', 'مرق دجاج')], ('Hidden animal items are common.', 'المكونات الحيوانية الخفية شائعة.')),
 (('Cooked bean dishes are cooled from 57°C to 21°C within:', 'تبرَّد أطباق الفاصوليا من 57°م إلى 21°م خلال:'), ('2 hours', 'ساعتين'), [('30 minutes', '30 دقيقة'), ('6 hours', '6 ساعات'), ('12 hours', '12 ساعة')], ('Then 5°C within 6 h total.', 'ثم 5°م خلال 6 ساعات إجمالًا.')),
 (('Roast vegetables brown best when:', 'تتحمر الخضار المحمصة أفضل عندما:'), ('The tray is not crowded', 'لا تكون الصينية مزدحمة'), [('Covered with foil', 'تغطى بورق ألمنيوم'), ('Piled high', 'تكدس عاليًا'), ('Roasted wet', 'تحمص مبللة')], ('Space lets moisture escape.', 'المسافة تسمح بخروج الرطوبة.')),
 (('Plant-based food and allergens:', 'الغذاء النباتي والحساسية:'), ('It can contain soy, sesame, nuts and gluten', 'قد يحتوي الصويا والسمسم والمكسرات والجلوتين'), [('It is allergen-free', 'خالٍ من المسببات'), ('Never contains nuts', 'لا يحتوي مكسرات أبدًا'), ('Needs no labels', 'لا يحتاج ملصقات')], ('Declare major allergens.', 'أعلن عن المسببات الرئيسية.')),
 (('Foraged wild mushrooms may be served only if:', 'لا يقدّم الفطر البري المجموع إلا إذا:'), ('A qualified expert identified it and local law permits', 'حدده خبير مؤهل وسمح القانون المحلي'), [('A cook thinks it looks safe', 'ظن طباخ أنه آمن'), ('It was washed', 'غُسل'), ('It smells fine', 'رائحته جيدة')], ('Misidentification is dangerous.', 'الخطأ في التحديد خطر.')),
]
EXTRA_REFS = [('U.S. FDA. <i>Food Code 2026</i> (§3-302.15).', 'https://www.fda.gov/media/194741/download?attachment=')]
