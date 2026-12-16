"""P7b expansion of Section 17 (Production, Quality & Kitchen Systems). Additive.
FDA Food Code 2026: §3-501.14 cooling, §3-501.16 holding, §3-501.17 date marking, §3-501.19 time as a public
health control, §3-403.11 reheating, §3-502.11/.12 reduced-oxygen packaging / cook-chill (HACCP plan; cool to 5C
in package then 1C within 48 h)."""
from lib import P, TABLE
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('planning', [('Build a production sheet from a forecast.', 'بناء ورقة إنتاج من التوقعات.'), ('Calculate net production after stock on hand.', 'حساب صافي الإنتاج بعد المخزون المتوفر.')],
  miss=[('Producing from habit instead of the forecast.', 'الإنتاج بالعادة لا بالتوقعات.'), ('Counting stock that is out of date.', 'احتساب مخزون منتهي.')],
  rec=('start each day by checking date marks (7-day maximum from Day 1 under FDA Food Code §3-501.17) and discard items past them before you plan.', 'ابدأ كل يوم بفحص علامات التاريخ (حد أقصى 7 أيام من اليوم الأول وفق البند 3-501.17) وأتلف ما تجاوزها قبل التخطيط.'))
A('par-batch', [('Set a par level and size batches to demand.', 'ضبط مستوى المخزون المرجعي وتحجيم الدفعات حسب الطلب.'), ('Apply cook–chill controls.', 'تطبيق ضوابط الطهي ثم التبريد.')],
  body=P('Cook–chill and sous vide count as reduced-oxygen packaging: the FDA Food Code (§3-502.11/.12) requires a HACCP plan accepted by the regulator, cooling to 5°C in the package and then to 1°C within 48 hours, and limits storage (7 and 30 day options). Confirm the rules and approvals that apply in your country before operating.',
         'يُعدّ الطهي ثم التبريد والسوس فيد تعبئة مخفضة الأكسجين: يتطلب قانون FDA (البند 3-502.11/.12) خطة HACCP مقبولة من الجهة الرقابية والتبريد إلى 5°م داخل العبوة ثم إلى 1°م خلال 48 ساعة مع حدود تخزين (خياري 7 و30 يومًا). تحقق من القواعد والموافقات المطبقة في بلدك قبل التشغيل.') +
       P('Cooling: 57°C to 21°C within 2 hours and to 5°C within 6 hours in total (§3-501.14); reheat to 74°C for 15 seconds within 2 hours (§3-403.11).',
         'التبريد: من 57°م إلى 21°م خلال ساعتين وإلى 5°م خلال 6 ساعات إجمالًا (البند 3-501.14)؛ وإعادة التسخين إلى 74°م لمدة 15 ثانية خلال ساعتين (البند 3-403.11).'),
  miss=[('Cooking one huge batch that cannot cool in time.', 'طهي دفعة ضخمة لا تبرد في الوقت.'), ('Unlabelled central-production containers.', 'أوعية إنتاج مركزي بلا ملصق.')],
  rec=('size batches to the cooling capacity of your blast chiller or ice bath, not to the pot size.', 'حجّم الدفعات حسب سعة المبرد السريع أو حمام الثلج لا حسب حجم القدر.'))
A('service-styles', [('Compare the risks and controls of banquet, buffet and room service.', 'مقارنة مخاطر وضوابط الولائم والبوفيه وخدمة الغرف.'), ('Calculate plating time for a banquet.', 'حساب زمن التقديم في وليمة.')],
  body=P('Hot buffet food is held at 57°C or above and cold food at 5°C or below (FDA Food Code §3-501.16). Where food is displayed without temperature control, use a written time limit of 4 hours from removal from control (§3-501.19) and discard afterwards. Provide serving utensils for each dish and protect food from guests’ breath and hands.',
         'يحفظ الطعام الساخن في البوفيه عند 57°م أو أكثر والبارد عند 5°م أو أقل (قانون FDA البند 3-501.16). وإذا عُرض الطعام بلا ضبط حرارة فاستخدم حدًا زمنيًا مكتوبًا 4 ساعات من خروجه من الضبط (البند 3-501.19) ثم أتلفه. وفّر أدوات تقديم لكل صنف واحمِ الطعام من تنفس الضيوف وأيديهم.'),
  miss=[('Refilling a buffet dish by topping up old food with new.', 'ملء طبق البوفيه بإضافة طعام جديد فوق القديم.'), ('Forgetting allergen cards at the buffet.', 'نسيان بطاقات مسببات الحساسية في البوفيه.')],
  rec=('replace a buffet dish with a fresh one rather than topping up, and log the temperature at set times.', 'استبدل طبق البوفيه بآخر جديد بدل الإضافة فوقه وسجّل الحرارة في أوقات محددة.'))
A('coordination', [('Run the pass and time courses together.', 'إدارة منفذ الخدمة وتوقيت الأطباق معًا.'), ('Complete opening and closing checklists.', 'إكمال قوائم الافتتاح والإغلاق.')],
  miss=[('Letting plates leave the pass that miss the standard.', 'تسريب أطباق دون المعيار من المنفذ.'), ('Telling guests about delays before agreeing with the kitchen.', 'إبلاغ الضيف بالتأخير قبل الاتفاق مع المطبخ.')],
  rec=('use a fixed call sequence (fire, hold, away) so everyone hears the same words.', 'استخدم تسلسل نداء ثابتًا (ابدأ، انتظر، أرسل) ليسمع الجميع الكلمات نفسها.'))
A('equipment', [('Keep an equipment register and a maintenance plan.', 'حفظ سجل معدات وخطة صيانة.'), ('Isolate and report faulty equipment.', 'عزل المعدات المعطلة والإبلاغ عنها.')],
  miss=[('Using faulty equipment “just for tonight”.', 'استخدام معدات معطلة «لهذه الليلة فقط».'), ('Not calibrating thermometers.', 'عدم معايرة موازين الحرارة.')],
  rec=('calibrate probes by the ice-point method (0°C) at the start of each shift and record it; replace one that cannot be adjusted.', 'عاير المسابير بطريقة نقطة الثلج (0°م) عند بداية كل وردية وسجّل ذلك؛ واستبدل ما لا يمكن ضبطه.'))
A('quality', [('Score a dish with a 1–5 sensory scale.', 'تقييم طبق بمقياس حسي من 1 إلى 5.'), ('Write a plating specification.', 'كتابة مواصفة تقديم.')],
  miss=[('Tasting from the pot with a used spoon.', 'التذوق من القدر بملعقة مستعملة.'), ('Standards that exist only in someone’s head.', 'معايير في رأس شخص واحد فقط.')],
  rec=('calibrate the team monthly: everyone scores the same plate and the differences are discussed.', 'عايرِ الفريق شهريًا: يقيّم الجميع الطبق نفسه وتناقش الفروق.'))
A('compliance', [('Check recipe compliance by random sampling.', 'فحص الالتزام بالوصفة بالعينات العشوائية.'), ('Measure waste per cover.', 'قياس الهدر لكل غطاء.')],
  body=P('Waste per cover = waste weight ÷ covers. Example: 33 kg on 1,100 covers = 30 g per cover; compare weeks on this basis, not on raw weight.',
         'الهدر لكل غطاء = وزن الهدر ÷ الأغطية. مثال: 33 كجم على 1,100 غطاء = 30 جم للغطاء؛ قارن الأسابيع بهذا الأساس لا بالوزن الخام.'),
  miss=[('Changing a recipe informally on one shift.', 'تغيير الوصفة بشكل غير رسمي في وردية واحدة.'), ('Not recording the reason for waste.', 'عدم تسجيل سبب الهدر.')],
  rec=('weigh waste on the same scale and in the same categories every week.', 'زن الهدر بالميزان نفسه وبالفئات نفسها كل أسبوع.'))
A('audits', [('Plan and run a kitchen audit.', 'تخطيط وتنفيذ تدقيق للمطبخ.'), ('Use Plan–Do–Check–Act for improvements.', 'استخدام دورة خطط–نفّذ–افحص–حسّن.')],
  miss=[('Fixing the symptom without the cause.', 'إصلاح العَرَض دون السبب.'), ('Closing a finding without verifying it.', 'إغلاق ملاحظة دون التحقق.')],
  rec=('keep a corrective-action log with owner, date and verification, and review open items every week.', 'احتفظ بسجل إجراءات تصحيحية بالمسؤول والتاريخ والتحقق وراجع المفتوح أسبوعيًا.'))

EXTRA_QUIZ = [
 (('A cook–chill product must cool to 5°C in the package and then to:', 'منتج الطهي ثم التبريد يبرّد إلى 5°م داخل العبوة ثم إلى:'), ('1°C within 48 hours', '1°م خلال 48 ساعة'), [('10°C within a week', '10°م خلال أسبوع'), ('20°C within 2 hours', '20°م خلال ساعتين'), ('0°C within 5 minutes', '0°م خلال 5 دقائق')], ('FDA §3-502.12 (HACCP plan needed).', 'البند 3-502.12 (تلزم خطة HACCP).')),
 (('Waste: 33 kg on 1,100 covers. Per cover:', 'هدر 33 كجم على 1,100 غطاء. للغطاء:'), ('30 g', '30 جم'), [('3 g', '3 جم'), ('300 g', '300 جم'), ('33 g', '33 جم')], ('33,000 ÷ 1,100.', '33,000 ÷ 1,100.')),
 (('Unrefrigerated display food: written time limit at most:', 'طعام معروض دون تبريد: الحد الزمني المكتوب على الأكثر:'), ('4 hours', '4 ساعات'), [('8 hours', '8 ساعات'), ('Until sold out', 'حتى النفاد'), ('12 hours', '12 ساعة')], ('§3-501.19.', 'البند 3-501.19.')),
 (('Reheated leftovers must reach:', 'المتبقي المعاد تسخينه يجب أن يبلغ:'), ('74°C for 15 s within 2 h', '74°م لمدة 15 ثانية خلال ساعتين'), [('50°C', '50°م'), ('57°C only', '57°م فقط'), ('Warm to touch', 'دافئ باللمس')], ('§3-403.11.', 'البند 3-403.11.')),
 (('The prepared ready-to-eat food date-mark limit is:', 'حد تأريخ الطعام الجاهز للأكل المحضّر:'), ('7 days at 5°C with Day 1 as preparation day', '7 أيام عند 5°م واليوم الأول يوم التحضير'), [('14 days', '14 يومًا'), ('1 month', 'شهر'), ('No limit', 'بلا حد')], ('§3-501.17.', 'البند 3-501.17.')),
 (('A PDCA cycle tests a change:', 'دورة PDCA تختبر التغيير:'), ('Small first, measure, then adopt or drop', 'صغيرًا أولًا ثم تقيس ثم تعتمد أو تترك'), [('Everywhere at once', 'في كل مكان دفعة واحدة'), ('Without measuring', 'دون قياس'), ('Only on paper', 'على الورق فقط')], ('Plan–Do–Check–Act.', 'خطط–نفّذ–افحص–حسّن.')),
 (('Probe calibration by ice point should read:', 'معايرة المسبار بنقطة الثلج يجب أن تقرأ:'), ('0°C', '0°م'), [('5°C', '5°م'), ('10°C', '10°م'), ('100°C', '100°م')], ('Adjust or replace if not.', 'اضبطه أو استبدله.')),
 (('A buffet dish is best refreshed by:', 'أفضل طريقة لتجديد طبق البوفيه:'), ('Replacing it with a fresh dish', 'استبداله بطبق جديد'), [('Topping up the old food', 'الإضافة فوق القديم'), ('Mixing old and new', 'خلط القديم بالجديد'), ('Leaving it empty', 'تركه فارغًا')], ('Do not mix batches.', 'لا تخلط الدفعات.')),
]
EXTRA_REFS = []
