"""Phase P1 expansion of Section 14 (Food Safety). Adds learning objectives, terminology, practical
applications, common mistakes and chef recommendations to existing chapters WITHOUT removing any
existing block. Every figure marked FDA is checked against the FDA Food Code 2026 text
(https://www.fda.gov/media/194741/download?attachment, published 2026-09-30)."""
from lib import t, P, H, UL, OL, NOTE, TABLE

def objectives(*items):
    return H('Learning objectives', 'أهداف التعلم') + UL(*items)

def mistakes(*items):
    return H('Common mistakes', 'الأخطاء الشائعة') + UL(*items)

def advice(en, ar):
    return NOTE('<b>Professional recommendation:</b> ' + en, '<b>توصية مهنية:</b> ' + ar)

OBJ = {}
EXT = {}

# ---------------------------------------------------------------- 1. hazards
OBJ['hazards'] = objectives(
    ('Define food safety, food hygiene, hazard and risk, and explain how they differ.', 'تعريف سلامة الغذاء وصحة الغذاء والخطر والمخاطرة وشرح الفرق بينها.'),
    ('Classify a hazard as biological, chemical, physical or allergenic and name one control for each.', 'تصنيف الخطر إلى بيولوجي أو كيميائي أو فيزيائي أو مسبب حساسية وذكر ضابط لكل نوع.'),
    ('Distinguish prerequisite programmes from critical control points.', 'التمييز بين البرامج التمهيدية ونقاط التحكم الحرجة.'),
    ('Use the WHO Five Keys in a shift briefing.', 'استخدام المفاتيح الخمسة لمنظمة الصحة العالمية في إيجاز الوردية.'))
EXT['hazards'] = (
    H('Professional terminology', 'المصطلحات المهنية') +
    TABLE([('Term', 'المصطلح'), ('Arabic', 'العربية'), ('Meaning in the kitchen', 'المعنى في المطبخ')], [
        [('TCS food (time/temperature control for safety food)', 'TCS food'), ('أغذية تحتاج إلى ضبط الزمن والحرارة لسلامتها (TCS)',), ('Food that can support rapid growth of pathogens or toxin formation, so it needs time and temperature limits.', 'غذاء قد يدعم نمو الممرضات أو تكوّن السموم بسرعة، فيحتاج إلى حدود للزمن والحرارة.')],
        [('Prerequisite programme (PRP)', 'Prerequisite programme (PRP)'), ('برنامج تمهيدي',), ('Basic conditions: hygiene, cleaning, pest control, supplier approval, training.', 'ظروف أساسية: النظافة والتنظيف ومكافحة الآفات واعتماد الموردين والتدريب.')],
        [('Critical control point (CCP)', 'Critical control point (CCP)'), ('نقطة التحكم الحرجة',), ('A step where control is essential to prevent or remove a significant hazard.', 'خطوة يكون التحكم فيها أساسيًا لمنع خطر مهم أو إزالته.')],
        [('Critical limit', 'Critical limit'), ('الحد الحرج',), ('The minimum or maximum value that separates safe from unsafe at a CCP.', 'القيمة الدنيا أو القصوى الفاصلة بين الآمن وغير الآمن عند نقطة حرجة.')],
        [('Verification', 'Verification'), ('التحقق',), ('Checks that the system is working as planned: record review, probe calibration, audits.', 'فحوص تؤكد أن النظام يعمل كما خُطط: مراجعة السجلات ومعايرة المسبار والمراجعات.')],
        [('Validation', 'Validation'), ('التحقق من الصلاحية',), ('Evidence that a control measure, properly applied, can achieve the intended result.', 'دليل على أن إجراء التحكم إذا طُبّق جيدًا يحقق النتيجة المقصودة.')],
        [('Corrective action', 'Corrective action'), ('الإجراء التصحيحي',), ('What is done when a limit is missed: deal with the food, then fix the cause.', 'ما يُفعل عند تجاوز الحد: التعامل مع الغذاء ثم معالجة السبب.')],
    ]) +
    H('Practical application: hazard walk-through of a chicken Caesar salad', 'تطبيق عملي: تتبع المخاطر في سلطة سيزر بالدجاج') +
    TABLE([('Component', 'المكوّن'), ('Main hazards', 'أهم المخاطر'), ('Control', 'الضابط')], [
        [('Raw chicken', 'الدجاج النيئ'), ('<i>Salmonella</i>, <i>Campylobacter</i>; cross-contamination', '<i>Salmonella</i> و<i>Campylobacter</i> والتلوث المتبادل'), ('Separate storage and boards; cook to 74°C', 'تخزين وألواح منفصلة والطهي حتى 74°م')],
        [('Lettuce', 'الخس'), ('Pathogens on raw produce', 'ممرضات على الخضراوات النيئة'), ('Approved source; wash and store separately from raw meat', 'مصدر معتمد وغسل وتخزين منفصل عن اللحوم النيئة')],
        [('Dressing', 'التتبيلة'), ('Raw egg; fish (anchovy) allergen', 'بيض نيئ؛ مسبب حساسية السمك (الأنشوجة)'), ('Pasteurised egg; allergen matrix', 'بيض مبستر ومصفوفة مسببات الحساسية')],
        [('Croutons and cheese', 'الخبز المحمص والجبن'), ('Gluten, milk, egg allergens', 'مسببات الجلوتين والحليب والبيض'), ('Declare on the menu and in the matrix', 'الإعلان في القائمة والمصفوفة')],
    ]) +
    P('Judge priority by <b>likelihood and severity</b>. A likely hazard with a severe outcome (for example <i>Listeria</i> in chilled ready-to-eat food for pregnant guests) needs stronger control than an unlikely, mild one.',
      'رتّب الأولوية بحسب <b>الاحتمال والشدة</b>. الخطر المحتمل شديد الأثر (مثل <i>Listeria</i> في أغذية مبردة جاهزة لضيوف حوامل) يحتاج ضبطًا أقوى من خطر ضعيف الاحتمال خفيف الأثر.') +
    mistakes(
        ('Confusing cleaning with sanitizing (see the cleaning chapter).', 'الخلط بين التنظيف والتطهير (انظر فصل التنظيف).'),
        ('Treating gloves or a certificate as a substitute for daily controls.', 'اعتبار القفازات أو الشهادة بديلًا عن الضوابط اليومية.'),
        ('Judging safety by smell, taste or appearance.', 'الحكم على السلامة بالرائحة أو الطعم أو المظهر.'),
        ('Naming everything a CCP, so real CCPs lose attention.', 'تسمية كل شيء نقطة حرجة فتضيع الأهمية عن النقاط الحقيقية.')) +
    advice('make probes, sanitizer test strips, labels and logs part of mise en place, checked before the first order, not after an inspection.',
           'اجعل المسابير وشرائط اختبار المطهر والملصقات والسجلات جزءًا من التجهيز المسبق، وتُفحص قبل أول طلب لا بعد التفتيش.'))

# ---------------------------------------------------------------- 2. microbiology
OBJ['microbiology'] = objectives(
    ('Explain how food, acidity, time, temperature, oxygen and moisture affect bacterial growth.', 'شرح تأثير الغذاء والحموضة والزمن والحرارة والأكسجين والرطوبة في نمو البكتيريا.'),
    ('Distinguish infection, preformed toxin and toxin-mediated illness.', 'التمييز بين العدوى والسم المتكوّن مسبقًا والمرض الناتج عن سم يُنتج داخل الأمعاء.'),
    ('Match the main foodborne organisms to their usual kitchen sources and controls.', 'مطابقة أهم الكائنات الممرضة بمصادرها المعتادة في المطبخ وضوابطها.'),
    ('Identify higher-risk consumers and respond professionally to an illness complaint.', 'تحديد المستهلكين الأعلى خطورة والاستجابة المهنية لشكوى مرضية.'))
EXT['microbiology'] = (
    H('Infection, preformed toxin and toxin-mediated illness', 'العدوى والسم المتكوّن مسبقًا والمرض بسم داخل الأمعاء') +
    UL(('<b>Infection:</b> live organisms in the food cause illness (<i>Salmonella</i>, norovirus). Cooking and hygiene control them.', '<b>عدوى:</b> كائنات حية في الغذاء تسبب المرض (<i>Salmonella</i> ونوروفيروس). يضبطها الطهي والنظافة.'),
       ('<b>Preformed toxin:</b> bacteria make a toxin in the food (<i>Staphylococcus aureus</i>, emetic <i>Bacillus cereus</i>). The toxin can survive reheating, so reheating does not make mishandled food safe.', '<b>سم متكوّن مسبقًا:</b> تنتج البكتيريا سمًا في الغذاء (<i>Staphylococcus aureus</i> و<i>Bacillus cereus</i> المسبب للقيء). قد يقاوم السم إعادة التسخين، فلا تجعل إعادة التسخين الغذاء سيئ التداول آمنًا.'),
       ('<b>Toxin-mediated infection:</b> <i>Clostridium perfringens</i> survives cooking as spores, multiplies in slowly cooled food and produces toxin in the gut.', '<b>مرض بسم داخل الأمعاء:</b> تنجو <i>Clostridium perfringens</i> من الطهي على هيئة أبواغ وتتكاثر في الطعام البطيء التبريد وتنتج السم في الأمعاء.')) +
    H('Time and temperature in practice', 'الزمن والحرارة في التطبيق') +
    P('The FDA Food Code holds TCS food at 5°C or below (cold) or 57°C or above (hot). Between these limits most pathogenic bacteria can grow, so every minute outside them counts. Record when food leaves temperature control, and treat a spore-former as the reason cooling must be fast.',
      'يحفظ قانون FDA الأغذية TCS عند 5°م أو أقل (بارد) أو 57°م أو أكثر (ساخن). وبين الحدين تستطيع أغلب البكتيريا الممرضة النمو، لذلك تُحتسب كل دقيقة خارجهما. سجّل وقت خروج الغذاء من الضبط الحراري، واعتبر مكونات الأبواغ سببًا لضرورة التبريد السريع.') +
    H('Higher-risk consumers', 'المستهلكون الأعلى خطورة') +
    P('Young children, older adults, pregnant women and people with weakened immune systems can become seriously ill from smaller doses. The FDA Food Code calls them highly susceptible populations and restricts raw or undercooked animal foods for them. In a hospital, nursery or care kitchen, apply the stricter rules.',
      'قد يمرض الأطفال الصغار وكبار السن والحوامل وضعاف المناعة مرضًا شديدًا بجرعات أصغر. ويسميهم قانون FDA الفئات شديدة التأثر، ويقيّد تقديم الأغذية الحيوانية النيئة أو غير تامة الطهي لهم. في مطابخ المستشفيات والحضانات ودور الرعاية طبّق القواعد الأشد.') +
    H('Practical application: cooling a 20 L batch of lamb stew', 'تطبيق عملي: تبريد دفعة يخنة لحم 20 لترًا') +
    OL(('Divide into shallow pans so the food depth is no more than 5 cm (2 in); a 2-inch depth is one cooling method listed in the FDA Food Code.', 'قسّمها إلى أوانٍ ضحلة بحيث لا يزيد عمق الطعام على 5 سم (بوصتين)؛ وعمق بوصتين من طرق التبريد المذكورة في قانون FDA.'),
       ('Start the clock when the stew is at 57°C. It must reach 21°C within 2 hours and 5°C within 6 hours in total.', 'ابدأ احتساب الوقت عند 57°م. يجب أن تبلغ 21°م خلال ساعتين و5°م خلال 6 ساعات إجمالًا.'),
       ('Stir over an ice-water bath, probe the centre, and log time and temperature at the start, at 2 hours and at the end.', 'قلّب فوق حمام ماء وثلج، وقِس المركز بالمسبار، وسجّل الزمن والحرارة عند البداية وعند ساعتين وعند النهاية.'),
       ('If the 2-hour limit is missed, act under the corrective action in your HACCP plan; do not simply refrigerate and hope.', 'إن فات حد الساعتين فنفّذ الإجراء التصحيحي في خطة الهاسب، ولا تكتفِ بوضعه في الثلاجة.')) +
    mistakes(
        ('Cooling a full stockpot in the cold room; the centre stays warm for hours.', 'تبريد قدر ممتلئ داخل غرفة التبريد فيبقى مركزه دافئًا ساعات.'),
        ('Leaving cooked rice at room temperature for service later.', 'ترك الأرز المطهو في حرارة الغرفة لخدمة لاحقة.'),
        ('Washing raw poultry in the sink, which splashes bacteria around the kitchen.', 'غسل الدواجن النيئة في الحوض فتتناثر البكتيريا في المطبخ.'),
        ('Believing that reheating always repairs poor handling.', 'الاعتقاد أن إعادة التسخين تصلح دائمًا سوء التداول.')) +
    advice('write the cooling plan for each large-batch recipe (pan size, ice bath, time checks) on the recipe card so any cook can follow it.',
           'اكتب خطة التبريد لكل وصفة كبيرة الدفعة (حجم الأواني وحمام الثلج ومواعيد القياس) على بطاقة الوصفة ليتبعها أي طباخ.'))

# ---------------------------------------------------------------- 3. chemical-physical
OBJ['chemical-physical'] = objectives(
    ('Store, label and use kitchen chemicals so they cannot contaminate food.', 'تخزين مواد المطبخ الكيميائية وتعليمها واستخدامها بحيث لا تلوث الغذاء.'),
    ('Recognise natural toxins that need specific controls.', 'التعرف على السموم الطبيعية التي تحتاج ضوابط خاصة.'),
    ('Apply physical hazard controls and the glass-breakage procedure.', 'تطبيق ضوابط الأخطار الفيزيائية وإجراء كسر الزجاج.'))
EXT['chemical-physical'] = (
    H('Chemical handling rules', 'قواعد التعامل مع الكيماويات') +
    UL(('Never mix chlorine bleach with acids or with other cleaners; toxic gases can form. Use one product at a time, as labelled.', 'لا تخلط مبيض الكلور بالأحماض أو بمنظفات أخرى؛ فقد تتكون غازات سامة. استخدم منتجًا واحدًا في كل مرة حسب الملصق.'),
       ('Sanitizer that is too strong is itself a hazard: dilute exactly as labelled and check with test strips.', 'المطهر الأقوى من اللازم خطر بذاته: خفّف تمامًا حسب الملصق وتحقق بشرائط الاختبار.'),
       ('Label any decanted chemical with its name and hazard; keep safety data sheets where staff can reach them.', 'علّم أي مادة منقولة باسمها وخطرها واحتفظ بصحائف بيانات السلامة في متناول العاملين.'),
       ('Train staff on spills and first aid before they use a chemical, and record the training.', 'درّب العاملين على الانسكاب والإسعاف قبل استخدام المادة وسجّل التدريب.')) +
    H('Physical hazard controls by area', 'ضوابط الخطر الفيزيائي حسب المنطقة') +
    TABLE([('Area', 'المنطقة'), ('Control', 'الضابط')], [
        [('Dry store and receiving', 'المخزن الجاف والاستلام'), ('Open cartons away from the food area; check for staples, tape and wood splinters.', 'فتح الكراتين بعيدًا عن منطقة الغذاء وفحص الدبابيس والشريط والشظايا الخشبية.')],
        [('Preparation', 'التحضير'), ('Sieve flour and sugar; check bones in fish and poultry; inspect blades before and after service.', 'نخل الدقيق والسكر وفحص العظام في الأسماك والدواجن وتفقد الشفرات قبل الخدمة وبعدها.')],
        [('Service', 'الخدمة'), ('Use brightly coloured dressings; no glass for ice scooping; report any breakage.', 'استخدام ضمادات زاهية اللون؛ لا زجاج لغرف الثلج؛ الإبلاغ عن أي كسر.')],
    ]) +
    mistakes(
        ('Storing chemicals above food or in drink bottles.', 'تخزين الكيماويات فوق الغذاء أو في زجاجات مشروبات.'),
        ('Using a metal scourer that sheds fibres into a pan.', 'استخدام سلك جلي معدني يتساقط في الأواني.'),
        ('Continuing service after glass breaks near open food.', 'متابعة الخدمة بعد كسر زجاج قرب غذاء مكشوف.')) +
    advice('keep one reviewed chemical list (product, use, dilution, contact time, hazard) and remove any product not on it.',
           'احتفظ بقائمة كيماويات واحدة مراجعة (المنتج والاستخدام والتخفيف وزمن التلامس والخطر) وأزل أي منتج ليس عليها.'))

# ---------------------------------------------------------------- 4. allergens
OBJ['allergens'] = objectives(
    ('Explain why cooking and removing an ingredient do not make a dish allergen-safe.', 'شرح لماذا لا يجعل الطهي ونزع مكوّن الطبق آمنًا لمن لديه حساسية.'),
    ('Identify hidden allergen sources and cross-contact routes.', 'تحديد مصادر مسببات الحساسية الخفية ومسارات الانتقال العرضي.'),
    ('Maintain an allergen matrix and carry out the service procedure.', 'إعداد مصفوفة مسببات الحساسية وتنفيذ إجراء الخدمة.'))
EXT['allergens'] = (
    H('Cross-contact', 'الانتقال العرضي لمسبب الحساسية') +
    P('<b>Cross-contact</b> is the unintended transfer of an allergen from one food to another through hands, utensils, surfaces or shared oil. FDA guidance uses this term for allergens and keeps cross-contamination for microbes and chemicals. A shared fryer, a floured board or a tasting spoon is enough.',
      '<b>الانتقال العرضي</b> هو انتقال غير مقصود لمسبب الحساسية من غذاء إلى آخر عبر اليدين أو الأدوات أو الأسطح أو الزيت المشترك. ويستخدم إرشاد FDA هذا المصطلح للمسببات ويترك التلوث المتبادل للميكروبات والكيماويات. يكفي قلاية مشتركة أو لوح مرشوش بالدقيق أو ملعقة تذوق.') +
    H('Hidden sources to check', 'مصادر خفية يجب فحصها') +
    UL(('Stocks, bouillon and sauces: celery, gluten, milk, soy, fish.', 'المرق ومكعباته والصلصات: كرفس وجلوتين وحليب وصويا وسمك.'),
       ('Caesar dressing and Worcestershire-type sauces: fish and egg.', 'تتبيلة سيزر والصلصات من نوع ورسستر: سمك وبيض.'),
       ('Pesto, praline and nut oils: tree nuts and peanuts.', 'البيستو والبرالين وزيوت المكسرات: مكسرات وفول سوداني.'),
       ('Tahini, hummus, dukkah and za’atar mixes: sesame, and often nuts; always check the actual product.', 'الطحينة والحمص والدقة وخلطات الزعتر: سمسم وغالبًا مكسرات؛ افحص المنتج الفعلي دائمًا.'),
       ('Soy sauce, batters and breadcrumbs: wheat and soy.', 'صلصة الصويا والعجائن والبقسماط: قمح وصويا.'),
       ('Shared frying oil and dusting flour.', 'زيت القلي المشترك ودقيق التغبير.')) +
    H('Gluten-free claims', 'ادعاءات خلو الغذاء من الجلوتين') +
    P('The Codex standard for gluten-free foods (CXS 118-1979) sets a limit of 20 mg/kg gluten in the food as sold or distributed; EU rules use the same figure. A kitchen using shared surfaces and fryers should not claim “gluten-free” without a validated procedure. Check the rule where you operate.',
      'يضع معيار الدستور الغذائي (كودكس) للأغذية الخالية من الجلوتين (CXS 118-1979) حدًا قدره 20 ملجم/كجم جلوتين في الغذاء كما يُباع أو يُوزع، وتستخدم قواعد الاتحاد الأوروبي الرقم نفسه. والمطبخ ذو الأسطح والقلايات المشتركة لا ينبغي أن يدّعي «خالٍ من الجلوتين» دون إجراء متحقق منه. راجع القاعدة في بلد التشغيل.') +
    H('Allergen matrix', 'مصفوفة مسببات الحساسية') +
    P('List every dish in rows and every allergen in columns, marking “contains” and “may be present by cross-contact”. Review it with every recipe, menu or supplier change, and re-read labels at each delivery, because formulations change.',
      'اكتب كل طبق في صف وكل مسبب في عمود، وعلّم «يحتوي» و«قد يوجد بالانتقال العرضي». راجعها مع كل تغيير في الوصفة أو القائمة أو المورد، وأعد قراءة الملصقات عند كل توريد لأن التركيبات تتغير.') +
    H('Recognise a severe reaction', 'التعرف على تفاعل شديد') +
    P('Swelling of the lips or face, hives, wheeze or difficulty breathing, vomiting, dizziness or collapse: call emergency services at once, follow your first-aid plan, and keep the packaging and recipe for the medical team.',
      'تورم الشفتين أو الوجه أو الطفح أو الصفير وصعوبة التنفس أو القيء أو الدوخة أو الإغماء: اتصل بالطوارئ فورًا، واتبع خطة الإسعاف، واحتفظ بالعبوة والوصفة للفريق الطبي.') +
    mistakes(
        ('Scraping the nuts off a dessert and serving it.', 'كشط المكسرات عن حلوى وتقديمها.'),
        ('Telling a guest “I think it is fine”.', 'قول «أظن أنه لا بأس» للضيف.'),
        ('Using the same tongs or fryer oil for allergen-free orders.', 'استخدام الملقط أو زيت القلي نفسه لطلبات خالية من المسبب.'),
        ('Not updating the matrix after a supplier change.', 'عدم تحديث المصفوفة بعد تغيير المورد.')) +
    advice('give one senior person the authority to say “we cannot make this safely” without commercial pressure, and record each allergy order end to end.',
           'امنح مسؤولًا واحدًا كبيرًا سلطة قول «لا يمكننا إعداده بأمان» دون ضغط تجاري، وسجّل كل طلب حساسية من البداية للنهاية.'))

# ---------------------------------------------------------------- 5. hygiene
OBJ['hygiene'] = objectives(
    ('Perform handwashing to the FDA standard and name the moments it is required.', 'غسل اليدين وفق معيار FDA وتسمية المواقف التي يلزم فيها.'),
    ('Use gloves and utensils correctly around ready-to-eat food.', 'استخدام القفازات والأدوات استخدامًا صحيحًا مع الأغذية الجاهزة للأكل.'),
    ('Apply a written illness policy and report symptoms before and during a shift.', 'تطبيق سياسة مرض مكتوبة والإبلاغ عن الأعراض قبل الوردية وأثناءها.'))
EXT['hygiene'] = (
    H('Gloves and bare-hand contact', 'القفازات ولمس الغذاء باليد') +
    P('The FDA Food Code (§3-301.11) does not allow bare-hand contact with exposed ready-to-eat food; use utensils, tissue or single-use gloves, with limited exceptions that need regulatory approval. Gloves do not replace handwashing: wash, then put on new gloves, and change them between tasks, when torn, and after touching face, phone or waste.',
      'لا يسمح قانون FDA (البند 3-301.11) بلمس الغذاء الجاهز للأكل المكشوف باليد العارية؛ استخدم الأدوات أو المناديل أو قفازات الاستخدام الواحد، مع استثناءات محدودة تحتاج موافقة الجهة الرقابية. والقفاز لا يغني عن غسل اليدين: اغسل ثم البس قفازًا جديدًا، وبدّله بين المهام وعند التمزق وبعد لمس الوجه أو الهاتف أو النفايات.') +
    H('Handwashing facilities', 'مرافق غسل اليدين') +
    UL(('A dedicated sink with warm water, soap, single-use towels and a bin; never used for dishes or food.', 'حوض مخصص بماء دافئ وصابون ومناديل أحادية الاستخدام وسلة؛ لا يستخدم لغسل الأطباق أو الغذاء.'),
       ('Reachable from every station without crossing raw food areas.', 'يمكن الوصول إليه من كل محطة دون عبور مناطق النيئ.'),
       ('A hand sanitizer does not replace washing; use one only if your local code permits, after washing.', 'معقم اليدين لا يغني عن الغسل؛ لا يُستخدم إلا إن سمح القانون المحلي وبعد الغسل.')) +
    H('Practical application: ten-point observation', 'تطبيق عملي: ملاحظة من عشر نقاط') +
    OL(('Clean uniform and hair covered.', 'زي نظيف وشعر مغطى.'),('No hand jewellery beyond the local allowance.', 'لا حلي في اليدين إلا ما يسمح به المحلي.'),('Nails short and clean.', 'أظافر قصيرة نظيفة.'),('Handwashing at start and after breaks.', 'غسل اليدين عند البدء وبعد الاستراحة.'),('Cuts covered and gloved.', 'الجروح مغطاة ومحمية بقفاز.'),('Gloves changed between tasks.', 'القفازات تبدل بين المهام.'),('No eating or drinking in preparation areas.', 'لا أكل ولا شرب في مناطق التحضير.'),('Clean spoon for every taste.', 'ملعقة نظيفة لكل تذوق.'),('Illness reported to the manager.', 'المرض يُبلَّغ للمدير.'),('Training record up to date.', 'سجل التدريب محدّث.')) +
    mistakes(
        ('Wearing one pair of gloves for the whole shift.', 'ارتداء زوج قفازات واحد طوال الوردية.'),
        ('Wiping hands on an apron or towel instead of washing.', 'مسح اليدين بالمريلة أو المنشفة بدل الغسل.'),
        ('Washing hands in the preparation sink.', 'غسل اليدين في حوض التحضير.'),
        ('Working while unwell for fear of letting the team down.', 'العمل أثناء المرض خوفًا من خذلان الفريق.')) +
    advice('build a no-blame reporting culture: staff who report early protect guests, and the cost is a covered shift, not a recall.',
           'ابنِ ثقافة إبلاغ بلا لوم: العامل الذي يبلغ مبكرًا يحمي الضيوف، وثمنه تغطية وردية لا سحب منتج.'))

# ---------------------------------------------------------------- 6. receiving-storage
OBJ['receiving-storage'] = objectives(
    ('Receive, accept or reject deliveries against temperature and condition criteria.', 'استلام التوريدات وقبولها أو رفضها وفق معايير الحرارة والحالة.'),
    ('Thaw, store and date-mark food by the FDA Food Code methods.', 'إذابة الأغذية وتخزينها وتعليم تواريخها بطرق قانون FDA.'),
    ('Arrange storage to prevent cross-contamination and allergen contact.', 'ترتيب التخزين لمنع التلوث المتبادل وانتقال مسببات الحساسية.'))
EXT['receiving-storage'] = (
    H('Receiving criteria (FDA Food Code §3-202.11)', 'معايير الاستلام (قانون FDA البند 3-202.11)') +
    TABLE([('Item', 'الصنف'), ('Limit at receipt', 'الحد عند الاستلام')], [
        [('Refrigerated TCS food', 'أغذية TCS المبردة'), ('5°C or below', '5°م أو أقل')],
        [('Raw shell eggs', 'البيض النيئ بقشره'), ('Delivered in equipment keeping the air at 7°C or below', 'يُسلَّم في معدة تحفظ هواءها عند 7°م أو أقل')],
        [('Hot TCS food received hot', 'أغذية TCS ساخنة مستلمة ساخنة'), ('57°C or above', '57°م أو أكثر')],
        [('Frozen food', 'الأغذية المجمدة'), ('Solid; no ice crystals or liquid at the bottom of the case suggesting thaw and refreeze', 'صلبة؛ دون بلورات ثلج أو سائل في قاع الصندوق يوحي بذوبان وإعادة تجميد')],
    ]) +
    H('Thawing (FDA Food Code §3-501.13)', 'الإذابة (قانون FDA البند 3-501.13)') +
    UL(('Under refrigeration at 5°C or below.', 'تحت التبريد عند 5°م أو أقل.'),
       ('Completely submerged under running water at 21°C or below, with enough flow to float off loose particles. Raw animal food needing cooking must not spend more than 4 hours above 5°C in total, counting thawing and preparation.', 'مغمور كليًا تحت ماء جارٍ عند 21°م أو أقل بتدفق يكفي لإزاحة الشوائب. والغذاء الحيواني النيئ الذي سيطهى لا يتجاوز 4 ساعات إجمالًا فوق 5°م شاملة الإذابة والتحضير.'),
       ('As part of cooking, or by microwave followed at once by conventional cooking.', 'كجزء من الطهي، أو بالميكروويف يعقبه فورًا الطهي التقليدي.'),
       ('Never on the counter overnight or in warm water.', 'لا تذبه فوق الطاولة طوال الليل ولا في ماء دافئ.')) +
    H('Storage and date marking', 'التخزين وتعليم التواريخ') +
    UL(('Store food at least 15 cm (6 in) above the floor, covered and away from splash (§3-305.11).', 'خزّن الغذاء على ارتفاع 15 سم (6 بوصات) على الأقل عن الأرض مغطى وبعيدًا عن الرذاذ (البند 3-305.11).'),
       ('Ready-to-eat TCS food prepared on site and held more than 24 hours at 5°C or below may be kept for a maximum of 7 days, with the preparation day counted as Day 1 (§3-501.17). Example: prepared Monday, last day Sunday.', 'الغذاء الجاهز للأكل TCS المحضر في الموقع والمحفوظ أكثر من 24 ساعة عند 5°م أو أقل يُحفظ سبعة أيام كحد أقصى ويُحتسب يوم التحضير اليوم الأول (البند 3-501.17). مثال: حُضّر الاثنين فآخر يوم الأحد.'),
       ('Discard food with no date, or past its date (§3-501.18). Commercial products are marked from the day the container is opened.', 'أتلف الغذاء بلا تاريخ أو المتجاوز تاريخه (البند 3-501.18). وتُعلَّم المنتجات التجارية من يوم فتح العبوة.'),
       ('Keep raw animal food apart from ready-to-eat food and unwashed produce (§3-302.11). The top-to-bottom order above follows the common practice of placing foods with higher cooking temperatures lower.', 'افصل الغذاء الحيواني النيئ عن الجاهز للأكل والخضراوات غير المغسولة (البند 3-302.11). والترتيب من الأعلى للأسفل أعلاه يتبع الممارسة الشائعة بوضع الأغذية الأعلى حرارة طهي في الأسفل.'),
       ('Allergens: keep allergen ingredients in sealed, labelled containers, below other food, and in a defined place.', 'مسببات الحساسية: احفظ المكونات في عبوات مغلقة معلّمة وأسفل الأغذية الأخرى وفي مكان محدد.')) +
    mistakes(
        ('Accepting a delivery to be polite when the probe reads 9°C.', 'قبول توريد مجاملةً والمسبار يقرأ 9°م.'),
        ('Refreezing thawed raw food with no plan.', 'إعادة تجميد غذاء نيئ مذاب دون خطة.'),
        ('Labelling with “tomorrow” instead of a date.', 'الكتابة «غدًا» بدل التاريخ.'),
        ('Overloading the cold room so air cannot circulate.', 'ملء غرفة التبريد حتى لا يدور الهواء.')) +
    advice('weigh and probe every chilled delivery at the dock and refuse politely and in writing; supplier performance improves when rejections are recorded.',
           'زن وقِس كل توريد مبرد عند الاستلام وارفض بلطف وكتابةً؛ يتحسن أداء المورد حين تُسجَّل حالات الرفض.'))

# ---------------------------------------------------------------- 7. cross-cleaning
OBJ['cross-cleaning'] = objectives(
    ('Identify the routes of cross-contamination in a kitchen.', 'تحديد مسارات التلوث المتبادل في المطبخ.'),
    ('Carry out the five-step clean-and-sanitize sequence and verify it.', 'تنفيذ تسلسل التنظيف والتطهير بخمس خطوات والتحقق منه.'),
    ('Plan cleaning frequencies and a closing clean-down.', 'تخطيط تكرار التنظيف وتنظيف الإغلاق.'))
EXT['cross-cleaning'] = (
    H('Routes of cross-contamination', 'مسارات التلوث المتبادل') +
    UL(('Hands and gloves; cloths and sponges; boards, knives and probes.', 'اليدان والقفازات؛ القماش والإسفنج؛ الألواح والسكاكين والمسابير.'),
       ('Drips and splashes in storage; unwashed produce next to ready-to-eat food.', 'القطرات والرذاذ في التخزين؛ الخضراوات غير المغسولة بجوار الجاهز للأكل.'),
       ('Air and aerosols (spray, vomit); pests; shared fryers (allergens).', 'الهواء والرذاذ (البخاخات والقيء)؛ الآفات؛ القلايات المشتركة (للمسببات).')) +
    H('Colour coding', 'الترميز اللوني') +
    P('A common scheme is red for raw meat, blue for raw fish, yellow for cooked food, green for salad and fruit, brown for root vegetables, white for dairy and bakery. There is no single global standard: choose one scheme, display it and train everyone in it.',
      'من الأنظمة الشائعة: أحمر للحم النيئ، وأزرق للسمك النيئ، وأصفر للمطهو، وأخضر للسلطات والفاكهة، وبني للخضراوات الجذرية، وأبيض للألبان والمخبوزات. لا يوجد معيار عالمي واحد: اختر نظامًا واحدًا واعرضه ودرّب الجميع عليه.') +
    H('Verification', 'التحقق') +
    UL(('Visual check first: a surface that is not visibly clean is not ready to sanitize.', 'الفحص البصري أولًا: السطح غير النظيف ظاهريًا ليس جاهزًا للتطهير.'),
       ('Test strips for the sanitizer concentration; swabs or ATP readings are verification tools, not substitutes for cleaning.', 'شرائط اختبار لتركيز المطهر؛ والمسحات أو قراءات ATP أدوات تحقق وليست بديلًا عن التنظيف.'),
       ('Keep wiping cloths in sanitizer at the labelled strength and replace them on schedule.', 'احتفظ بقطع المسح في مطهر بالتركيز المذكور وبدّلها في مواعيدها.')) +
    H('Practical application: closing clean-down', 'تطبيق عملي: تنظيف الإغلاق') +
    OL(('Discard or label and store all food; remove waste.', 'أتلف أو علّم وخزّن كل الطعام وأزل النفايات.'),('Dismantle slicer and mincer parts.', 'فكّك أجزاء آلة التقطيع والمفرمة.'),('Scrape, wash, rinse, sanitize, air-dry (see the sequence above).', 'اكشط واغسل واشطف وطهّر واترك للتجفيف الهوائي (التسلسل أعلاه).'),('Clean extraction filters and hob tops as scheduled.', 'نظّف مرشحات الشفاط وأسطح الطهي حسب الجدول.'),('Clean floors and drains; leave no standing water.', 'نظّف الأرضيات والمصارف ولا تترك ماء راكدًا.'),('Replace cloths; empty and sanitize bins.', 'بدّل القماش وأفرغ سلال النفايات وطهّرها.'),('Supervisor signs the closing checklist.', 'يوقع المشرف قائمة الإغلاق.')) +
    mistakes(
        ('Using one cloth for several surfaces.', 'استخدام قطعة قماش واحدة لعدة أسطح.'),
        ('Spraying sanitizer on a dirty surface.', 'رش المطهر على سطح متسخ.'),
        ('Wiping dry with a cloth and recontaminating.', 'التجفيف بقطعة قماش وإعادة التلوث.'),
        ('Skipping contact time because service is starting.', 'تجاهل زمن التلامس لأن الخدمة ستبدأ.')) +
    advice('write the cleaning schedule as who, what, how, how often and how it is checked; a task without a named person is rarely done.',
           'اكتب جدول التنظيف: من وماذا وكيف وكم مرة وكيف يُتحقق؛ فالمهمة بلا اسم مسؤول نادرًا ما تُنفّذ.'))

# ---------------------------------------------------------------- 8. pests
OBJ['pests'] = objectives(
    ('Recognise signs of rodents, insects and birds.', 'التعرف على علامات القوارض والحشرات والطيور.'),
    ('Apply prevention measures and keep pest-control records.', 'تطبيق الوقاية وحفظ سجلات مكافحة الآفات.'))
EXT['pests'] = (
    H('Signs of activity', 'علامات النشاط') +
    UL(('Droppings, gnaw marks, grease smears, nests, damaged packaging.', 'فضلات وآثار قضم وبقع دهنية وأعشاش وتلف العبوات.'),
       ('Live or dead insects, egg cases, a musty smell.', 'حشرات حية أو ميتة وأكياس بيض ورائحة عطنة.')) +
    H('Practical application: end-of-shift pest check', 'تطبيق عملي: فحص الآفات نهاية الوردية') +
    OL(('Waste covered and removed; bins clean.', 'النفايات مغطاة ومزالة والسلال نظيفة.'),('Floors and drains clear of food and water.', 'الأرضيات والمصارف خالية من الطعام والماء.'),('Doors closed and sealed; no gaps at the bottom.', 'الأبواب مغلقة ومحكمة؛ لا فتحات في الأسفل.'),('Dry goods in closed containers off the floor.', 'المواد الجافة في عبوات مغلقة مرفوعة عن الأرض.'),('Any sighting recorded and reported to the contractor.', 'أي مشاهدة تسجَّل وتُبلَّغ للشركة.')) +
    mistakes(
        ('Propping the back door open for ventilation.', 'ترك الباب الخلفي مفتوحًا للتهوية.'),
        ('Storing cardboard and clutter that give shelter.', 'تخزين كراتين وأغراض تمنح المأوى.'),
        ('Using over-the-counter sprays near food.', 'استخدام بخاخات السوق قرب الغذاء.')) +
    advice('treat a single sighting as an early warning: record it, isolate the area and call the contractor the same day.',
           'اعتبر المشاهدة الواحدة إنذارًا مبكرًا: سجّلها واعزل المنطقة واتصل بالشركة في اليوم نفسه.'))

# ---------------------------------------------------------------- 9. temperatures
OBJ['temperatures'] = objectives(
    ('State the FDA Food Code limits for cooking, cooling, reheating, thawing and holding.', 'ذكر حدود قانون FDA للطهي والتبريد وإعادة التسخين والإذابة والحفظ.'),
    ('Use, calibrate and clean a probe correctly.', 'استخدام المسبار ومعايرته وتنظيفه استخدامًا صحيحًا.'),
    ('Calculate cooling and holding times from the temperature log.', 'حساب أزمنة التبريد والحفظ من سجل الحرارة.'))
EXT['temperatures'] = (
    H('Additional FDA Food Code provisions (2026)', 'أحكام إضافية في قانون FDA 2026') +
    TABLE([('Provision', 'الحكم'), ('Detail', 'التفصيل')], [
        [('Cooling, food made from ambient-temperature ingredients (§3-501.14(B))', 'التبريد لأغذية من مكونات بحرارة الغرفة'), ('Cool to 5°C within 4 hours', 'التبريد إلى 5°م خلال 4 ساعات')],
        [('Reheating (§3-403.11)', 'إعادة التسخين'), ('74°C for 15 s; time from 5°C to the reheating temperature not over 2 hours; commercially processed, ready-to-eat food needs 57°C', '74°م لمدة 15 ثانية؛ والزمن من 5°م إلى حرارة إعادة التسخين لا يتجاوز ساعتين؛ والغذاء التجاري الجاهز يكفيه 57°م')],
        [('Hot holding of roasts (§3-501.16(A)(1))', 'الحفظ الساخن للشواء'), ('54°C or above only for roasts cooked to the code time and temperature table', '54°م أو أكثر فقط للشواء المطهو وفق جدول الزمن والحرارة')],
        [('Time as a public health control (§3-501.19)', 'الزمن كضابط للصحة العامة'), ('Written procedure; start at 5°C or below, or 57°C or above; maximum 4 hours; mark the time; discard at the end', 'إجراء مكتوب؛ البدء عند 5°م أو أقل أو 57°م أو أكثر؛ حد أقصى 4 ساعات؛ تعليم الوقت؛ الإتلاف عند الانتهاء')],
        [('Undercooked items on request (§3-401.11(C)–(D))', 'أغذية غير تامة الطهي بطلب الضيف'), ('Allowed only under the code’s conditions, including a consumer advisory', 'مسموح فقط بشروط القانون ومنها تنبيه المستهلك')],
    ]) +
    H('Using the probe', 'استخدام المسبار') +
    OL(('Clean and sanitize the probe between foods.', 'نظّف المسبار وطهّره بين الأغذية.'),('Insert into the thickest part, away from bone, pan or grill, and wait for a stable reading.', 'أدخله في أسمك جزء بعيدًا عن العظم والوعاء والشواية وانتظر ثبات القراءة.'),('For thin foods use a thin probe inserted sideways.', 'للأغذية الرقيقة استخدم مسبارًا رفيعًا يُدخل جانبيًا.'),('Record the reading and the time.', 'سجّل القراءة والوقت.')) +
    H('Practical application: reading a cooling log', 'تطبيق عملي: قراءة سجل التبريد') +
    P('A soup reaches 57°C at 14:00. It must be 21°C or less by 16:00 and 5°C or less by 20:00 (6 hours in total). A reading of 35°C at 16:00 means the first limit was missed: act under the corrective action in the HACCP plan.',
      'وصلت شوربة إلى 57°م عند 14:00. يجب أن تبلغ 21°م أو أقل بحلول 16:00 و5°م أو أقل بحلول 20:00 (6 ساعات إجمالًا). قراءة 35°م عند 16:00 تعني فوات الحد الأول: نفّذ الإجراء التصحيحي في خطة الهاسب.') +
    mistakes(
        ('Probing the pan rather than the food.', 'قياس الوعاء بدل الغذاء.'),
        ('Using one uncalibrated probe for raw and cooked.', 'استخدام مسبار واحد غير معاير للنيئ والمطهو.'),
        ('Cooking to “looks done” in colour.', 'الطهي حتى «يبدو ناضجًا» بالمظهر.'),
        ('Counting cooling time from the moment food leaves the stove instead of from 57°C.', 'احتساب زمن التبريد من لحظة خروج الطعام من الموقد لا من 57°م.')) +
    advice('set internal targets with a safety margin, but do not present a margin as the legal limit; show both on the recipe card.',
           'ضع أهدافًا داخلية بهامش أمان، ولا تعرض الهامش كأنه الحد القانوني؛ اعرض الاثنين على بطاقة الوصفة.'))

# ---------------------------------------------------------------- 10. haccp
OBJ['haccp'] = objectives(
    ('Describe the five preliminary steps and seven principles of HACCP.', 'وصف الخطوات التمهيدية الخمس والمبادئ السبعة للهاسب.'),
    ('Distinguish prerequisite programmes, CCPs, validation and verification.', 'التمييز بين البرامج التمهيدية ونقاط التحكم الحرجة والتحقق من الصلاحية والتحقق.'),
    ('Complete a hazard analysis for a menu item and justify the CCPs.', 'إجراء تحليل مخاطر لصنف في القائمة وتبرير النقاط الحرجة.'))
EXT['haccp'] = (
    H('Worked hazard analysis: receiving raw chicken', 'تحليل مخاطر تطبيقي: استلام الدجاج النيئ') +
    TABLE([('Step', 'الخطوة'), ('Hazard', 'الخطر'), ('Significant?', 'مهم؟'), ('Control', 'الضابط'), ('Type', 'النوع')], [
        [('Receiving', 'الاستلام'), ('Growth from temperature abuse', 'نمو بسبب سوء الحرارة'), ('Yes', 'نعم'), ('Probe at receipt; supplier approval', 'قياس عند الاستلام واعتماد المورد'), ('PRP', 'برنامج تمهيدي')],
        [('Storage', 'التخزين'), ('Cross-contamination from drips', 'تلوث متبادل من القطرات'), ('Yes', 'نعم'), ('Bottom shelf, covered', 'الرف السفلي ومغطى'), ('PRP', 'برنامج تمهيدي')],
        [('Cooking', 'الطهي'), ('Survival of <i>Salmonella</i>, <i>Campylobacter</i>', 'بقاء <i>Salmonella</i> و<i>Campylobacter</i>'), ('Yes', 'نعم'), ('74°C, probed each batch', '74°م مقاسة في كل دفعة'), ('CCP', 'نقطة التحكم')],
    ]) +
    H('Validation and verification compared', 'مقارنة بين التحقق من الصلاحية والتحقق') +
    UL(('<b>Validation:</b> before use, evidence that the control works, for example scientific references or tests that show a cooking time achieves the intended result.', '<b>التحقق من الصلاحية:</b> قبل التطبيق، دليل على فعالية الضابط، مثل مراجع علمية أو اختبارات تبين أن زمن الطهي يحقق النتيجة.'),
       ('<b>Verification:</b> during use, checks that the plan is being followed: probe calibration, record review, audits, mock recall.', '<b>التحقق:</b> أثناء التطبيق، فحوص أن الخطة تُتبع: معايرة المسبار ومراجعة السجلات والمراجعات والسحب التجريبي.')) +
    P('ISO 22000:2018 (food safety management systems) also uses the term operational prerequisite programme (OPRP) for control measures that are essential but not set as CCPs. A restaurant need not certify to ISO 22000 to apply HACCP, but the terms appear in supplier audits.',
      'يستخدم معيار ISO 22000:2018 (نظم إدارة سلامة الغذاء) أيضًا مصطلح البرنامج التمهيدي التشغيلي (OPRP) لإجراءات تحكم أساسية لا تُعد نقاطًا حرجة. ولا يلزم المطعم الحصول على شهادة ISO 22000 ليطبق الهاسب، لكن المصطلحات تظهر في مراجعات الموردين.') +
    mistakes(
        ('Copying a generic plan without a flow diagram of your own kitchen.', 'نسخ خطة عامة دون مخطط تدفق لمطبخكم.'),
        ('Setting a critical limit with no source or validation.', 'وضع حد حرج بلا مصدر أو تحقق من الصلاحية.'),
        ('Filling in the logs at the end of the day.', 'ملء السجلات في نهاية اليوم.'),
        ('Not reviewing the plan after a menu, supplier or equipment change.', 'عدم مراجعة الخطة بعد تغيير القائمة أو المورد أو المعدات.')) +
    advice('keep the plan short enough to use: a one-page flow diagram per product family, a CCP table and the logs at the station.',
           'اجعل الخطة موجزة بما يكفي لتُستخدم: مخطط تدفق من صفحة لكل عائلة منتجات وجدول نقاط حرجة وسجلات في المحطة.'))

# ---------------------------------------------------------------- 11. records-recall
OBJ['records-recall'] = objectives(
    ('Keep accurate, signed, same-time records.', 'حفظ سجلات دقيقة موقعة ومسجلة في وقتها.'),
    ('Trace a product one step back and one step forward.', 'تتبع منتج خطوة للخلف وخطوة للأمام.'),
    ('Run a recall and a mock recall.', 'تنفيذ سحب وسحب تجريبي.'))
EXT['records-recall'] = (
    H('Core records', 'السجلات الأساسية') +
    TABLE([('Record', 'السجل'), ('Purpose', 'الغرض')], [
        [('Receiving and temperature logs', 'سجلات الاستلام والحرارة'), ('Prove control at each step', 'تثبت الضبط في كل خطوة')],
        [('Cooling and reheating logs', 'سجلات التبريد وإعادة التسخين'), ('Show CCP monitoring', 'تبين مراقبة النقاط الحرجة')],
        [('Cleaning and pest records', 'سجلات التنظيف والآفات'), ('Prove prerequisite programmes', 'تثبت البرامج التمهيدية')],
        [('Training and illness records', 'سجلات التدريب والمرض'), ('Show people controls', 'تبين ضوابط العاملين')],
        [('Complaints and corrective actions', 'الشكاوى والإجراءات التصحيحية'), ('Show learning and close-out', 'تبين التعلم والإغلاق')],
    ]) +
    H('Practical application: a mock recall', 'تطبيق عملي: سحب تجريبي') +
    P('Choose one supplier lot. Within a time you set in advance, list every dish and portion made from it, where it went, and how much remains. Record the time taken and fix the gaps. A traceability system that was never tested cannot be relied on.',
      'اختر تشغيلة واحدة من مورد. في زمن تحدده مسبقًا، اذكر كل طبق وحصة صُنعت منها وأين ذهبت وكم تبقى. سجّل الزمن المستغرق وأصلح الثغرات. نظام تتبع لم يُختبر لا يُعتمد عليه.') +
    mistakes(
        ('Pre-signing or backfilling logs.', 'التوقيع المسبق أو ملء السجلات بأثر رجعي.'),
        ('Discarding lot numbers and delivery notes.', 'التخلص من أرقام التشغيلات وإشعارات التسليم.'),
        ('Closing a finding without checking the fix.', 'إغلاق ملاحظة دون التحقق من المعالجة.')) +
    advice('review a sample of logs weekly yourself; a log nobody reads becomes decoration.',
           'راجع عينة من السجلات أسبوعيًا بنفسك؛ فالسجل الذي لا يقرؤه أحد يصبح ديكورًا.'))

# ---------------------------------------------------------------- 12. troubleshooting
OBJ['troubleshooting'] = objectives(
    ('Decide on immediate action and root-cause fix for common failures.', 'تحديد الإجراء الفوري ومعالجة السبب للأخطاء الشائعة.'),)
EXT['troubleshooting'] = (
    H('More scenarios', 'مواقف إضافية') +
    TABLE([('Situation', 'الموقف'), ('Immediate action', 'الإجراء الفوري'), ('Root-cause fix', 'معالجة السبب')], [
        [('Chilled delivery reads 8°C', 'توريد مبرد يقرأ 8°م'), ('Above the 5°C receiving limit: reject and record', 'يتجاوز حد الاستلام 5°م: ارفض وسجّل'), ('Review supplier transport; specify limits in the order', 'راجع نقل المورد وحدد الحدود في الطلب')],
        [('Hot-held sauce reads 50°C', 'صلصة محفوظة ساخنة تقرأ 50°م'), ('Check the time record. If within the limit in your plan (for example the 2-hour window of §3-403.11), reheat to 74°C once; otherwise discard', 'افحص سجل الوقت. إن كان ضمن حد خطتكم (مثل نافذة الساعتين في 3-403.11) فأعد التسخين إلى 74°م مرة واحدة وإلا أتلف'), ('Servicing the bain-marie; load smaller batches', 'صيانة الحمام المائي وتحميل دفعات أصغر')],
        [('Probe reads 3°C in an ice-point test', 'مسبار يقرأ 3°م في اختبار نقطة الثلج'), ('Remove it from use; recheck food measured since the last good check', 'أوقفه وأعد فحص الأغذية المقاسة منذ آخر فحص سليم'), ('Replace or recalibrate; schedule checks', 'استبدل أو أعد المعايرة وحدد مواعيد الفحص')],
        [('Allergen-free order cooked in shared fryer oil', 'طلب خالٍ من المسبب مطهو في زيت قلاية مشترك'), ('Do not serve; remake with clean oil and equipment', 'لا تقدمه؛ أعد الإعداد بزيت ومعدات نظيفة'), ('Dedicated fryer or procedure; matrix update', 'قلاية مخصصة أو إجراء وتحديث المصفوفة')],
        [('Sanitizer strip reads too low', 'شريط المطهر يقرأ تركيزًا منخفضًا'), ('Remake the solution and retest before use; re-sanitize', 'أعد تحضير المحلول وأعد الاختبار قبل الاستخدام وأعد التطهير'), ('Check dilution method and dosing', 'راجع طريقة التخفيف والجرعة')],
        [('Droppings found in dry store', 'فضلات في المخزن الجاف'), ('Isolate the area and stock; call the pest contractor; discard exposed food', 'اعزل المنطقة والمخزون واتصل بشركة المكافحة وأتلف المكشوف'), ('Seal entry points; review storage and waste', 'سد المنافذ وراجع التخزين والنفايات')],
    ]))

# ---------------------------------------------------------------- additions to assessment

# ------------------------------------------------ P12a depth pass (verified: FDA Food Code 2026 chapters 4, 6, 7)
_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT[slug]
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('pests',
  H('What the Food Code requires (§6-501.111, §6-202.15)', 'ما يشترطه كود الغذاء (البندان 6-501.111 و6-202.15)') +
  P('FDA Food Code 2026 §6-501.111: the premises must be maintained free of insects, rodents and other pests. Control includes routine inspection of incoming shipments and of the premises, using traps or other approved pest-control methods when pests are found, and eliminating harborage conditions (places that give pests shelter).',
    'كود الغذاء FDA 2026 البند 6-501.111: يجب إبقاء المنشأة خالية من الحشرات والقوارض والآفات الأخرى. وتشمل المكافحة الفحص الدوري للشحنات الواردة وللمنشأة، واستخدام المصائد أو وسائل المكافحة المعتمدة عند ظهور الآفات، وإزالة أماكن الإيواء (الأماكن التي توفر مأوى للآفات).') +
  P('§6-202.15: outer openings are protected against insects and rodents by filling or closing holes and other gaps along floors, walls and ceilings; windows are closed and tight-fitting, and outside doors are solid, self-closing and tight-fitting. Where a window or door is kept open, screens, air curtains or another effective means are used.',
    'البند 6-202.15: تُحمى الفتحات الخارجية من الحشرات والقوارض بسد الثقوب والفجوات في الأرضيات والجدران والأسقف؛ وتكون النوافذ محكمة الإغلاق والأبواب الخارجية مصمتة ذاتية الإغلاق ومحكمة. وحيث تبقى نافذة أو باب مفتوحًا تُستخدم شبكات أو ستائر هواء أو وسيلة فعالة أخرى.') +
  H('Pesticides and other toxic materials (§7-201.11, §7-102.11)', 'المبيدات والمواد السامة الأخرى (البندان 7-201.11 و7-102.11)') +
  P('Poisonous or toxic materials, including pesticides, are stored so that they cannot contaminate food, equipment, utensils, linens or single-service articles: by spacing or partitioning, and never above those items (a narrow exception covers cleaners and sanitizers kept in warewashing areas if contamination is prevented). A working container filled from a bulk supply must be clearly and individually identified with the common name of the material.',
    'تُخزَّن المواد السامة ومنها المبيدات بحيث لا تلوث الأغذية أو المعدات أو الأدوات أو المفروشات أو مواد الاستعمال الواحد: بالمباعدة أو الفصل ولا توضع فوقها أبدًا (ويوجد استثناء ضيق للمنظفات والمطهرات في مناطق غسل الأواني إذا مُنع التلوث). ويجب أن يُعرَّف الوعاء العامل المعبأ من مصدر كبير بوضوح وبصورة فردية باسمه الشائع.') +
  H('Worked scenario: a delivery with droppings on the cartons', 'سيناريو تطبيقي: توريد عليه فضلات على الكراتين') +
  UL(('Reject or quarantine the delivery; do not bring the cartons into dry storage (§6-501.111 requires inspecting incoming shipments).', 'ارفض التوريد أو احجزه ولا تُدخل الكراتين إلى المخزن الجاف (البند 6-501.111 يوجب فحص الشحنات الواردة).'),
     ('Record supplier, product, lot, time and what was seen; photograph it.', 'سجّل المورد والمنتج والتشغيلة والوقت وما شوهد وصوّره.'),
     ('Inspect the receiving area and neighbouring stock; report to the pest contractor the same day.', 'افحص منطقة الاستلام والمخزون المجاور وأبلغ شركة المكافحة في اليوم نفسه.'),
     ('Review the supplier: corrective action in writing before the next order.', 'راجع المورد: إجراء تصحيحي كتابي قبل الطلب التالي.')))

_ins('cross-cleaning',
  H('Chemical sanitizing: what the Food Code sets (§4-501.114, §4-703.11, §4-302.14)', 'التطهير الكيميائي: ما يحدده كود الغذاء') +
  TABLE([('Sanitizer', 'المطهر'), ('Minimum concentration and temperature (FDA Food Code 2026)', 'الحد الأدنى للتركيز والحرارة (كود الغذاء 2026)')], [
    [('Chlorine, 25–49 mg/L (pH 10 or less)', 'الكلور 25–49 مجم/لتر (pH 10 أو أقل)'), ('At least 49°C', '49°م على الأقل')],
    [('Chlorine, 50–99 mg/L', 'الكلور 50–99 مجم/لتر'), ('At least 38°C at pH 10 or less, or 24°C at pH 8 or less', '38°م على الأقل عند pH 10 أو أقل أو 24°م عند pH 8 أو أقل')],
    [('Chlorine, 100 mg/L', 'الكلور 100 مجم/لتر'), ('At least 13°C', '13°م على الأقل')],
    [('Iodine, 12.5–25 mg/L', 'اليود 12.5–25 مجم/لتر'), ('At least 20°C, pH 5.0 or less (or the manufacturer’s maximum)', '20°م على الأقل وpH 5.0 أو أقل (أو الحد الأقصى للمصنع)')],
    [('Quaternary ammonium', 'الأمونيوم الرباعي'), ('At least 24°C, concentration per the label, water hardness within the label limit (500 mg/L or less)', '24°م على الأقل والتركيز حسب الملصق وعسر الماء ضمن حد الملصق (500 مجم/لتر أو أقل)')]]) +
  P('Contact time for immersion: at least 10 seconds for chlorine (or 7 seconds for 50 mg/L chlorine at pH 10 or less and at least 38°C, or pH 8 or less and at least 24°C); at least 30 seconds for other chemicals. Use every sanitizer as its EPA label directs. A test kit that measures the concentration in mg/L must be available (§4-302.14).',
    'زمن التلامس عند الغمر: 10 ثوانٍ على الأقل للكلور (أو 7 ثوانٍ للكلور 50 مجم/لتر عند pH 10 أو أقل و38°م على الأقل، أو pH 8 أو أقل و24°م على الأقل)؛ و30 ثانية على الأقل للمواد الأخرى. استخدم كل مطهر كما يوجه ملصقه المعتمد (EPA). ويجب توفر طقم اختبار يقيس التركيز بالمجم/لتر (البند 4-302.14).') +
  H('Hot-water sanitizing (§4-501.112, §4-703.11)', 'التطهير بالماء الساخن') +
  P('Manual immersion: water at 77°C or above for at least 30 seconds. Mechanical warewashing: the final sanitizing rinse reaching the manifold is at most 90°C and at least 74°C for a stationary-rack single-temperature machine, or at least 82°C for all other machines. Read the machine’s data plate and record the final-rinse reading at each shift.',
    'الغمر اليدوي: ماء عند 77°م أو أكثر لمدة 30 ثانية على الأقل. غسل الأواني الآلي: الشطفة التطهيرية النهائية عند المشعب لا تتجاوز 90°م وتبلغ 74°م على الأقل لآلة الرف الثابت ذات الحرارة الواحدة، أو 82°م على الأقل لجميع الآلات الأخرى. اقرأ لوحة بيانات الآلة وسجّل قراءة الشطفة النهائية في كل وردية.') +
  NOTE('The sanitizer figures above are from the FDA Food Code. Your local authority and the product label take precedence in your country; check the label before using any figure from this table.',
       'أرقام المطهرات أعلاه من كود الغذاء FDA. وتسبق جهتك الرقابية المحلية وملصق المنتج في بلدك؛ فراجع الملصق قبل استخدام أي رقم من هذا الجدول.'))

_ins('chemical-physical',
  H('Food Code basis for chemical storage (§7-201.11, §7-102.11)', 'أساس كود الغذاء لتخزين المواد الكيميائية') +
  P('Poisonous or toxic materials are stored so they cannot contaminate food, equipment, utensils, linens or single-service articles, by spacing or partitioning and not above them (§7-201.11). Working containers of cleaners, sanitizers or disinfectants taken from a bulk supply are clearly and individually identified with the common name of the material (§7-102.11).',
    'تُخزَّن المواد السامة بحيث لا تلوث الأغذية أو المعدات أو الأدوات أو المفروشات أو مواد الاستعمال الواحد، بالمباعدة أو الفصل ودون وضعها فوقها (البند 7-201.11). والأوعية العاملة للمنظفات والمطهرات والمعقمات المعبأة من مصدر كبير تُعرَّف بوضوح وبصورة فردية بالاسم الشائع للمادة (البند 7-102.11).'))

_ins('troubleshooting',
  H('Further scenarios from the Food Code limits', 'سيناريوهات إضافية من حدود كود الغذاء') +
  TABLE([('Situation', 'الموقف'), ('Immediate action', 'الإجراء الفوري'), ('Root-cause fix', 'معالجة السبب')], [
    [('Dish machine final rinse reads 70°C (single-temperature stationary rack)', 'شطفة آلة الغسيل النهائية 70°م (رف ثابت بحرارة واحدة)'), ('Below the 74°C minimum (§4-501.112): stop using the machine for sanitizing; wash again after repair or sanitize chemically; record', 'دون الحد الأدنى 74°م (البند 4-501.112): أوقف استخدامها للتطهير؛ أعد الغسل بعد الإصلاح أو طهّر كيميائيًا وسجّل'), ('Service the booster heater; add a shift check and a reading log', 'صيانة سخان الدعم وإضافة فحص وسجل قراءات في كل وردية')],
    [('Chlorine sanitizer tests at 40 mg/L in 20°C water', 'مطهر كلور 40 مجم/لتر في ماء 20°م'), ('Below the temperature the Food Code gives for that concentration (49°C at 25–49 mg/L): remake at the labelled strength and recheck', 'دون الحرارة التي يحددها الكود لهذا التركيز (49°م عند 25–49 مجم/لتر): أعد التحضير بالتركيز الموسوم وأعد الفحص'), ('Dosing dispenser calibration; staff training on test strips', 'معايرة موزع الجرعات وتدريب العاملين على الأشرطة')],
    [('Unlabelled spray bottle at the station', 'عبوة رذاذ بلا ملصق عند المحطة'), ('Remove it; identify the contents or discard; check nearby food and surfaces (§7-102.11)', 'أزلها؛ حدد محتواها أو تخلّص منها؛ افحص الأغذية والأسطح المجاورة (البند 7-102.11)'), ('Pre-printed labels and a decanting procedure', 'ملصقات مطبوعة مسبقًا وإجراء للتعبئة')],
    [('Back door propped open in summer', 'الباب الخلفي مفتوح صيفًا'), ('Close it and inspect for pests (§6-202.15 wants self-closing, tight-fitting doors)', 'أغلقه وافحص الآفات (البند 6-202.15 يشترط أبوابًا ذاتية الإغلاق ومحكمة)'), ('Screen door or air curtain; ventilation fix', 'باب شبكي أو ستارة هواء؛ علاج التهوية')]]))

_ins('hygiene',
  H('Who says what: legal requirement or recommendation?', 'من يقول ماذا: اشتراط قانوني أم توصية؟') +
  P('Numbers in this library come from different kinds of source. Do not treat a recommendation as a law, or a foreign law as Egyptian law. The table states what each source is and what was actually read for this library (accessed 17 December 2026).',
    'تأتي الأرقام في هذه الموسوعة من أنواع مختلفة من المصادر. لا تعامل التوصية كأنها قانون، ولا القانون الأجنبي كأنه قانون مصري. يبيّن الجدول طبيعة كل مصدر وما قُرئ منه فعلًا لهذه الموسوعة (تاريخ الاطلاع 17 ديسمبر 2026).') +
  TABLE([('Source', 'المصدر'), ('Kind', 'النوع'), ('What was read and used', 'ما قُرئ واستُعمل'), ('Binding in Egypt?', 'ملزم في مصر؟')], [
    [('FDA Food Code 2026', 'قانون FDA للأغذية 2026'), ('Code text with numeric limits. Whether it binds a given kitchen depends on the jurisdiction (not checked here)', 'نص قانوني بحدود رقمية. وكونه ملزمًا لمطبخ معين يعتمد على الاختصاص القضائي (لم يُفحص هنا)'), ('Full text read for the sections cited (cooking, cooling, holding, date marking, produce, parasites)', 'قُرئ النص للبنود المذكورة (الطهي والتبريد والحفظ ووسم التاريخ والخضار والطفيليات)'), ('Not confirmed. No Egyptian adoption was found in the sources read; used here as a reference standard', 'غير مؤكد. لم يُعثر على تبنٍّ مصري في المصادر المقروءة؛ ويُستعمل هنا معيارًا مرجعيًا')],
    [('USDA FSIS pages', 'صفحات USDA FSIS'), ('Consumer and educational guidance', 'إرشاد استهلاكي وتثقيفي'), ('Leftovers and Food Safety; Beef From Farm to Table', 'المتبقيات وسلامة الغذاء؛ لحم البقر من المزرعة إلى المائدة'), ('Not a regulation of your kitchen: consumer guidance', 'ليس لائحة لمطبخك: إرشاد استهلاكي')],
    [('WHO Five Keys to Safer Food', 'المفاتيح الخمسة لغذاء أسلم من WHO'), ('Educational framework (WHO, 2012 manual)', 'إطار تثقيفي (دليل WHO 2012)'), ('Five keys named on the WHO page: keep clean; separate raw and cooked; cook thoroughly; keep food at safe temperatures; use safe water and raw materials. Manual figures not read', 'قُرئت المفاتيح الخمسة من صفحة WHO: النظافة؛ فصل النيئ عن المطهو؛ الطهي الجيد؛ حفظ الغذاء عند حرارة آمنة؛ استعمال ماء ومواد خام آمنة. ولم تُقرأ أرقام الدليل'), ('Not a regulation: educational guidance', 'ليس لائحة: إرشاد تثقيفي')],
    [('Codex General Principles of Food Hygiene (CXC 1-1969)', 'المبادئ العامة لنظافة الأغذية في الدستور الغذائي (CXC 1-1969)'), ('International principles: good hygiene practice plus HACCP', 'مبادئ دولية: الممارسة الصحية الجيدة مع HACCP'), ('The official FAO/WHO CXC 1-1969 text was reviewed. The 2023 publication reproduces the 2022 revision (cover and publication details). Sections 5 and 7 describe science-based preventive food-safety systems, prerequisite programmes and GHPs, hazard awareness, and the circumstances in which HACCP controls are needed. Section 5 states that essential control measures should be scientifically validated and that their application should be monitored, with corrective actions, verification and documentation as appropriate. Sections 16–19 cover HACCP introduction, principles, application guidance and implementation; Annex IV provides tools for determining CCPs. The document is a general framework, not a universal schedule of cooking/cooling temperatures; operators must select controls based on the product, process, hazards and competent-authority requirements.', 'تمت مراجعة النص الرسمي لـFAO/WHO CXC 1-1969. ويعرض منشور 2023 نسخة المراجعة المعتمدة في 2022 (الغلاف وبيانات النشر). يوضح القسمان 5 و7 نهج الوقاية العلمي لسلامة الغذاء والبرامج التمهيدية وممارسات النظافة الجيدة ومعرفة المخاطر والحالات التي تستلزم ضوابط HACCP. وينص القسم 5 على ضرورة التحقق العلمي من فعالية إجراءات التحكم الأساسية، ومراقبتها، واتخاذ الإجراءات التصحيحية والتحقق والتوثيق بحسب طبيعة المنتج والمنشأة. وتغطي الأقسام 16–19 مقدمة HACCP ومبادئه وإرشادات تطبيقه وتنفيذه، بينما يقدم الملحق الرابع أدوات لتحديد نقاط التحكم الحرجة. الوثيقة إطار عام وليست جدولًا موحدًا لدرجات الطهي أو التبريد؛ ويجب اختيار الضوابط وفق المنتج والعملية والمخاطر ومتطلبات الجهة المختصة.'), ('Codex is an international reference, not automatically Egyptian law; local legal adoption and enforceable limits must be confirmed with the competent Egyptian authority.', 'Codex مرجع دولي وليس قانونًا مصريًا تلقائيًا؛ يجب تأكيد التبني المحلي والحدود الملزمة لدى الجهة المصرية المختصة.')],
    [('Egypt: Law No. 1 of 2017 and the NFSA', 'مصر: القانون 1 لسنة 2017 والهيئة القومية لسلامة الغذاء'), ('National law and regulator', 'قانون وطني وجهة رقابية'), ('Egyptian Law No. 1 of 2017 establishing the National Food Safety Authority (NFSA) was published in Official Gazette issue 1 bis (C), 10 January 2017. The FAOLEX legal record describes the law as a 19-article statute assigning NFSA food-safety oversight, mandatory criteria, inspection/control, licensing, risk analysis and communication, traceability, and rapid alert/recall functions. Article 3 identifies NFSA's authority to establish mandatory technical food-safety criteria subject to national requirements. The Official Gazette text of Law No. 1 of 2017 confirms NFSA's authority to issue mandatory food-safety technical criteria subject to national requirements (Article 3), alongside its inspection, licensing, traceability and HACCP functions. The Executive Regulation was issued by Prime Minister Resolution No. 412 of 2019 (Official Gazette, issue 7 bis, 18 February 2019). Article 13(3)(c)–(d) requires product-appropriate health measures including applicable food-temperature controls and maintenance of the cold chain for chilled and frozen foods; Article 13(4) requires ongoing procedures based on HACCP principles. The provisions reviewed do not state a single universal numeric cooking/cooling schedule; applicable NFSA technical rules and product-/facility-specific requirements still need to be checked.', 'يؤكد نص القانون رقم 1 لسنة 2017 المنشور في الجريدة الرسمية (العدد 1 مكرر «ج»، 10 يناير 2017) اختصاص الهيئة بوضع القواعد الفنية الإلزامية لسلامة الغذاء وفق المعايير الدولية مع مراعاة المتطلبات الوطنية (المادة 3)، والرقابة والترخيص والتفتيش ونظم التتبع والهاسب. كما نُشرت اللائحة التنفيذية بقرار رئيس مجلس الوزراء رقم 412 لسنة 2019 في الجريدة الرسمية (العدد 7 مكرر، 18 فبراير 2019). وتلزم المادة 13(3)(ج–د) بالتدابير الصحية المناسبة لطبيعة المنتج، ومنها متطلبات التحكم في درجات الحرارة والحفاظ على سلسلة برودة الأغذية المبردة والمجمدة، كما تلزم المادة 13(4) بإجراءات مستمرة تستند إلى مبادئ الهاسب. لا تضع المواد التي تمت مراجعتها جدولًا رقميًا موحدًا لدرجات الطهي أو التبريد؛ ويلزم الرجوع إلى القواعد الفنية وقرارات الهيئة السارية الخاصة بالمنتج والمنشأة.'), ('Establishing law and statutory remit: verified from FAOLEX. Specific establishment limits: NOT YET VERIFIED', 'تم التحقق من القانون المنشئ واختصاصات الهيئة عبر FAOLEX؛ أما الحدود الخاصة بكل منشأة فلم يتم التحقق منها بعد')],
  ]) +
  P('<b>Egyptian legal framework: primary law verified; establishment-specific limits remain unverified.</b> Law No. 1 of 2017 establishes NFSA and assigns statutory food-safety oversight and mandatory technical criteria. The law and its Executive Regulation (Prime Minister Resolution No. 412 of 2019) must be read with applicable NFSA decisions and current licensing conditions. Do not treat FDA figures or Codex guidance as a substitute for Egyptian legal requirements.',
    '<b>الإطار القانوني المصري: تم التحقق من القانون الأساسي، بينما لم تُتحقق بعد الحدود الخاصة بكل نوع منشأة.</b> أنشأ القانون رقم 1 لسنة 2017 الهيئة القومية لسلامة الغذاء وأسند إليها الاختصاصات الرقابية ووضع المعايير الفنية الإلزامية لسلامة الغذاء. يجب قراءة القانون ولائحته التنفيذية (قرار رئيس مجلس الوزراء رقم 412 لسنة 2019) مع قرارات الهيئة السارية واشتراطات الترخيص الحالية. لا يجوز اعتبار أرقام FDA أو إرشادات Codex بديلًا عن المتطلبات القانونية المصرية.'))

EXTRA_QUIZ = [
 (('Which food may be hot-held at 54°C under the FDA Food Code?', 'أي غذاء يجوز حفظه ساخنًا عند 54°م وفق قانون FDA؟'),
  ('Roasts cooked to the code’s time and temperature table', 'شواء مطهو وفق جدول الزمن والحرارة في القانون'),
  [('Cooked rice', 'أرز مطهو'), ('Chicken soup', 'شوربة دجاج'), ('Hollandaise', 'هولنديز')],
  ('§3-501.16(A)(1) allows 54°C only for such roasts.', 'البند 3-501.16(A)(1) يسمح بـ54°م لهذا الشواء فقط.')),
 (('A stew reaches 57°C at 10:00. By what time must it be at 21°C or below?', 'وصلت يخنة إلى 57°م عند 10:00. متى يجب أن تبلغ 21°م أو أقل؟'),
  ('12:00', '12:00'),
  [('11:00', '11:00'), ('14:00', '14:00'), ('16:00', '16:00')],
  ('Two hours from 57°C; 5°C within 6 hours in total.', 'ساعتان من 57°م، ثم 5°م خلال 6 ساعات إجمالًا.')),
 (('Ready-to-eat food is prepared on Monday (Day 1) and held at 5°C. The last permitted day is:', 'حُضّر غذاء جاهز للأكل يوم الاثنين (اليوم الأول) وحُفظ عند 5°م. آخر يوم مسموح:'),
  ('Sunday', 'الأحد'),
  [('Wednesday', 'الأربعاء'), ('Friday', 'الجمعة'), ('The following Monday', 'الاثنين التالي')],
  ('Seven days with the preparation day counted as Day 1.', 'سبعة أيام ويُحتسب يوم التحضير اليوم الأول.')),
 (('Which thawing method is acceptable?', 'أي طريقة إذابة مقبولة؟'),
  ('In a refrigerator at 5°C or below', 'في ثلاجة عند 5°م أو أقل'),
  [('On the counter overnight', 'فوق الطاولة طوال الليل'), ('In warm water', 'في ماء دافئ'), ('Beside the stove', 'بجوار الموقد')],
  ('Other methods have strict water-temperature and time rules.', 'الطرق الأخرى لها شروط صارمة لحرارة الماء والزمن.')),
 (('Why can reheating not fix tuna that caused scombroid poisoning?', 'لماذا لا تصلح إعادة التسخين سمك تونة سبّب تسمم الهيستامين؟'),
  ('Histamine is not destroyed by cooking', 'الهيستامين لا يتلف بالطهي'),
  [('Cooking makes it worse', 'الطهي يزيده سوءًا'), ('It is a virus', 'إنه فيروس'), ('It only forms in cooked fish', 'لا يتكون إلا في السمك المطهو')],
  ('Control the cold chain, since histamine forms before cooking.', 'اضبط سلسلة التبريد لأن الهيستامين يتكون قبل الطهي.')),
 (('Which practice is correct with gloves?', 'أي ممارسة صحيحة مع القفازات؟'),
  ('Wash hands, then put on new gloves; change them between tasks', 'اغسل اليدين ثم البس قفازًا جديدًا وبدّله بين المهام'),
  [('Wear one pair all shift', 'ارتدِ زوجًا واحدًا طوال الوردية'), ('Wash gloved hands instead of changing', 'اغسل اليدين بالقفاز بدل تبديله'), ('Gloves replace handwashing', 'القفاز يغني عن غسل اليدين')],
  ('Gloves are an addition to, not a replacement for, handwashing.', 'القفاز إضافة إلى غسل اليدين لا بديل عنه.')),
 (('A monthly probe calibration check is an example of:', 'فحص معايرة المسبار الشهري مثال على:'),
  ('Verification', 'التحقق'),
  [('A critical limit', 'حد حرج'), ('A corrective action', 'إجراء تصحيحي'), ('A hazard', 'خطر')],
  ('Verification confirms the system works as planned.', 'التحقق يؤكد أن النظام يعمل كما خُطط.')),
 (('Which is a cross-contact allergen risk?', 'أي مما يلي خطر انتقال عرضي لمسبب حساسية؟'),
  ('Cooking a sesame-free order in oil used for sesame falafel', 'طهي طلب خالٍ من السمسم في زيت استُخدم لفلافل بالسمسم'),
  [('Washing hands for 20 seconds', 'غسل اليدين 20 ثانية'), ('Using a probe at receipt', 'استخدام المسبار عند الاستلام'), ('Date-marking a container', 'تعليم تاريخ على وعاء')],
  ('Shared oil carries allergen protein between foods.', 'الزيت المشترك ينقل بروتين المسبب بين الأغذية.')),
]

EXTRA_REFS = [
 ('FAO and WHO. <i>General Principles of Food Hygiene</i>, Codex Alimentarius Code of Practice No. CXC 1-1969. Rome, 2023; revised 2022. Sections 5, 7, 16–19 and Annex IV reviewed.', 'https://doi.org/10.4060/cc6125en'),
 ('World Health Organization. <i>Promoting safe food handling</i> (Five Keys to Safer Food). Accessed 17 December 2026.', 'https://who.int/activities/promoting-safe-food-handling'),
 ('World Health Organization. <i>Five keys to safer food manual</i> (2012, 30 pp., ISBN 9241594632). Catalogue page read; manual text not read. Accessed 17 December 2026.', 'https://www.who.int/publications/i/item/five-keys-to-safer-food-manual'),
 ('FAO/WHO Codex Alimentarius Commission. <i>Basic Texts, Food Hygiene</i>, 2nd edition. Accessed 17 December 2026.', 'https://www.fao.org/3/a-y1579e.pdf'),
 ('Food Safety Magazine. <i>Codex Principles of Food Hygiene 3.0</i> (trade article on CXC 1-1969, 2020 edition; secondary source, not the Codex text). Accessed 17 December 2026.', 'https://food-safety.com/articles/7483-codex-principles-of-food-hygiene-30'),
 ('Egypt. Law No. 1 of 2017 establishing the National Food Safety Authority; Official Gazette issue 1 bis (C), 10 January 2017. Official-gazette reproduction reviewed.', 'https://faolex.fao.org/docs/pdf/egy165614EN.pdf'),
    ('Egypt. Prime Minister Resolution No. 412 of 2019 promulgating the Executive Regulation of Law No. 1 of 2017; Official Gazette issue 7 bis, 18 February 2019. Articles 12–13 reviewed.', 'https://faolex.fao.org/docs/pdf/egy190534.pdf'),
 ('U.S. Food and Drug Administration. <i>Food Code 2026</i> (full text, published 30 September 2026): §§2-301.12, 3-202.11, 3-301.11, 3-302.11, 3-305.11, 3-401.11, 3-401.12, 3-403.11, 3-501.13 to 3-501.19.', 'https://www.fda.gov/media/194741/download?attachment'),
 ('International Organization for Standardization. <i>ISO 22000:2018 Food safety management systems: Requirements for any organization in the food chain</i>.', 'https://www.iso.org/standard/65464.html'),
 ('FAO/WHO Codex Alimentarius. <i>Standard for Foods for Special Dietary Use for Persons Intolerant to Gluten</i>, CXS 118-1979 (gluten-free limit 20 mg/kg).', None),
]
