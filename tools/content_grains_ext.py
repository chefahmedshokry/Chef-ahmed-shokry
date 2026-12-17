"""P9b expansion of Section 08 (Rice, Pasta & Grains). Additive. FDA Food Code 2026: §3-501.14, §3-501.16,
§3-403.11, §3-501.17. Water ratios, portions and yields are culinary practice and must be tested."""
from lib import P, TABLE, H, UL
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('starch', [('Explain amylose, amylopectin, gelatinisation and retrogradation.', 'شرح الأميلوز والأميلوبكتين والتهلم وإعادة التبلور.'), ('Predict the texture of a rice from its starch.', 'توقع قوام الأرز من نشاه.')],
  miss=[('Expecting long-grain rice to cook sticky.', 'توقع أن يطهى الأرز طويل الحبة لزجًا.'), ('Reheating hardened rice without adding moisture.', 'إعادة تسخين أرز متصلب دون إضافة رطوبة.')],
  rec=('choose the rice from the texture the dish needs, then test the water ratio in your own pot.', 'اختر الأرز من القوام الذي يحتاجه الطبق ثم اختبر نسبة الماء في قدرك.'))
A('varieties', [('Match the rice variety to the dish.', 'مطابقة صنف الأرز بالطبق.'), ('Test and record the water ratio.', 'اختبار نسبة الماء وتسجيلها.')],
  miss=[('Substituting basmati for short grain in mahshi.', 'استبدال البسمتي بالأرز قصير الحبة في المحشي.'), ('Using the same ratio for old and new-crop rice.', 'استخدام النسبة نفسها للأرز القديم والجديد.')],
  rec=('keep a written ratio card per rice and pot size, with the date it was tested.', 'احتفظ ببطاقة نسب مكتوبة لكل أرز وحجم قدر مع تاريخ الاختبار.'))
A('rice-methods', [('Carry out absorption, pilaf, risotto and biryani methods.', 'تنفيذ طرق الامتصاص والبيلاف والريزوتو والبرياني.'), ('Control heat and rest time.', 'ضبط الحرارة وزمن الراحة.')],
  miss=[('Lifting the lid during absorption.', 'رفع الغطاء أثناء الامتصاص.'), ('Adding cold stock to risotto.', 'إضافة مرق بارد إلى الريزوتو.')],
  rec=('rest rice covered for about 10 minutes before fluffing so moisture equalises.', 'اترك الأرز مغطى نحو 10 دقائق قبل التفكيك لتتساوى الرطوبة.'))
A('pasta', [('Cook pasta al dente and finish it in the sauce.', 'طهي المكرونة ألدنتي وإنهاؤها في الصلصة.'), ('Make fresh egg pasta and judge hydration.', 'تحضير مكرونة طازجة بالبيض وتقدير الترطيب.')],
  body=P('Fresh egg pasta that is held before cooking is stored at 5°C or below. Declare wheat (gluten), egg and any filling allergens; dried pasta cooked in shared water can transfer allergens.',
         'تُحفظ المكرونة الطازجة بالبيض قبل الطهي عند 5°م أو أقل. أعلن عن القمح (الجلوتين) والبيض ومسببات حساسية الحشوات؛ والمكرونة الجافة المطهوة في ماء مشترك قد تنقل المسببات.'),
  miss=[('Salting too little water.', 'تمليح ماء قليل جدًا.'), ('Rinsing pasta that will be sauced.', 'شطف مكرونة ستُصلصَل.'), ('Adding oil to the water instead of stirring.', 'إضافة زيت إلى الماء بدل التقليب.')],
  rec=('cook pasta 1–2 minutes short of the packet time and finish it in the sauce with some starchy water.', 'اطهُ المكرونة قبل زمن العبوة بدقيقة أو دقيقتين وأنهِها في الصلصة مع قليل من ماء النشا.'))
A('grains', [('Choose a method for each grain.', 'اختيار طريقة لكل حبة.'), ('Identify gluten-containing and gluten-free grains and cross-contact.', 'تحديد الحبوب الحاوية للجلوتين والخالية منه والتلوث المتبادل.')],
  body=P('Gluten-free grains (for example quinoa) can be contaminated with gluten during growing, processing or in the kitchen; use dedicated equipment and a certified gluten-free supply when a guest has coeliac disease.',
         'قد تتلوث الحبوب الخالية من الجلوتين (مثل الكينوا) بالجلوتين أثناء الزراعة أو التصنيع أو في المطبخ؛ استخدم معدات مخصصة وتوريدًا معتمدًا خاليًا من الجلوتين عندما يكون الضيف مصابًا بالداء الزلاقي.'),
  miss=[('Treating bulgur, freekeh or couscous as gluten-free.', 'اعتبار البرغل أو الفريكة أو الكسكس خالية من الجلوتين.'), ('Not rinsing quinoa, leaving bitterness.', 'عدم شطف الكينوا فتبقى مرارتها.')],
  rec=('post a gluten list at the station so every cook can answer a guest quickly.', 'علّق قائمة الجلوتين عند المحطة ليجيب كل طباخ الضيف بسرعة.'))
A('safety-yield', [('Hold, cool and reheat rice and pasta safely.', 'حفظ الأرز والمكرونة وتبريدهما وإعادة تسخينهما بأمان.'), ('Calculate portions and purchase quantities.', 'حساب الحصص وكميات الشراء.')],
  body=P('Worked example: 120 main portions at 85 g dry rice = 10.2 kg dry rice; at ×2.5 cooked weight that is about 25.5 kg cooked, or 212 g per portion. Cooling (§3-501.14): 57°C to 21°C within 2 hours, then to 5°C within 6 hours in total. Reheat to 74°C for 15 seconds within 2 hours (§3-403.11); date-mark with Day 1 as the preparation day (§3-501.17). Never leave cooked rice at room temperature overnight.',
         'مثال محلول: 120 حصة رئيسية بمعدل 85 جم أرز جاف = 10.2 كجم أرز جاف؛ وبمعامل ×2.5 للوزن المطبوخ يكون نحو 25.5 كجم مطبوخًا أي 212 جم للحصة. التبريد (البند 3-501.14): من 57°م إلى 21°م خلال ساعتين ثم إلى 5°م خلال 6 ساعات إجمالًا. وإعادة التسخين إلى 74°م لمدة 15 ثانية خلال ساعتين (البند 3-403.11)؛ وأرّخ باليوم الأول يوم التحضير (البند 3-501.17). لا تترك الأرز المطبوخ في حرارة الغرفة طوال الليل.'),
  miss=[('Holding rice warm below 57°C for hours.', 'حفظ الأرز دافئًا دون 57°م لساعات.'), ('Cooling rice in a deep container.', 'تبريد الأرز في وعاء عميق.'), ('Assuming reheating makes old rice safe.', 'افتراض أن إعادة التسخين تجعل الأرز القديم آمنًا.')],
  rec=('cook rice in batches sized to demand and spread the excess in thin layers to cool.', 'اطهُ الأرز على دفعات بحجم الطلب ووزّع الفائض في طبقات رقيقة ليبرد.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('safety-yield',
  H('Bacillus cereus and cooked rice (FDA Bad Bug Book)', 'العصيّة الشمعية والأرز المطهو (كتاب FDA للجراثيم الضارة)') +
  P('<i>Source: FDA, Bad Bug Book, 2nd ed. (2012), Bacillus cereus chapter (scientific reference); FDA Food Code 2026 §3-501.14 (US model code). US sources: not an Egyptian requirement. Accessed 17 December 2026.</i>', '<i>المصدر: FDA كتاب الجراثيم الضارة، الطبعة الثانية (2012)، فصل العصيّة الشمعية (مرجع علمي)؛ وقانون FDA 2026 البند 3-501.14 (قانون نموذجي أمريكي). مصادر أمريكية: ليست اشتراطًا مصريًا. تاريخ الاطلاع: 17 ديسمبر 2026.</i>') +
  P('The FDA describes two illnesses from Bacillus cereus. The emetic (vomiting) type is caused by the toxin cereulide and is linked mainly to rice products, and also to potato, pasta and cheese; onset is 0.5 to 6 hours. The diarrhoeal type comes from a large protein toxin, with onset of 6 to 15 hours. Cereulide is described as heat-resistant (stable after 121°C for 30 minutes), so cooking may kill the bacteria but may not disable the toxin. Because the toxin may survive cooking, reheating may not rescue rice that has been left warm (an inference from the heat-stability statement): cool it fast and keep it cold.',
    'تصف FDA مرضين تسببهما العصيّة الشمعية. النوع التقيّؤي سببه سم السيريوليد ويرتبط أساسًا بمنتجات الأرز، وكذلك البطاطس والمعكرونة والجبن، ويبدأ بعد 0.5 إلى 6 ساعات. والنوع الإسهالي سببه سم بروتيني كبير ويبدأ بعد 6 إلى 15 ساعة. ويوصف السيريوليد بأنه مقاوم للحرارة (ثابت بعد 121°م لمدة 30 دقيقة)، فقد يقتل الطهي البكتيريا دون أن يعطّل السم. ولأن السم قد ينجو من الطهي فقد لا تنقذ إعادة التسخين أرزًا تُرك دافئًا (استنتاج من وصف ثبات السم للحرارة): برّده بسرعة واحفظه باردًا.') +
  UL(('Cool cooked rice and pasta in shallow trays at once (FDA Food Code §3-501.14: 57→21°C in 2 h, then to 5°C within 6 h in total).', 'برّد الأرز والمعكرونة المطهوين في صواني ضحلة فورًا (البند 3-501.14: من 57 إلى 21°م خلال ساعتين ثم إلى 5°م خلال 6 ساعات إجمالًا).'),
     ('Keep cooked rice refrigerated; the Bad Bug Book gives 4°C (40°F) or lower, and notes that a related species can grow at refrigerator temperatures, so refrigeration is not enough on its own.', 'احفظ الأرز المطهو مبردًا؛ ويذكر الكتاب 4°م (40°ف) أو أقل، ويشير إلى أن نوعًا قريبًا يستطيع النمو عند حرارة الثلاجة، فالتبريد وحده لا يكفي.'),
     ('Professional recommendation: do not hold cooked rice at room temperature for later service.', 'توصية مهنية: لا تحفظ الأرز المطهو في درجة حرارة الغرفة للتقديم لاحقًا.')))

_ins('grains',
  H('“Gluten-free” is a regulated claim (FDA)', '«خالٍ من الغلوتين» ادعاء منظَّم (FDA)') +
  P('<i>Source: FDA, Gluten and Food Labeling (fda.gov). Kind: a US labelling rule; not an Egyptian requirement. Accessed 17 December 2026.</i>', '<i>المصدر: FDA، صفحة الغلوتين وبطاقات الأغذية (fda.gov). النوع: قاعدة وسم أمريكية؛ ليست اشتراطًا مصريًا. تاريخ الاطلاع: 17 ديسمبر 2026.</i>') +
  P('Gluten is a protein in wheat, barley, rye and their crossbreeds such as triticale. Under the FDA rule issued in 2013 (applied since 2014), a food labelled “gluten-free”, “no gluten”, “free of gluten” or “without gluten” must contain less than 20 parts per million of gluten. Professional recommendation (not from the FDA page): a kitchen that shares a fryer, board or water with wheat cannot promise that standard; say “prepared in a kitchen that handles wheat” and let the guest decide.',
    'الغلوتين بروتين في القمح والشعير والجاودار وهجائنها مثل التريتيكال. وبحسب قاعدة FDA الصادرة عام 2013 (مطبقة منذ 2014) يجب أن يحتوي الغذاء المكتوب عليه «خالٍ من الغلوتين» أو «بلا غلوتين» أقل من 20 جزءًا في المليون من الغلوتين. توصية مهنية (ليست من صفحة FDA): المطبخ الذي يشارك القمح في القلاية أو اللوح أو الماء لا يستطيع ضمان هذا المعيار؛ فقل «محضّر في مطبخ يتعامل مع القمح» واترك القرار للضيف.'))

EXTRA_QUIZ = [
 (('120 portions at 85 g dry rice need:', '120 حصة بمعدل 85 جم أرز جاف تحتاج:'), ('10.2 kg dry rice', '10.2 كجم أرز جاف'), [('1.02 kg', '1.02 كجم'), ('102 kg', '102 كجم'), ('25.5 kg', '25.5 كجم')], ('120 × 85 g.', '120 × 85 جم.')),
 (('Reheating rice makes it safe from toxin?', 'هل تجعل إعادة التسخين الأرز آمنًا من السم؟'), ('No, the toxin is heat-stable', 'لا، فالسم ثابت للحرارة'), [('Yes, always', 'نعم دائمًا'), ('Yes, if microwaved', 'نعم إن سُخّن بالميكروويف'), ('Yes, if salted', 'نعم إن مُلِّح')], ('B. cereus toxin survives reheating.', 'سم B. cereus يبقى بعد التسخين.')),
 (('Cooked rice is cooled to 5°C within a total of:', 'يبرد الأرز المطبوخ إلى 5°م خلال إجمالي:'), ('6 hours', '6 ساعات'), [('1 hour', 'ساعة'), ('12 hours', '12 ساعة'), ('24 hours', '24 ساعة')], ('Including 21°C within 2 h.', 'ومنها 21°م خلال ساعتين.')),
 (('Which is NOT gluten-free?', 'أيها ليس خاليًا من الجلوتين؟'), ('Couscous', 'الكسكس'), [('Plain rice', 'الأرز العادي'), ('Quinoa (certified)', 'كينوا معتمدة'), ('Buckwheat groats (certified)', 'الحنطة السوداء (معتمدة)')], ('Couscous is made from wheat semolina.', 'الكسكس من سميد القمح.')),
 (('Risotto stock should be:', 'يجب أن يكون مرق الريزوتو:'), ('Hot and added in stages', 'ساخنًا ويضاف على مراحل'), [('Cold and added at once', 'باردًا ويضاف دفعة واحدة'), ('Omitted', 'محذوفًا'), ('Boiled away first', 'يُغلى حتى يجف أولًا')], ('Cold stock stops cooking.', 'المرق البارد يوقف الطهي.')),
 (('Pasta for a sauced dish is cooked:', 'تطهى المكرونة للطبق المصلصل:'), ('1–2 minutes short and finished in the sauce', 'بزمن أقل بدقيقة إلى دقيقتين وتنهى في الصلصة'), [('Until very soft', 'حتى تصبح طرية جدًا'), ('Rinsed in cold water', 'ثم تشطف بماء بارد'), ('Without salt', 'دون ملح')], ('Starchy water helps the sauce cling.', 'ماء النشا يساعد التصاق الصلصة.')),
 (('A coeliac guest needs:', 'الضيف المصاب بالداء الزلاقي يحتاج:'), ('Gluten-free supply and dedicated equipment', 'توريدًا خاليًا من الجلوتين ومعدات مخصصة'), [('Smaller portions of wheat', 'حصصًا أصغر من القمح'), ('Reheated pasta', 'مكرونة معاد تسخينها'), ('Nothing special', 'لا شيء خاص')], ('Cross-contact matters.', 'التلوث المتبادل مهم.')),
 (('Fresh egg pasta waiting for cooking is kept at:', 'تحفظ المكرونة الطازجة بالبيض قبل الطهي عند:'), ('5°C or below', '5°م أو أقل'), [('25°C', '25°م'), ('35°C', '35°م'), ('Any cool corner', 'أي ركن بارد')], ('Egg-containing food.', 'طعام يحتوي بيضًا.')),
]
EXTRA_REFS = [('U.S. FDA. <i>Bad Bug Book</i>, 2nd edition (2012): Bacillus cereus and Clostridium perfringens chapters. Accessed 17 December 2026.', 'https://www.fda.gov/files/food/published/Bad-Bug-Book-2nd-Edition-(PDF).pdf'),
 ('U.S. FDA. <i>Gluten and Food Labeling</i>. Accessed 17 December 2026.', 'https://www.fda.gov/food/nutrition-education-resources-materials/gluten-and-food-labeling'),
 ('U.S. FDA. <i>Food Code 2026</i> (§§3-403.11, 3-501.14, 3-501.17).', 'https://www.fda.gov/media/194741/download?attachment')]
