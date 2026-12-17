"""P9c expansion of Section 09 (Garde Manger & Cold Kitchen). Additive. FDA Food Code 2026: §3-301.11 bare-hand
contact, §3-302.13 pasteurised egg, §3-402.11 parasite destruction (freezing), §3-501.14, §3-501.16, §3-501.17,
§3-501.19 (time as a public health control), §3-502.11/.12 (reduced oxygen packaging, specialised processes)."""
from lib import P, TABLE, H, UL
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('organisation', [('Set up a cold station that prevents cross-contamination.', 'تجهيز محطة باردة تمنع التلوث المتبادل.'), ('Apply no-bare-hand-contact rules to ready-to-eat food.', 'تطبيق قاعدة عدم لمس الطعام الجاهز بالأيدي العارية.')],
  body=P('Ready-to-eat food is not touched with bare hands where the law forbids it (FDA Food Code §3-301.11): use tongs, deli tissue, spoons or gloves changed between tasks, and wash hands before putting gloves on.',
         'لا يُلمس الطعام الجاهز للأكل بالأيدي العارية حيث يمنع القانون ذلك (قانون FDA البند 3-301.11): استخدم ملاقط أو أوراق تقديم أو ملاعق أو قفازات تُغيَّر بين المهام، واغسل اليدين قبل لبس القفازات.'),
  miss=[('Using the same board for raw chicken and salad.', 'استخدام اللوح نفسه للدجاج النيئ والسلطة.'), ('Wearing the same gloves for several tasks.', 'ارتداء القفازات نفسها لعدة مهام.')],
  rec=('work cold preparations from the cleanest to the most contaminated item and return trays to refrigeration after each batch.', 'نفّذ التحضيرات الباردة من الأنظف إلى الأكثر تلوثًا وأعد الصواني إلى التبريد بعد كل دفعة.'))
A('salads-dressings', [('Build a salad with base, body, dressing and garnish.', 'بناء سلطة بقاعدة وجسم وتتبيلة وزينة.'), ('Make and rescue a vinaigrette and a mayonnaise.', 'تحضير الفينيجريت والمايونيز وإنقاذهما.')],
  body=P('Worked example: a vinaigrette at 3 oil : 1 acid for 1 L uses 750 ml oil and 250 ml vinegar. Mayonnaise made with pasteurised egg yolk is held at 5°C or below (FDA §3-302.13 for the egg; §3-501.16 for holding). Declare mustard, egg, sesame, nuts and soy in dressings.',
         'مثال محلول: فينيجريت بنسبة 3 زيت : 1 حمض للتر الواحد يستخدم 750 مل زيتًا و250 مل خلًّا. والمايونيز المصنوع بصفار بيض مبستر يُحفظ عند 5°م أو أقل (البند 3-302.13 للبيض و3-501.16 للحفظ). أعلن عن الخردل والبيض والسمسم والمكسرات والصويا في التتبيلات.'),
  miss=[('Dressing leaves too early so they wilt.', 'تتبيل الأوراق مبكرًا فتذبل.'), ('Using raw shell egg in mayonnaise for the buffet.', 'استخدام بيض قشر نيئ في مايونيز البوفيه.')],
  rec=('keep dressings in labelled squeeze bottles, dated, and discard them according to your written shelf life.', 'احفظ التتبيلات في عبوات ضغط موسومة ومؤرخة وأتلفها حسب مدة الصلاحية المكتوبة.'))
A('canapes', [('Plan quantities per guest for receptions.', 'تخطيط الكميات لكل ضيف في الاستقبالات.'), ('Prevent sogginess and keep small items cold.', 'منع الطراوة وإبقاء القطع الصغيرة باردة.')],
  body=P('Quantity example: 120 guests at 5 pieces each is 600 pieces; at 10 pieces each it is 1,200. Add a small margin from your own sales records.',
         'مثال الكمية: 120 ضيفًا بمعدل 5 قطع لكل منهم = 600 قطعة؛ وبمعدل 10 قطع = 1,200 قطعة. وأضف هامشًا صغيرًا من سجلات مبيعاتك.'),
  miss=[('Assembling hours ahead and leaving the trays out.', 'التجميع قبل ساعات وترك الصواني خارج التبريد.'), ('Unlabelled fillings containing nuts or fish.', 'حشوات تحتوي مكسرات أو سمكًا بلا ملصق.')],
  rec=('assemble in small batches and hold the rest chilled at 5°C or below until the tray leaves the kitchen.', 'اجمع على دفعات صغيرة وأبقِ الباقي مبردًا عند 5°م أو أقل حتى تخرج الصينية من المطبخ.'))
A('forcemeats', [('Distinguish terrine, pâté, rillettes and charcuterie.', 'التمييز بين التيرين والباتيه والريييت واللحوم الباردة.'), ('Cook and chill forcemeats to safe temperatures.', 'طهي الفوارس وتبريدها إلى حرارة آمنة.')],
  body=P('Cook poultry-based forcemeats to 74°C and minced meat or fish to 68°C for 17 seconds (§3-401.11). Chill rapidly (57°C to 21°C within 2 hours and to 5°C within 6 hours, §3-501.14), keep at 5°C or below, and date-mark with Day 1 as the preparation day, no more than 7 days (§3-501.17).',
         'اطهُ فوارس الدواجن إلى 74°م واللحم أو السمك المفروم إلى 68°م لمدة 17 ثانية (البند 3-401.11). برّد بسرعة (من 57°م إلى 21°م خلال ساعتين وإلى 5°م خلال 6 ساعات، البند 3-501.14) واحفظ عند 5°م أو أقل وأرّخ باليوم الأول يوم التحضير بحد أقصى 7 أيام (البند 3-501.17).'),
  miss=[('Slicing a warm terrine.', 'تقطيع تيرين دافئ.'), ('Relying on a fat cap to preserve rillettes at room temperature.', 'الاعتماد على طبقة الدهن لحفظ الريييت في حرارة الغرفة.')],
  rec=('probe the centre of every terrine and record the temperature before it enters the blast chiller.', 'قس مركز كل تيرين وسجّل الحرارة قبل دخوله المبرد السريع.'))
A('preservation', [('Explain preservation hurdles: acidity, salt, water activity, temperature and packaging.', 'شرح عوائق الحفظ: الحموضة والملح ونشاط الماء والحرارة والتعبئة.'), ('Recognise which processes need a validated procedure.', 'التعرف على العمليات التي تحتاج إجراءً معتمدًا.')],
  body=P('Fish served raw or marinated and not fully cooked must be frozen to destroy parasites unless an exemption applies: −20°C for 7 days or −35°C for 15 hours (the code lists other options; FDA §3-402.11); keep the freezing records. Garlic or herbs in oil kept at room temperature carry a botulism risk: refrigerate and use quickly, or follow an approved process.',
         'يجب تجميد الأسماك المقدمة نيئة أو المتبّلة غير المطهوة تمامًا لقتل الطفيليات ما لم ينطبق استثناء: −20°م لمدة 7 أيام أو −35°م لمدة 15 ساعة (ويذكر القانون خيارات أخرى؛ البند 3-402.11)؛ واحتفظ بسجلات التجميد. والثوم أو الأعشاب في الزيت عند حرارة الغرفة تحمل خطر التسمم الوشيقي: برّدها واستخدمها سريعًا أو اتبع عملية معتمدة.'),
  miss=[('Keeping homemade pickles as shelf-stable without validation.', 'حفظ مخللات محلية كغير قابلة للتلف دون اعتماد.'), ('Curing with unmeasured nitrite.', 'التمليح بنتريت غير مقاس.')],
  rec=('label quick pickles as refrigerated, with a date, and do not sell shelf-stable preserved food without an approved process.', 'اوسم المخللات السريعة كمبردة مع تاريخ ولا تبع أغذية محفوظة غير قابلة للتلف دون عملية معتمدة.'))
A('buffet', [('Hold cold buffet food at 5°C or below.', 'حفظ طعام البوفيه البارد عند 5°م أو أقل.'), ('Use time as a public health control correctly.', 'استخدام الوقت كضابط للصحة العامة بصورة صحيحة.')],
  miss=[('Topping up an old platter with fresh food.', 'ملء طبق قديم بطعام جديد.'), ('Ice that surrounds the dish but does not touch it.', 'ثلج يحيط بالطبق دون أن يلامسه.')],
  rec=('log the temperature of each cold dish at set intervals and replace small platters before they warm.', 'سجّل حرارة كل طبق بارد في فترات محددة واستبدل الأطباق الصغيرة قبل أن تدفأ.'))
A('haccp-cold', [('Identify hazards and controls at each step of cold production.', 'تحديد المخاطر والضوابط في كل خطوة من الإنتاج البارد.'), ('Record monitoring and corrective action.', 'تسجيل المراقبة والإجراء التصحيحي.')],
  body=P('Reduced-oxygen packaging (vacuum or sous vide) in a cold kitchen needs a HACCP plan accepted by the regulator and specific cooling and storage limits (FDA Food Code §3-502.11/.12). Do not introduce it without approval.',
         'تتطلب التعبئة مخفضة الأكسجين (التفريغ أو السوس فيد) في المطبخ البارد خطة HACCP مقبولة من الجهة الرقابية وحدود تبريد وتخزين محددة (قانون FDA البند 3-502.11/.12). لا تدخلها دون موافقة.'),
  miss=[('Writing a monitoring log after the shift from memory.', 'كتابة سجل المراقبة بعد الوردية من الذاكرة.'), ('A corrective action with no cause recorded.', 'إجراء تصحيحي بلا سبب مسجل.')],
  rec=('review the logs weekly and retrain on the step where limits are missed most often.', 'راجع السجلات أسبوعيًا وأعد التدريب على الخطوة التي تُفوَّت حدودها أكثر.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('haccp-cold',
  H('Listeria in the cold kitchen (FDA)', 'الليستيريا في المطبخ البارد (FDA)') +
  P('<i>Source: FDA, What You Need to Know About Preventing Listeria Infections (US consumer guidance; not an Egyptian requirement). Accessed 17 December 2026.</i>', '<i>المصدر: FDA، ما تحتاج معرفته عن الوقاية من عدوى الليستيريا (إرشاد استهلاكي أمريكي؛ ليس اشتراطًا مصريًا). تاريخ الاطلاع: 17 ديسمبر 2026.</i>') +
  P('The FDA says Listeria can grow at refrigerator temperatures, so the risk rises the longer ready-to-eat food is stored, and it recommends a refrigerator at 4°C (40°F) or below, checked with a thermometer. Foods it lists as commonly linked are hot dogs and luncheon meats unless reheated to 74°C (165°F), unpasteurised milk and cheeses made from it, queso fresco-type cheeses, refrigerated pâtés and meat spreads, and refrigerated smoked seafood unless in a cooked dish. Those at higher risk include pregnant women, newborns, adults over 65 and people with weakened immune systems.',
    'تقول FDA إن الليستيريا تستطيع النمو عند حرارة الثلاجة، فيزداد الخطر كلما طال تخزين الغذاء الجاهز للأكل، وتوصي بثلاجة عند 4°م (40°ف) أو أقل بمقياس حرارة للتحقق. والأغذية المذكورة كثيرة الارتباط بها: النقانق ولحوم الشرائح إلا إذا أُعيد تسخينها إلى 74°م (165°ف)، والحليب غير المبستر وجبنه، وجبن كيسو فريسكو، والباتيه ومعجون اللحم المبرد، والمأكولات البحرية المدخنة المبردة إلا إذا كانت في طبق مطهو. والأكثر عرضة الحوامل والمواليد والبالغون فوق 65 عامًا وذوو المناعة الضعيفة.') +
  UL(('Wipe up spills at once and clean refrigerator walls and shelves regularly with hot water and mild detergent, rinse, then dry.', 'امسح الانسكابات فورًا ونظّف جدران الثلاجة ورفوفها دوريًا بماء ساخن ومنظف خفيف ثم اشطف وجفف.'),
     ('Professional recommendation (not from the FDA page): serve pâtés, terrines and smoked fish to guests in the higher-risk groups only with a clear warning on the menu.', 'توصية مهنية (ليست من صفحة FDA): قدّم الباتيه والتيرين والسمك المدخن للفئات الأكثر عرضة فقط مع تنبيه واضح في القائمة.')))

EXTRA_QUIZ = [
 (('Ready-to-eat food should be handled with:', 'يُتعامل مع الطعام الجاهز للأكل بـ:'), ('Tongs, tissue or clean gloves', 'ملاقط أو أوراق أو قفازات نظيفة'), [('Bare hands', 'اليدين العاريتين'), ('The same gloves all shift', 'القفازات نفسها طوال الوردية'), ('A wet cloth', 'قطعة قماش مبللة')], ('FDA §3-301.11.', 'البند 3-301.11.')),
 (('Fish served raw is frozen at:', 'يُجمَّد السمك المقدم نيئًا عند:'), ('−20°C for 7 days (or −35°C for 15 h)', '−20°م لمدة 7 أيام (أو −35°م لمدة 15 ساعة)'), [('−5°C for 1 day', '−5°م لمدة يوم'), ('0°C for 7 days', '0°م لمدة 7 أيام'), ('No freezing needed', 'لا يلزم تجميد')], ('FDA §3-402.11.', 'البند 3-402.11.')),
 (('A 1 L vinaigrette at 3:1 uses oil of:', 'فينيجريت 1 لتر بنسبة 3:1 تستخدم زيتًا بمقدار:'), ('750 ml', '750 مل'), [('250 ml', '250 مل'), ('500 ml', '500 مل'), ('900 ml', '900 مل')], ('3 ÷ 4 of 1 L.', '3 ÷ 4 من لتر.')),
 (('Vacuum or sous vide packaging in a kitchen needs:', 'التعبئة بالتفريغ أو السوس فيد في المطبخ تحتاج:'), ('A HACCP plan accepted by the regulator', 'خطة HACCP مقبولة من الجهة الرقابية'), [('Nothing special', 'لا شيء خاص'), ('Only a label', 'ملصقًا فقط'), ('A taste test', 'اختبار تذوق')], ('§3-502.11/.12.', 'البند 3-502.11/.12.')),
 (('The date-mark ceiling for RTE food at 5°C:', 'حد التأريخ للطعام الجاهز عند 5°م:'), ('7 days, Day 1 = preparation day', '7 أيام واليوم الأول يوم التحضير'), [('3 weeks', '3 أسابيع'), ('1 day only', 'يوم واحد فقط'), ('No date', 'بلا تاريخ')], ('§3-501.17.', 'البند 3-501.17.')),
 (('Cold buffet dishes are replaced rather than:', 'تستبدل أطباق البوفيه البارد بدل:'), ('Topped up with fresh food', 'إضافة طعام جديد فوقها'), [('Covered', 'تغطيتها'), ('Chilled', 'تبريدها'), ('Labelled', 'وسمها')], ('Never mix batches.', 'لا تخلط الدفعات.')),
 (('Garlic in oil at room temperature risks:', 'الثوم في الزيت عند حرارة الغرفة يخاطر بـ:'), ('Botulism', 'التسمم الوشيقي'), [('Oxidation only', 'التأكسد فقط'), ('Nothing', 'لا شيء'), ('Histamine', 'الهيستامين')], ('Low-oxygen, low-acid conditions.', 'ظروف قليلة الأكسجين والحموضة.')),
 (('600 canapé pieces for 120 guests means:', '600 قطعة كانابيه لـ120 ضيفًا تعني:'), ('5 pieces each', '5 قطع لكل ضيف'), [('1 piece each', 'قطعة لكل ضيف'), ('10 pieces each', '10 قطع لكل ضيف'), ('50 pieces each', '50 قطعة لكل ضيف')], ('600 ÷ 120.', '600 ÷ 120.')),
]
EXTRA_REFS = [('U.S. FDA. <i>What You Need to Know About Preventing Listeria Infections</i>. Accessed 17 December 2026.', 'https://www.fda.gov/food/buy-store-serve-safe-food/what-you-need-know-about-preventing-listeria-infections'),
 ('U.S. FDA. <i>Food Code 2026</i> (§§3-301.11, 3-302.13, 3-402.11, 3-501.14, 3-501.16, 3-501.17, 3-501.19, 3-502.11/.12).', 'https://www.fda.gov/media/194741/download?attachment')]
