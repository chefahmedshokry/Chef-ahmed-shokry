"""P8b expansion of Section 03 (Soups & Veloutés). Additive. FDA Food Code 2026: §3-501.14, §3-403.11, §3-501.16,
§3-501.17, §3-302.13. Thickener rates and portion sizes are starting points (culinary practice)."""
from lib import P, TABLE, H, UL
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('classification', [('Classify a soup by how it gets its body.', 'تصنيف الشوربة بحسب مصدر قوامها.'), ('Predict the likely faults of each family.', 'توقع العيوب المحتملة لكل عائلة.')],
  body=P('Allergens by family: velouté and cream soups usually contain wheat and milk; bisque contains shellfish (and often milk and wheat); consommé uses egg white in clarification; chowder may contain fish, shellfish and milk.',
         'مسببات الحساسية حسب العائلة: الفيلوتيه والشوربات الكريمية تحتوي عادة قمحًا وحليبًا؛ والبيسك يحتوي قشريات (وغالبًا حليبًا وقمحًا)؛ والكونسوميه يستخدم بياض البيض في الترويق؛ والتشاودر قد يحتوي سمكًا وقشريات وحليبًا.'),
  miss=[('Calling every blended soup a cream soup.', 'تسمية كل شوربة مهروسة شوربة كريمة.'), ('Not declaring wheat from the roux.', 'عدم الإعلان عن القمح في الرو.')],
  rec=('state the soup family on the menu card and the allergen sheet.', 'اذكر عائلة الشوربة في بطاقة القائمة وورقة مسببات الحساسية.'))
A('bases', [('Choose and dose a thickener for a given soup.', 'اختيار مكثف وجرعته لشوربة معينة.'), ('Make a roux and a liaison correctly.', 'تحضير رو وليزون بشكل صحيح.')],
  body=P('Worked example: 10 L of velouté at 40 g flour per litre needs 400 g flour and 400 g butter. A liaison of 2 yolks per litre for 10 L is 20 yolks plus cream; use pasteurised egg yolk unless the egg-containing soup is cooked according to an applicable time/temperature schedule in FDA Food Code §3-401.11(A)(1) or (2), as required by §3-302.13. The 63°C for 15 seconds option applies only to raw eggs broken to order for immediate service; eggs not prepared for immediate service require the applicable higher/longer schedule.',
         'مثال محلول: 10 لترات فيلوتيه بمعدل 40 جم دقيق للتر تحتاج 400 جم دقيق و400 جم زبدة. والليزون بصفار بيضتين للتر لعشرة لترات يعني 20 صفارًا مع الكريمة؛ استخدم صفارًا مبسترًا ما لم تُطهَ الشوربة المحتوية على البيض وفق جدول زمن/حرارة مناسب في قانون FDA الغذائي، البند 3-401.11(A)(1) أو (2)، وفقًا لما يقتضيه البند 3-302.13. خيار 63°م لمدة 15 ثانية يخص البيض النيئ المكسور بناءً على طلب المستهلك وللتقديم الفوري فقط؛ أما البيض غير المُحضّر للتقديم الفوري فيتطلب جدول الزمن/الحرارة الأعلى أو الأطول المنطبق.'),
  miss=[('Adding a cold slurry to a boiling soup too fast, forming lumps.', 'إضافة معلق نشا بارد إلى شوربة تغلي بسرعة فتتكتل.'), ('Boiling a soup after the liaison is added.', 'غلي الشوربة بعد إضافة الليزون.')],
  rec=('record the thickener per litre on the recipe so the next cook starts from a tested dose.', 'سجّل مقدار المكثف للتر في الوصفة ليبدأ الطباخ التالي من جرعة مجرّبة.'))
A('technique', [('Follow the master method for a smooth soup.', 'اتباع الطريقة الرئيسية لشوربة ناعمة.'), ('Blend hot liquids safely.', 'خلط السوائل الساخنة بأمان.')],
  body=P('Blender safety: fill no more than half, vent the lid and cover it with a folded cloth, start slowly. Use an immersion blender below the surface, and let a very hot soup rest for a minute before pouring.',
         'سلامة الخلاط: لا تملأ أكثر من النصف وافتح فتحة الغطاء وغطِّه بقماش مطوي وابدأ ببطء. واستخدم الخلاط اليدوي تحت السطح، ودع الشوربة الساخنة جدًا ترتاح دقيقة قبل الصب.'),
  miss=[('Filling a blender to the top with hot soup.', 'ملء الخلاط حتى القمة بشوربة ساخنة.'), ('Over-blending a starchy soup, making it gluey.', 'الإفراط في خلط شوربة نشوية فتصبح صمغية.')],
  rec=('pass smooth soups through a fine strainer and judge thickness at serving temperature.', 'مرّر الشوربات الناعمة عبر مصفاة ناعمة وقيّم القوام عند حرارة التقديم.'))
A('balance', [('Correct a soup that is flat, sharp, salty or rich.', 'تصحيح شوربة باهتة أو حادة أو مالحة أو دسمة.'), ('Garnish for texture and identity.', 'التزيين من أجل القوام والهوية.')],
  miss=[('Salting only at the start of a long simmer.', 'التمليح عند البداية فقط في غلي طويل.'), ('Garnish that sinks or turns soggy.', 'زينة تغرق أو تصبح طرية.')],
  rec=('correct on a 100 ml sample first, so that a mistake does not spoil the whole batch.', 'صحّح على عينة 100 مل أولًا حتى لا يفسد الخطأ الدفعة كلها.'))
A('regional', [('Describe the defining technique of each regional soup.', 'وصف التقنية المميزة لكل شوربة إقليمية.'), ('Record which version a menu represents.', 'تسجيل أي نسخة تمثلها القائمة.')],
  miss=[('Presenting a dish as “authentic” without a stated version.', 'تقديم طبق على أنه «أصيل» دون ذكر النسخة.'), ('Skipping allergens in regional spice pastes and pastes with fish or shellfish.', 'إغفال مسببات الحساسية في معاجين التوابل والمعاجين التي تحتوي سمكًا أو قشريات.')],
  rec=('write a one-line description of the version, region and main allergens on each recipe card.', 'اكتب وصفًا من سطر واحد للنسخة والمنطقة وأهم مسببات الحساسية في كل بطاقة وصفة.'))
A('production', [('Plan litres from covers and portion size.', 'تخطيط اللترات من الأغطية وحجم الحصة.'), ('Hold, cool and reheat soups within FDA limits.', 'حفظ الشوربات وتبريدها وإعادة تسخينها ضمن حدود FDA.')],
  body=P('Worked example: 150 covers × 220 ml = 33 L; adding a 10% margin gives 36.3 L. Cooling: 57°C to 21°C within 2 hours and to 5°C within 6 hours in total (§3-501.14). Reheat to 74°C for 15 seconds within 2 hours (§3-403.11). Date-mark with Day 1 as the preparation day, maximum 7 days at 5°C (§3-501.17).',
         'مثال محلول: 150 غطاءً × 220 مل = 33 لترًا؛ وبإضافة هامش 10% تصبح 36.3 لترًا. التبريد: من 57°م إلى 21°م خلال ساعتين وإلى 5°م خلال 6 ساعات إجمالًا (البند 3-501.14). وإعادة التسخين إلى 74°م لمدة 15 ثانية خلال ساعتين (البند 3-403.11). أرّخ باليوم الأول يوم التحضير بحد أقصى 7 أيام عند 5°م (البند 3-501.17).'),
  miss=[('Topping up a hot-holding container with new soup.', 'إضافة شوربة جديدة إلى وعاء الحفظ الساخن.'), ('Cooling a large pot in a refrigerator.', 'تبريد قدر كبير في الثلاجة.')],
  rec=('hold soup in small, labelled batches and stir with a clean utensil; measure the centre with a calibrated probe.', 'احفظ الشوربة في دفعات صغيرة موسومة وقلّب بأداة نظيفة وقس المركز بمسبار معاير.'))
A('faults', [('Diagnose lumpy, thin, thick, curdled and scorched soup.', 'تشخيص الشوربة المتكتلة والرقيقة والكثيفة والمتخثرة والمحترقة.'), ('Apply a correction without compromising safety.', 'تطبيق التصحيح دون المساس بالسلامة.')],
  miss=[('Scraping scorched soup from the pot bottom into the batch.', 'كشط الشوربة المحترقة من قاع القدر إلى الدفعة.'), ('Reboiling dairy soups to fix texture.', 'إعادة غلي الشوربات اللبنية لإصلاح القوام.')],
  rec=('record each fault and its cause on the shift log; repeated faults point to a recipe or equipment problem.', 'سجّل كل عيب وسببه في سجل الوردية؛ فتكرار العيوب يدل على مشكلة في الوصفة أو المعدات.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('production',
  H('Cooling, reheating and freezing soup (USDA FSIS)', 'تبريد الشوربة وإعادة تسخينها وتجميدها (USDA FSIS)') +
  P('<i>Source: USDA FSIS, Leftovers and Food Safety (US consumer guidance; not an Egyptian requirement). Accessed 17 December 2026.</i>', '<i>المصدر: USDA FSIS، صفحة المتبقيات وسلامة الغذاء (إرشاد استهلاكي أمريكي؛ ليس اشتراطًا مصريًا). تاريخ الاطلاع: 17 ديسمبر 2026.</i>') +
  UL(('Divide a large pot of soup into shallow containers so it reaches 4°C (40°F) quickly; hot food may go straight into the refrigerator or into an ice or cold-water bath first.', 'قسّم قدر الشوربة الكبير إلى أوعية ضحلة ليصل إلى 4°م (40°ف) بسرعة؛ ويجوز وضع الطعام الساخن مباشرة في الثلاجة أو في حمام ثلج أو ماء بارد أولًا.'),
     ('Reheat soups and sauces to a rolling boil and at least 74°C (165°F), checked with a thermometer; cover while reheating.', 'أعد تسخين الشوربات والصلصات حتى الغليان القوي و74°م (165°ف) على الأقل بمقياس حرارة، وغطِّها أثناء التسخين.'),
     ('Frozen soup can be reheated without thawing. Thawed soup is used within 3 to 4 days or refrozen; if it was thawed in cold water or the microwave it must be heated to 165°F before refreezing.', 'يمكن إعادة تسخين الشوربة المجمدة دون إذابة. وتُستعمل الشوربة المذابة خلال 3 إلى 4 أيام أو تُعاد إلى التجميد؛ وإن أُذيبت في ماء بارد أو ميكروويف فيجب تسخينها إلى 74°م (165°ف) قبل إعادة التجميد.')) +
  P('These are FSIS consumer figures. For date marking in a regulated kitchen use FDA Food Code §3-501.17 or your local rule.',
    'هذه أرقام FSIS الاستهلاكية. أما وسم التاريخ في مطبخ خاضع للرقابة فاستعمل البند 3-501.17 من كود FDA أو القاعدة المحلية.'))

EXTRA_QUIZ = [
 (('150 covers × 220 ml. Litres needed (before margin):', '150 غطاءً × 220 مل. اللترات المطلوبة (قبل الهامش):'), ('33 L', '33 لترًا'), [('3.3 L', '3.3 لتر'), ('330 L', '330 لترًا'), ('22 L', '22 لترًا')], ('150 × 0.22.', '150 × 0.22.')),
 (('Hot-held soup should be at:', 'الشوربة المحفوظة ساخنة يجب أن تكون عند:'), ('57°C or above', '57°م أو أكثر'), [('40°C', '40°م'), ('30°C', '30°م'), ('Room temperature', 'حرارة الغرفة')], ('FDA §3-501.16.', 'البند 3-501.16.')),
 (('A blender is filled with hot soup to at most:', 'يُملأ الخلاط بشوربة ساخنة بحد أقصى:'), ('Half, with a vented lid', 'النصف مع غطاء مفتوح الفتحة'), [('The top', 'القمة'), ('Three quarters, sealed', 'ثلاثة أرباع مغلقة'), ('Any level', 'أي مستوى')], ('Steam expands.', 'البخار يتمدد.')),
 (('Reheated soup must reach:', 'الشوربة المعاد تسخينها يجب أن تبلغ:'), ('74°C for 15 s within 2 h', '74°م لمدة 15 ثانية خلال ساعتين'), [('40°C', '40°م'), ('57°C', '57°م'), ('Steaming only', 'تصاعد البخار فقط')], ('§3-403.11.', 'البند 3-403.11.')),
 (('A cold soup such as gazpacho is held at:', 'الشوربة الباردة مثل الغازباتشو تحفظ عند:'), ('5°C or below', '5°م أو أقل'), [('15°C', '15°م'), ('20°C', '20°م'), ('Room temperature', 'حرارة الغرفة')], ('Cold holding.', 'الحفظ البارد.')),
 (('A bisque must be declared for:', 'يجب الإعلان في البيسك عن:'), ('Shellfish (and usually milk and wheat)', 'القشريات (وغالبًا الحليب والقمح)'), [('Nothing', 'لا شيء'), ('Only salt', 'الملح فقط'), ('Only colour', 'اللون فقط')], ('Major allergens.', 'مسببات الحساسية الرئيسية.')),
 (('10 L velouté at 40 g flour per litre needs:', '10 لترات فيلوتيه بمعدل 40 جم دقيق للتر تحتاج:'), ('400 g flour', '400 جم دقيق'), [('40 g', '40 جم'), ('4 kg', '4 كجم'), ('1 kg', '1 كجم')], ('10 × 40.', '10 × 40.')),
]
EXTRA_REFS = [('U.S. Department of Agriculture, FSIS. <i>Leftovers and Food Safety</i>. Accessed 17 December 2026.', 'https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety'),
 ('U.S. FDA. <i>Food Code 2026</i> (§§3-302.13, 3-403.11, 3-501.14, 3-501.16, 3-501.17).', 'https://www.fda.gov/media/194741/download?attachment')]
