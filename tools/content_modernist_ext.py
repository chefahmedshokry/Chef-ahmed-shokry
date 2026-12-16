"""P10a expansion of Section 12 (Modernist Cuisine & Culinary Science). Additive. FDA Food Code 2026 §3-502.11/.12
(reduced-oxygen packaging: HACCP plan to the regulator; cool to 5C in the package, then to 1C within 48 h), §3-501.14,
§3-403.11. Hydrocolloid doses stay 'starting ranges: test and follow the specification'; no new dose figures added."""
from lib import P, TABLE
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('principles', [('State when a modernist technique improves a dish and when it does not.', 'ذكر متى تحسّن التقنية الحديثة الطبق ومتى لا تفعل.'), ('Calculate a dose as a percentage of total liquid weight.', 'حساب جرعة كنسبة من وزن السائل الكلي.')],
  body=P('Worked example: 0.8% of 650 g liquid = 650 × 0.008 = 5.2 g; weigh it on a 0.01 g scale, not by spoon. Record the supplier, batch and date of every additive, and keep specification sheets and allergen declarations on file.',
         'مثال محلول: 0.8% من 650 جم سائل = 650 × 0.008 = 5.2 جم؛ زنها بميزان 0.01 جم لا بالملعقة. سجّل المورد والدفعة وتاريخ كل مادة مضافة واحتفظ بأوراق المواصفات وإقرارات مسببات الحساسية.'),
  miss=[('Using a kitchen scale that reads only to 1 g for 0.3% doses.', 'استخدام ميزان مطبخ يقرأ حتى 1 جم لجرعات 0.3%.'), ('Using an additive that is not permitted in your country.', 'استخدام مادة مضافة غير مسموحة في بلدك.')],
  rec=('test every new technique on a small batch and write the result before putting it on a menu.', 'جرّب كل تقنية جديدة على دفعة صغيرة وسجّل النتيجة قبل إدراجها في القائمة.'))
A('hydrocolloids', [('Choose a hydrocolloid for a target texture.', 'اختيار غروي لقوام مستهدف.'), ('Hydrate it correctly and troubleshoot lumps and weak gels.', 'ترطيبه بصورة صحيحة ومعالجة التكتلات والهلام الضعيف.')],
  body=P('Fine powders are an inhalation hazard: weigh in a draught-free area and wear a mask if the supplier advises it. Agar and gellan gels are typically plant-based; gelatin is animal-derived and must be halal-certified where required.',
         'المساحيق الناعمة خطر استنشاق: زنها في مكان بلا تيارات هواء وارتدِ كمامة إن أوصى المورد. هلامات الأجار والجيلان نباتية عادة؛ أما الجيلاتين فحيواني ويجب أن يكون معتمدًا حلالًا عند الحاجة.'),
  miss=[('Sprinkling powder onto liquid without shear so it forms lumps.', 'نثر المسحوق على السائل دون خلط قوي فيتكتل.'), ('Adding acid before the agent is hydrated.', 'إضافة الحمض قبل ترطيب الغروي.')],
  rec=('premix the powder with a little sugar or oil, disperse with a blender and rest the liquid to remove air.', 'اخلط المسحوق مسبقًا بقليل من السكر أو الزيت وفرّقه بالخلاط واترك السائل ليرتاح لإزالة الهواء.'))
A('spherification', [('Differentiate direct and reverse spherification.', 'التمييز بين التكوير المباشر والعكسي.'), ('Adjust pH and viscosity for reliable spheres.', 'ضبط الأس الهيدروجيني واللزوجة للحصول على كرات موثوقة.')],
  miss=[('Serving direct spheres long after making them: they keep gelling to the centre.', 'تقديم كرات التكوير المباشر بعد وقت طويل فتتجمد حتى المركز.'), ('Skipping the clean-water rinse after a calcium bath.', 'تخطي الشطف بماء نظيف بعد حمام الكالسيوم.')],
  rec=('use reverse spherification when the sphere must wait; use direct when it is served at once.', 'استخدم التكوير العكسي حين يجب أن تنتظر الكرة والمباشر حين تُقدَّم فورًا.'))
A('foams-gels', [('Prepare a siphon espuma, an air and a fluid gel.', 'تحضير إسبوما بالسيفون وهواء وهلام سائل.'), ('Operate pressurised equipment safely.', 'تشغيل المعدات المضغوطة بأمان.')],
  body=P('Siphons: use only the manufacturer’s charger, never exceed the fill line, release pressure before opening and clean all parts after each use. Foams containing cream, egg or dairy are chilled and held at 5°C or below (FDA §3-501.16).',
         'السيفون: استخدم شحنة الشركة المصنعة فقط ولا تتجاوز خط الملء وأفرغ الضغط قبل الفتح ونظّف كل الأجزاء بعد كل استخدام. والرغاوي التي تحتوي كريمة أو بيضًا أو ألبانًا تُبرَّد وتُحفظ عند 5°م أو أقل (البند 3-501.16).'),
  miss=[('Opening a siphon that is still under pressure.', 'فتح سيفون ما زال تحت الضغط.'), ('Putting thick or fibrous mixtures that were not strained into a siphon.', 'وضع خلطات كثيفة أو ليفية غير مصفاة في السيفون.')],
  rec=('strain every base through a fine sieve and test on a small amount before filling the siphon.', 'صفِّ كل قاعدة بمصفاة ناعمة وجرّب على كمية صغيرة قبل ملء السيفون.'))
A('temperature-vacuum', [('Explain why vacuum and sous vide need a HACCP plan.', 'شرح لماذا يحتاج التفريغ والسوس فيد إلى خطة HACCP.'), ('Chill vacuum-packed food correctly.', 'تبريد الأغذية المفرغة بصورة صحيحة.')],
  body=P('FDA Food Code §3-502.11/.12: reduced-oxygen packaging, including sous vide and cook–chill, requires a HACCP plan accepted by the regulator. Cook–chill food is cooled to 5°C in the package and then to 1°C within 48 hours, with limited storage (7 and 30 day options). Confirm the rules and approvals that apply in your country before operating. Dehydration alone does not make raw animal food safe, and ice-bath chilling should be logged with start time and temperature.',
         'قانون FDA البند 3-502.11/.12: التعبئة مخفضة الأكسجين، ومنها السوس فيد والطهي ثم التبريد، تتطلب خطة HACCP مقبولة من الجهة الرقابية. ويُبرَّد طعام الطهي ثم التبريد إلى 5°م داخل العبوة ثم إلى 1°م خلال 48 ساعة مع حدود تخزين (خياري 7 و30 يومًا). تحقق من القواعد والموافقات المطبقة في بلدك قبل التشغيل. والتجفيف وحده لا يجعل الطعام الحيواني النيئ آمنًا، ويُسجَّل التبريد في حمام الثلج بوقت البدء والحرارة.'),
  miss=[('Holding vacuum-packed food at room temperature “to rest”.', 'ترك الطعام المفرغ في حرارة الغرفة «ليرتاح».'), ('Using liquid nitrogen in a sealed container.', 'استخدام النيتروجين السائل في وعاء مغلق.')],
  rec=('do not introduce sous vide or vacuum storage until the HACCP plan, probes, chilling capacity and training are in place.', 'لا تُدخل السوس فيد أو التخزين بالتفريغ قبل جاهزية خطة HACCP والمسابير وسعة التبريد والتدريب.'))
A('troubleshooting', [('Diagnose a failed gel, sphere or foam by changing one variable at a time.', 'تشخيص هلام أو كرة أو رغوة فاشلة بتغيير متغير واحد في كل مرة.')],
  miss=[('Changing dose, pH and temperature at once.', 'تغيير الجرعة والأس الهيدروجيني والحرارة معًا.'), ('Not recording the failed batch.', 'عدم تسجيل الدفعة الفاشلة.')],
  rec=('keep a lab notebook: formula in grams, method, result and photo for every test.', 'احتفظ بدفتر تجارب: التركيبة بالجرامات والطريقة والنتيجة وصورة لكل اختبار.'))

EXTRA_QUIZ = [
 (('0.8% of 650 g liquid is:', '0.8% من 650 جم سائل هي:'), ('5.2 g', '5.2 جم'), [('0.52 g', '0.52 جم'), ('52 g', '52 جم'), ('8 g', '8 جم')], ('650 × 0.008.', '650 × 0.008.')),
 (('Cook–chill in the package must reach 1°C within:', 'الطهي ثم التبريد داخل العبوة يجب أن يبلغ 1°م خلال:'), ('48 hours (after 5°C)', '48 ساعة (بعد 5°م)'), [('48 minutes', '48 دقيقة'), ('7 days', '7 أيام'), ('2 hours', 'ساعتين')], ('FDA §3-502.12 with a HACCP plan.', 'البند 3-502.12 مع خطة HACCP.')),
 (('Sous vide in a restaurant first needs:', 'السوس فيد في مطعم يحتاج أولًا إلى:'), ('A HACCP plan accepted by the regulator', 'خطة HACCP مقبولة من الجهة الرقابية'), [('A new menu', 'قائمة جديدة'), ('A bigger bag', 'كيس أكبر'), ('Nothing', 'لا شيء')], ('§3-502.11/.12.', 'البند 3-502.11/.12.')),
 (('Soy lecithin must be declared because:', 'يجب الإعلان عن ليسيثين الصويا لأنه:'), ('Soy is an allergen', 'الصويا مسبب حساسية'), [('It is a dye', 'صبغة'), ('It is a salt', 'ملح'), ('It is illegal', 'محظور')], ('Declare soy.', 'أعلن عن الصويا.')),
 (('Reverse spherification suits a sphere that:', 'يناسب التكوير العكسي كرة:'), ('Must wait before serving', 'يجب أن تنتظر قبل التقديم'), [('Is served at once only', 'تُقدَّم فورًا فقط'), ('Contains no liquid', 'لا تحتوي سائلًا'), ('Is frozen', 'مجمدة')], ('Gelling stops after rinsing.', 'التجلط يتوقف بعد الشطف.')),
 (('Fine hydrocolloid powders are weighed:', 'تُوزن مساحيق الغرويات الناعمة:'), ('In a draught-free area, avoiding inhalation', 'في مكان بلا تيارات هواء مع تجنب الاستنشاق'), [('In front of a fan', 'أمام مروحة'), ('With a spoon', 'بالملعقة'), ('By eye', 'بالعين')], ('Powder drifts and irritates.', 'المسحوق يتطاير ويهيّج.')),
 (('A siphon must never be:', 'السيفون يجب ألا:'), ('Opened while under pressure', 'يُفتح وهو تحت الضغط'), [('Cleaned after use', 'يُنظَّف بعد الاستخدام'), ('Filled to the line', 'يُملأ حتى الخط'), ('Strained into', 'تصفّى الخلطة إليه')], ('Release pressure first.', 'أفرغ الضغط أولًا.')),
 (('When a gel fails, change:', 'عند فشل الهلام غيّر:'), ('One variable at a time', 'متغيرًا واحدًا في كل مرة'), [('Everything at once', 'كل شيء معًا'), ('Nothing, repeat', 'لا شيء بل كرر'), ('The brand of scale only', 'ماركة الميزان فقط')], ('Record each test.', 'سجّل كل اختبار.')),
]
EXTRA_REFS = []  # FDA Food Code 2026 already cited in page REFS
