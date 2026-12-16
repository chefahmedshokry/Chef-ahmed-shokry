"""Section 17: Professional Production, Quality & Kitchen Systems."""
from lib import t, P, H, UL, OL, NOTE, TABLE

CHAPTERS, RECIPES = [], []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('planning', 'Daily production planning, production sheets and prep lists', 'تخطيط الإنتاج اليومي وأوراق الإنتاج وقوائم التحضير',
 OL(('Take the forecast: covers, events, reservations, sales mix.','خذ التوقعات: الأغطية والمناسبات والحجوزات ومزيج المبيعات.'),('Convert to portions per dish.','حولها إلى حصص لكل طبق.'),('Subtract safe, labelled stock on hand.','اطرح المخزون الآمن المعنون الموجود.'),('Scale standard recipes; allow for measured yield.','وسّع الوصفات القياسية مع العائد المقاس.'),('Sequence by longest lead time and food safety; assign owner and time.','رتب حسب أطول زمن تجهيز وسلامة الغذاء وحدد المسؤول والوقت.')),
 H('Worked example','مثال محسوب'),
 P('Forecast 200 covers; the soup has sold to 30% of covers: 60 portions of 200 ml = 12 L. Add a 5% agreed buffer: 12.6 L. Usable chilled stock in date: 3 L. Produce 9.6 L.','المتوقع 200 غطاء، والشوربة تباع لـ30% منهم: 60 حصة × 200 مل = 12 لترًا. مع هامش متفق 5%: 12.6 لتر. المتاح المبرد الصالح: 3 لترات. المطلوب إنتاجه 9.6 لتر.'),
 TABLE([('Item','الصنف'),('Par','المخزون القياسي'),('On hand','المتاح'),('Make','المطلوب'),('Owner','المسؤول'),('Due','الموعد')], [
  [('Tomato soup','شوربة طماطم'),'12.6 L','3 L','9.6 L',('CDP soup','رئيس محطة الشوربة'),'11:00'],
  [('Demi-glace','ديمي جلاس'),'4 L','1.5 L','2.5 L',('CDP sauce','رئيس محطة الصلصة'),'15:00'],
  [('Diced onion','بصل مكعبات'),'5 kg','1 kg','4 kg',('Commis','كوميه'),'09:30']]))

ch('par-batch', 'Par stock, batch cooking and central production', 'المخزون القياسي والطهي على دفعات والمطبخ المركزي',
 P('Par is the amount needed to cover demand until the next production or delivery, plus a safety margin, limited by shelf life and storage space.','المخزون القياسي هو ما يغطي الطلب حتى الإنتاج أو التوريد التالي مع هامش أمان، مقيدًا بمدة الصلاحية ومساحة التخزين.'),
 UL(('<b>Batch cooking:</b> cook in waves matched to demand, using validated load sizes for each oven or kettle.','<b>الدفعات:</b> اطهُ على موجات توافق الطلب بأحمال محققة لكل فرن أو قدر.'),
    ('<b>Cook–chill:</b> cook, portion into shallow containers, cool within limits, label, hold at 5°C or below, reheat to 74°C.','<b>الطهي والتبريد:</b> اطهُ وقسم في أوانٍ ضحلة وبرد ضمن الحدود وعنون واحفظ عند 5°م أو أقل وأعد التسخين إلى 74°م.'),
    ('<b>Central production:</b> one specification, batch codes, temperature-logged transport, receiving check at the outlet, and a recall route.','<b>المطبخ المركزي:</b> مواصفة واحدة وأكواد دفعات ونقل مسجل الحرارة وفحص استلام بالمنفذ وطريقة سحب.')),
 NOTE('Label: product, batch, production date and time, use-by, allergens, maker.','البطاقة: المنتج والدفعة وتاريخ ووقت الإنتاج وآخر استعمال ومسببات الحساسية ومن أعده.'))

ch('service-styles', 'Banquet, à la carte, buffet, room service and events', 'الولائم والقائمة والبوفيه وخدمة الغرف والمناسبات',
 TABLE([('Style','نمط الخدمة'),('Planning point','نقطة التخطيط'),('Main risk','الخطر الرئيسي'),('Control','الضبط')], [
  [('Banquet','الولائم'),('Function sheet, plating line, timed firing','ورقة المناسبة وخط التغريف وإطلاق موقوت'),('Long holding','طول الحفظ'),('Hot cabinets ≥57°C, plate in small waves','خزائن 57°م فأعلى وتغريف على موجات')],
  [('À la carte','القائمة'),('Station mise en place to par; call system','تحضير المحطة حسب القياسي ونظام النداء'),('Missed allergy','فوات الحساسية'),('Separate marked ticket, one person delivers','طلب معلم منفصل وشخص واحد يوصله')],
  [('Buffet','البوفيه'),('Small dishes, frequent replacement','أوانٍ صغيرة واستبدال متكرر'),('Temperature and contamination','الحرارة والتلوث'),('≥57°C or ≤5°C, separate utensils, labels, log','57°م فأعلى أو 5°م فأقل وأدوات منفصلة وبطاقات وسجل')],
  [('Room service','خدمة الغرف'),('Menu that travels well; delivery time target','قائمة تتحمل النقل وزمن توصيل مستهدف'),('Cooling in transit','البرودة أثناء النقل'),('Covers, hot boxes, checklist at dispatch','أغطية وصناديق حرارية وقائمة عند الخروج')],
  [('Outside catering','التموين الخارجي'),('Site survey: power, water, access','معاينة الموقع: كهرباء وماء ومدخل'),('Transport time and temperature','زمن النقل وحرارته'),('Validated boxes, departure and arrival logs','حاويات محققة وسجل خروج ووصول')]]),
 H('Banquet timing example','مثال توقيت وليمة'),
 P('300 covers, two plating lines, 4 plates per minute per line: 8 per minute, about 38 minutes for one course. If the service window is 20 minutes, add lines or people, or change the dish.','300 ضيف وخطا تغريف بمعدل 4 أطباق في الدقيقة للخط: 8 في الدقيقة أي نحو 38 دقيقة للطبق الواحد. إذا كانت نافذة التقديم 20 دقيقة فزد الخطوط أو الأفراد أو غير الطبق.'))

ch('coordination', 'Service coordination, opening and closing', 'تنسيق الخدمة والفتح والإغلاق',
 TABLE([('Opening','الفتح'),('Closing','الإغلاق')], [
  [('Staff fit and in clean uniform','العاملون لائقون بزي نظيف'),('Cool, label and date all food','تبريد وتعنين وتأريخ كل الطعام')],
  [('Fridge and freezer temperatures logged','تسجيل حرارة البرادات والمجمدات'),('Final temperatures and cooling log complete','اكتمال سجل الحرارة والتبريد')],
  [('Gas, ventilation and safety devices checked','فحص الغاز والشفط وأجهزة السلامة'),('Gas and equipment off as procedure states','إطفاء الغاز والمعدات حسب الإجراء')],
  [('Sanitiser made and concentration tested','تحضير المعقم واختبار تركيزه'),('Clean, sanitise, floors dry, waste out','تنظيف وتعقيم وتجفيف وإخراج المخلفات')],
  [('Tasting and mise en place check','تذوق ومراجعة التحضير'),('Orders sent; handover written','إرسال الطلبيات وكتابة التسليم')]]),
 P('One person runs the pass: reads tickets, calls, times courses together and refuses plates that miss the standard. Kitchen and service agree on modifications, delays and unavailable dishes before guests are told.','شخص واحد يدير الباس: يقرأ الطلبات وينادي ويوحد توقيت الأطباق ويرد ما يخالف المعيار. ويتفق المطبخ والخدمة على التعديلات والتأخير والنواقص قبل إبلاغ الضيف.'))

ch('equipment', 'Equipment management and preventive maintenance', 'إدارة المعدات والصيانة الوقائية',
 P('Keep a register: asset number, maker, model, supplier, manual, warranty, service history. Follow the maker’s intervals and local legal inspections; the table is a planning example only.','احتفظ بسجل: رقم الأصل والصانع والطراز والمورد والدليل والضمان وتاريخ الصيانة. التزم فترات الصانع والفحوص القانونية، والجدول مثال تخطيطي فقط.'),
 TABLE([('Equipment','المعدات'),('Daily user check','فحص يومي'),('Planned service (example)','صيانة مخططة (مثال)')], [
  [('Cold rooms and fridges','البرادات'),('Temperature, door seals, drainage','الحرارة والعزل والصرف'),('Quarterly condenser and seal service','صيانة ربع سنوية للمكثف والعزل')],
  [('Combi oven','الفرن المدمج'),('Door seal, cleaning cycle, probe','العزل ودورة التنظيف والمجس'),('Water filter and descaling per maker','فلتر الماء وإزالة الترسبات حسب الصانع')],
  [('Exhaust hood and ducts','شفاط ومجاري العادم'),('Filters clean, airflow','نظافة الفلاتر وسحب الهواء'),('Specialist duct cleaning by grease load and local fire code','تنظيف متخصص حسب الدهون وكود الحريق')],
  [('Probe thermometers','موازين الحرارة'),('Sanitise; damage check','تعقيم وفحص التلف'),('Ice-point check weekly; calibrate to maker’s method','فحص نقطة الثلج أسبوعيًا ومعايرة')],
  [('Slicers and mixers','الشرائح والعجانات'),('Guards and stop switch','الحواجز ومفتاح الإيقاف'),('Electrical and mechanical check','فحص كهربائي وميكانيكي')]]),
 NOTE('Faulty equipment: isolate, tag “do not use”, report, record. Never defeat a guard or interlock.','المعدة المعطلة: افصلها وعلّق «ممنوع الاستخدام» وأبلغ وسجل. ولا تعطل حاجزًا أو قاطع أمان.'))

ch('quality', 'Quality control, sensory evaluation and plating standards', 'ضبط الجودة والتقييم الحسي ومعايير التقديم',
 P('Quality is conformity to an agreed specification, checked at receiving, preparation, cooking, holding and the pass.','الجودة مطابقة مواصفة متفق عليها، وتفحص عند الاستلام والتحضير والطهي والحفظ والباس.'),
 TABLE([('Sensory point','العنصر الحسي'),('1 – reject','1 مرفوض'),('3 – correct','3 يصحح'),('5 – standard','5 مطابق')], [
  [('Appearance','المظهر'),('Wrong or messy','خاطئ أو مبعثر'),('Small faults','عيوب بسيطة'),('Matches photo','يطابق الصورة')],
  [('Aroma','الرائحة'),('Off or burnt','فاسدة أو محروقة'),('Weak','ضعيفة'),('Clear and typical','واضحة ومميزة')],
  [('Texture','القوام'),('Unsafe or ruined','غير آمن أو تالف'),('Slightly over or under','زائد أو ناقص قليلًا'),('As specified','كالمواصفة')],
  [('Flavour','النكهة'),('Unbalanced or tainted','مختلة أو ملوثة'),('Needs adjustment','تحتاج تعديلًا'),('Balanced','متوازنة')],
  [('Temperature','الحرارة'),('Outside safe limit','خارج الحد الآمن'),('Cooler than ideal','أقل من المثالية'),('On target','على الهدف')]]),
 H('Plating specification','بطاقة التقديم'),
 UL(('Photo, plate code, component weights, placement, sauce volume, garnish, temperature, allergens, time limit on the pass.','صورة وكود الطبق وأوزان المكونات ومواضعها وحجم الصلصة والزينة والحرارة والحساسية وأقصى انتظار على الباس.'),('Taste with a clean spoon each time; never return it.','تذوق بملعقة نظيفة كل مرة ولا تعدها.')))

ch('compliance', 'Recipe compliance and waste monitoring', 'مطابقة الوصفات ومراقبة الهدر',
 P('Check random portions against the recipe: weight, yield, method and photo. Change the recipe formally when the better way is proven; do not let each shift invent its own.','افحص حصصًا عشوائية مقابل الوصفة: الوزن والعائد والطريقة والصورة. وعدل الوصفة رسميًا عند ثبوت الأفضل، ولا تترك كل وردية تبتكر طريقتها.'),
 TABLE([('Waste type','نوع الهدر'),('Example','مثال'),('Action','الإجراء')], [
  [('Spoilage','تلف'),('Expired dairy','ألبان منتهية'),('Par and rotation (FEFO)','المخزون القياسي وأولوية الأقرب انتهاءً')],
  [('Preparation','تحضير'),('Excess trim','تشذيب زائد'),('Yield test and knife training','اختبار العائد والتدريب')],
  [('Overproduction','إنتاج زائد'),('Buffet leftover','فائض البوفيه'),('Forecast and smaller batches','التوقع ودفعات أصغر')],
  [('Plate','أطباق الضيوف'),('Returned garnish or large portion','زينة متروكة أو حصة كبيرة'),('Review portion and design','راجع الحصة والتصميم')]]),
 P('Weigh waste by type for two weeks to set a baseline. Example: 42 kg in week one, 33 kg in week four is a 21% reduction, if covers are comparable; better still, compare grams per cover.','زن الهدر حسب النوع أسبوعين لتحديد خط الأساس. مثال: 42 كجم في الأسبوع الأول و33 في الرابع خفض 21% إذا تقارب الإشغال، والأفضل مقارنة الجرامات لكل غطاء.'))

ch('audits', 'Audits, KPIs and continuous improvement', 'التدقيق ومؤشرات الأداء والتحسين المستمر',
 TABLE([('KPI','المؤشر'),('Definition','التعريف'),('Review','المراجعة')], [
  [('Food cost %','نسبة تكلفة الطعام'),('Cost of food used ÷ food sales','تكلفة الطعام المستهلك ÷ مبيعات الطعام'),('Monthly','شهريًا')],
  [('Waste per cover','الهدر لكل غطاء'),('Waste weight ÷ covers','وزن الهدر ÷ الأغطية'),('Weekly','أسبوعيًا')],
  [('Ticket time','زمن الطلب'),('Order to pass, by course','من الطلب إلى الباس لكل طبق'),('Daily','يوميًا')],
  [('Returned dishes','الأطباق المرتجعة'),('Returns ÷ dishes served × 100','المرتجع ÷ المقدم × 100'),('Weekly','أسبوعيًا')],
  [('Temperature log completion','اكتمال سجل الحرارة'),('Entries done ÷ entries due','المنفذ ÷ المطلوب'),('Daily','يوميًا')],
  [('Corrective actions closed on time','إغلاق الإجراءات في موعدها'),('Closed on time ÷ due','المغلق بموعده ÷ المستحق'),('Monthly','شهريًا')]]),
 H('Audit cycle','دورة التدقيق'),
 OL(('Set scope and checklist.','حدد النطاق والقائمة.'),('Observe, sample records, interview.','لاحظ وافحص السجلات واسأل.'),('Grade findings: critical (fix now), major, minor.','صنف الملاحظات: حرجة (فورًا) وكبرى وصغرى.'),('Find the root cause; assign owner and date.','حدد السبب الجذري والمسؤول والموعد.'),('Verify the fix and update the standard.','تحقق من الإصلاح وحدث المعيار.')),
 P('Plan–Do–Check–Act: test a change on a small scale, measure, then adopt or drop it. Never tune a KPI by weakening a safety control or falsifying a log.','خطط ونفذ وتحقق وصحح: جرب التغيير صغيرًا وقسه ثم اعتمده أو اتركه. ولا تحسن مؤشرًا بإضعاف ضابط سلامة أو تزوير سجل.'))

import content_production_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('Need 80 portions of 150 g, on hand 3 kg safe stock. Make:','المطلوب 80 حصة × 150 جم والمتاح 3 كجم صالحة، أنتج:'), [('12 kg','12 كجم'),('9 kg','9 كجم'),('15 kg','15 كجم')], 1, ('12 kg − 3 kg.','12 − 3 = 9.')),
 (('Hot buffet food is held at:','طعام البوفيه الساخن يحفظ عند:'), [('45°C','45°م'),('57°C or above','57°م أو أعلى'),('Room temperature','حرارة الغرفة')], 1, ('Following the FDA Food Code hot-holding limit; check local law.','وفق حد FDA للحفظ الساخن، وراجع القانون المحلي.')),
 (('240 covers at 6 plates per minute take:','240 طبقًا بمعدل 6 في الدقيقة تستغرق:'), [('40 min','40 دقيقة'),('24 min','24 دقيقة'),('60 min','60 دقيقة')], 0, ('240 ÷ 6.','240 ÷ 6.')),
 (('A broken slicer guard means:','تلف حاجز آلة الشرائح يعني:'), [('Use carefully','استخدمها بحذر'),('Isolate, tag and report','افصلها وعلق بطاقة وأبلغ'),('Remove the guard','أزل الحاجز')], 1, ('Never defeat safety devices.','لا تعطل أجهزة السلامة.')),
]
_DISTRACTOR = [('6 kg','6 كجم'),('Cold at 20°C','بارد عند 20°م'),('15 min','15 دقيقة'),('Use it for one more shift','استخدمه لوردية أخرى')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Builds a production sheet from a forecast','يعد ورقة إنتاج من التوقعات'), ('Calculates par and net production','يحسب المخزون القياسي والإنتاج الصافي'),
             ('Completes opening and closing checks','ينفذ فحوص الفتح والإغلاق'), ('Scores a dish with the sensory scale and corrects it','يقيّم طبقًا حسيًا ويصححه'),
             ('Records waste by type','يسجل الهدر حسب النوع'), ('Writes a finding with cause, owner and date','يكتب ملاحظة تدقيق بالسبب والمسؤول والموعد')]
REFS = [('U.S. FDA. <i>Food Code 2026</i>.', 'https://www.fda.gov/media/194741/download?attachment'),
        ('FAO/WHO Codex. <i>General Principles of Food Hygiene</i> (CXC 1-1969).', 'https://openknowledge.fao.org/handle/20.500.14283/cc6125en'),
        ('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1')]
REFS += X.EXTRA_REFS
