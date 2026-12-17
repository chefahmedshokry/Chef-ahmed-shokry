"""P8a expansion of Section 04 (Stocks, Broths & Consommés). Additive. FDA Food Code 2026: §3-501.14 cooling,
§3-403.11 reheating, §3-501.16 holding, §3-501.17 date marking. Simmer times/ratios are culinary practice."""
from lib import P, TABLE, H, UL
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('definitions', [('Define stock, broth, fumet, glace, remouillage and consommé.', 'تعريف المرق والشوربة الأساسية والفوميه والجلاس والريموييه والكونسوميه.'), ('Choose the correct liquid for a dish and write it on the prep sheet.', 'اختيار السائل الصحيح للطبق وكتابته في ورقة التحضير.')],
  miss=[('Using “stock” and “broth” interchangeably on a prep list.', 'استخدام «المرق» و«الشوربة الأساسية» بالتبادل في قائمة التحضير.'), ('Salting a stock that will be reduced.', 'تمليح مرق سيُختزل.')],
  rec=('keep one defined term per liquid in your kitchen and use it on every label and recipe.', 'اعتمد مصطلحًا واحدًا لكل سائل في مطبخك واستخدمه في كل ملصق ووصفة.'))
A('ingredients', [('Explain what bones, trim, vegetables and aromatics contribute.', 'شرح ما تضيفه العظام والقصاصات والخضار والعطريات.'), ('Reject spoiled or unsafe bones at receiving.', 'رفض العظام الفاسدة أو غير الآمنة عند الاستلام.')],
  body=P('Receive chilled bones at 5°C or below (FDA Food Code §3-202.11); reject any with off odour, slime or a broken cold chain, and keep poultry and fish bones apart from ready-to-eat food.',
         'استلم العظام المبردة عند 5°م أو أقل (قانون FDA البند 3-202.11)؛ ارفض أي عظام ذات رائحة كريهة أو لزوجة أو انقطاع سلسلة التبريد، وافصل عظام الدواجن والأسماك عن الطعام الجاهز للأكل.'),
  miss=[('Using bones kept too long at room temperature.', 'استخدام عظام تُركت طويلًا في حرارة الغرفة.'), ('Adding strongly flavoured vegetables (cabbage, beetroot) that taint the stock.', 'إضافة خضار قوية النكهة (كرنب أو شمندر) تفسد المرق.')],
  rec=('freeze bones in labelled, dated bags and use them first-in first-out.', 'جمّد العظام في أكياس موسومة ومؤرخة واستخدمها بنظام الوارد أولًا يصرف أولًا.'))
A('science', [('Explain collagen-to-gelatin conversion, extraction and clarity.', 'شرح تحول الكولاجين إلى جيلاتين والاستخلاص والصفاء.'), ('Link boiling hard with cloudiness and emulsified fat.', 'ربط الغليان الشديد بالتعكر وتحول الدهن إلى مستحلب.')],
  body=P('Practical test: chill a spoonful of finished stock; it should set to a soft jelly if enough collagen was extracted. Reducing by volume concentrates flavour, salt and gelatin together, so season after reduction.',
         'اختبار عملي: برّد ملعقة من المرق النهائي؛ يجب أن تتماسك كهلام طري إن استُخلص كولاجين كافٍ. والاختزال بالحجم يركز النكهة والملح والجيلاتين معًا، فتبَّل بعد الاختزال.'),
  miss=[('Boiling hard “to save time”.', 'الغليان الشديد «لتوفير الوقت».'), ('Stirring the pot, which clouds the liquid.', 'تحريك القدر فيتعكر السائل.')],
  rec=('keep the surface barely trembling and skim regularly; a clear stock is a result of heat control, not of straining.', 'أبقِ السطح يرتجف بالكاد واغرف الرغوة بانتظام؛ فصفاء المرق نتيجة ضبط الحرارة لا التصفية.'))
A('equipment', [('Prepare bones and set up the station safely.', 'تجهيز العظام وإعداد المحطة بأمان.'), ('Handle large hot containers without injury.', 'التعامل مع أوعية ساخنة كبيرة دون إصابة.')],
  body=P('A pot of 40 L of stock at about 90°C weighs over 40 kg and causes severe scalds if spilled. Use a tap-drained kettle where available, two people for lifting, and a clear route with no wet floor.',
         'قدر يحوي 40 لترًا من المرق عند نحو 90°م يزن أكثر من 40 كجم ويسبب حروقًا شديدة إذا انسكب. استخدم قدرًا بصنبور إن وُجد، وشخصين للرفع، ومسارًا خاليًا من الأرضيات المبتلة.'),
  miss=[('Overfilling the pot so that it cannot be moved safely.', 'ملء القدر حتى يتعذر نقله بأمان.'), ('Dull knives and wet boards during bone preparation.', 'سكاكين غير حادة وألواح مبتلة أثناء تجهيز العظام.')],
  rec=('mark a maximum fill line on each stockpot and never exceed it.', 'ضع علامة حد أقصى للملء على كل قدر مرق ولا تتجاوزها.'))
A('method', [('Carry out the master method in order.', 'تنفيذ الطريقة الرئيسية بالترتيب.'), ('Skim, strain and degrease without disturbing the stock.', 'إزالة الرغوة والتصفية وإزالة الدهن دون تعكير.')],
  miss=[('Adding more water late and diluting the flavour.', 'إضافة ماء متأخرًا فيخف الطعم.'), ('Leaving the stock sitting on its solids for hours.', 'ترك المرق على المواد الصلبة لساعات.')],
  rec=('weigh bones and measure water in litres so the yield percentage can be calculated every batch.', 'زن العظام وقس الماء باللتر لتحسب نسبة العائد في كل دفعة.'))
A('safety', [('Cool, label and store a stock within FDA limits.', 'تبريد المرق ووسمه وتخزينه ضمن حدود FDA.'), ('Reheat to 74°C and record the checks.', 'إعادة التسخين إلى 74°م وتسجيل الفحوص.')],
  body=P('The 3-day figure is a conservative house recommendation; the FDA ceiling for date-marked ready-to-eat food at 5°C is 7 days (Day 1 is the preparation day, §3-501.17). Use the shorter, validated period.',
         'رقم 3 أيام توصية داخلية متحفظة؛ أما سقف FDA للطعام الجاهز للأكل المؤرخ عند 5°م فهو 7 أيام (اليوم الأول يوم التحضير، البند 3-501.17). استخدم المدة الأقصر المعتمدة.'),
  miss=[('Cooling a full stockpot in the walk-in.', 'تبريد قدر مرق ممتلئ في غرفة التبريد.'), ('Missing the 21°C checkpoint at 2 hours.', 'تفويت نقطة 21°م عند الساعتين.'), ('Reheating the whole batch repeatedly.', 'إعادة تسخين الدفعة كلها مرارًا.')],
  rec=('portion into batches that cool in time and reheat only what you need.', 'قسّم إلى دفعات تبرد في الوقت وأعد تسخين ما تحتاج فقط.'))
A('yield', [('Calculate yield %, reduction ratio and cost per litre.', 'حساب نسبة العائد ونسبة الاختزال وتكلفة اللتر.'), ('Plan production from demand.', 'تخطيط الإنتاج من الطلب.')],
  body=P('Cost per litre = (bones + vegetables + aromatics + labour/energy allowance) ÷ litres strained. Example: ingredients 150 for 7 L gives 21.43 per litre; reduced to a 1 L glace (7 : 1) the cost is about 150 per litre before labour.',
         'تكلفة اللتر = (العظام + الخضار + العطريات + بدل العمالة والطاقة) ÷ اللترات المصفاة. مثال: مكونات بـ150 لـ7 لترات تعطي 21.43 لكل لتر؛ وعند اختزالها إلى لتر جلاس (7 : 1) تصبح التكلفة نحو 150 للتر قبل العمالة.'),
  miss=[('Costing only bones and ignoring labour and energy.', 'تكلفة العظام فقط وتجاهل العمالة والطاقة.'), ('Reducing before storing when volume is needed later.', 'الاختزال قبل التخزين رغم الحاجة إلى الحجم لاحقًا.')],
  rec=('freeze reduced stock in small, labelled portions to save space and cooling time.', 'جمّد المرق المختزل في حصص صغيرة موسومة لتوفير المساحة وزمن التبريد.'))
A('quality', [('Evaluate a stock by sight, smell, taste and body.', 'تقييم المرق بالنظر والرائحة والطعم والقوام.'), ('Diagnose cloudy, weak, greasy and bitter stock.', 'تشخيص المرق المعكر والضعيف والدهني والمر.')],
  miss=[('Tasting without a clean spoon.', 'التذوق بملعقة غير نظيفة.'), ('Releasing a stock that failed a check.', 'الإفراج عن مرق فشل في الفحص.')],
  rec=('write the sensory result on the batch label so cooks know what they are using.', 'اكتب نتيجة التقييم الحسي على ملصق الدفعة ليعرف الطباخون ما يستخدمونه.'))
A('consomme', [('Build a raft and clarify a consommé.', 'بناء الطوف وترويق الكونسوميه.'), ('Handle the clarification safely, including egg-white allergen.', 'تنفيذ الترويق بأمان بما في ذلك مسبب حساسية بياض البيض.')],
  miss=[('Stirring after the raft sets.', 'التحريك بعد تماسك الطوف.'), ('Starting with a stock that still contains fat.', 'البدء بمرق ما زال فيه دهن.')],
  rec=('strain through a damp cloth and degrease with paper at the end; declare egg white on the allergen sheet.', 'صفِّ عبر قماش مبلل وأزل الدهن بورق في النهاية؛ وأعلن عن بياض البيض في ورقة مسببات الحساسية.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('safety',
  H('Clostridium perfringens: the large-batch hazard (FDA Bad Bug Book)', 'كلوستريديوم بيرفرينجنز: خطر الدفعات الكبيرة (كتاب FDA)') +
  P('<i>Source: FDA, Bad Bug Book, 2nd ed. (2012), Clostridium perfringens chapter (scientific reference; the 43–45°C range is the source’s 109–113°F converted). US source: not an Egyptian requirement. Accessed 17 December 2026.</i>', '<i>المصدر: FDA كتاب الجراثيم الضارة، الطبعة الثانية (2012)، فصل كلوستريديوم بيرفرينجنز (مرجع علمي؛ المدى 43–45°م محوَّل من 109–113°ف في المصدر). مصدر أمريكي: ليس اشتراطًا مصريًا. تاريخ الاطلاع: 17 ديسمبر 2026.</i>') +
  P('The FDA lists meats (especially beef and poultry) and meat-containing products such as gravies and stews among the foods associated with C. perfringens, and names institutional settings that prepare large batches hours before serving as the most common setting. Its spores are heat-resistant: some survive boiling water for an hour or longer in a protective medium such as cooked meat. Bacteria multiply quickly as food cools through roughly 43 to 45°C (109 to 113°F). Professional conclusion (not a quotation): a deep pot of stock should be divided into shallow pans and cooled at once rather than left to cool on the stove.',
    'تذكر FDA اللحوم (خصوصًا البقر والدواجن) والمنتجات المحتوية على اللحم مثل الصلصات المرقية واليخنات ضمن الأغذية المرتبطة بهذه البكتيريا، وتسمّي المؤسسات التي تحضّر دفعات كبيرة قبل التقديم بساعات أشيع بيئة لها. وأبواغها مقاومة للحرارة: بعضها ينجو من الماء المغلي ساعة أو أكثر في وسط واقٍ كاللحم المطهو. وتتضاعف البكتيريا بسرعة عندما يبرد الغذاء عبر نحو 43 إلى 45°م (109 إلى 113°ف). استنتاج مهني (ليس اقتباسًا): ينبغي تقسيم قدر المرق العميق إلى أوعية ضحلة وتبريده فورًا لا تركه يبرد على الموقد.') +
  H('Reheating and keeping (USDA FSIS)', 'إعادة التسخين والحفظ (USDA FSIS)') +
  P('<i>Source: USDA FSIS, Leftovers and Food Safety (consumer guidance); FDA Food Code 2026 §3-501.17 (US model code). Not an Egyptian requirement. Accessed 17 December 2026.</i>', '<i>المصدر: USDA FSIS، صفحة المتبقيات وسلامة الغذاء (إرشاد استهلاكي)؛ وقانون FDA 2026 البند 3-501.17 (قانون نموذجي أمريكي). ليس اشتراطًا مصريًا. تاريخ الاطلاع: 17 ديسمبر 2026.</i>') +
  P('FSIS advises reheating leftovers to 74°C (165°F) with a food thermometer, and bringing sauces, soups and gravies to a rolling boil. It says leftovers keep 3 to 4 days refrigerated, or 3 to 4 months frozen for best quality. Editor’s comparison: this consumer figure is shorter than the 7-day limit in the Food Code for date-marked ready-to-eat food (§3-501.17). The two documents have different audiences. In a licensed kitchen the local rule decides; choosing the shorter period for stocks is a professional choice, not a requirement.',
    'تنصح FSIS بإعادة تسخين المتبقي إلى 74°م (165°ف) بمقياس حرارة، وبإيصال الصلصات والشوربات والمرق إلى غليان قوي. وتذكر أن المتبقي يبقى 3 إلى 4 أيام في الثلاجة أو 3 إلى 4 أشهر في الفريزر لأفضل جودة. مقارنة المحرّر: هذا الرقم الاستهلاكي أقصر من حد 7 أيام في كود الغذاء للغذاء الجاهز المؤرَّخ (البند 3-501.17). والوثيقتان تخاطبان جمهورين مختلفين. وفي المطبخ المرخّص تحكم القاعدة المحلية؛ واختيار المدة الأقصر للمرق خيار مهني لا اشتراط.'))

EXTRA_QUIZ = [
 (('Chilled bones are received at:', 'تُستلم العظام المبردة عند:'), ('5°C or below', '5°م أو أقل'), [('15°C', '15°م'), ('25°C', '25°م'), ('Any temperature if sealed', 'أي حرارة إن كانت مغلقة')], ('FDA §3-202.11.', 'البند 3-202.11.')),
 (('Date-marked ready-to-eat food held at 5°C has an FDA ceiling of:', 'سقف FDA للطعام الجاهز المؤرخ عند 5°م:'), ('7 days (Day 1 = preparation)', '7 أيام (اليوم الأول يوم التحضير)'), [('30 days', '30 يومًا'), ('1 day', 'يوم'), ('No limit', 'بلا حد')], ('§3-501.17.', 'البند 3-501.17.')),
 (('Stock is reheated to:', 'يعاد تسخين المرق إلى:'), ('74°C for 15 s within 2 h', '74°م لمدة 15 ثانية خلال ساعتين'), [('50°C', '50°م'), ('57°C only', '57°م فقط'), ('Warm', 'دافئ')], ('§3-403.11.', 'البند 3-403.11.')),
 (('7 L strained at 150 cost: cost per litre about', '7 لترات مصفاة بتكلفة 150: تكلفة اللتر نحو'), ('21.43', '21.43'), [('1,050', '1,050'), ('2.14', '2.14'), ('150', '150')], ('150 ÷ 7.', '150 ÷ 7.')),
]
EXTRA_REFS = [('U.S. FDA. <i>Bad Bug Book</i>, 2nd edition (2012): Bacillus cereus and Clostridium perfringens chapters. Accessed 17 December 2026.', 'https://www.fda.gov/files/food/published/Bad-Bug-Book-2nd-Edition-(PDF).pdf'),
 ('U.S. Department of Agriculture, FSIS. <i>Leftovers and Food Safety</i>. Accessed 17 December 2026.', 'https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety')]
