"""Phase P3 expansion of Section 06 (Fish & Seafood). Adds to existing chapters; the only replaced text is the
unattributed '8-10 minutes per 2.5 cm' guide. Checked against the FDA Food Code 2026 text:
§3-201.14, 3-201.15, 3-202.17, 3-202.18, 3-203.12, 3-402.11, 3-402.12, 3-501.13(E), 3-502.12, 3-603.11."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from content_safety_ext import objectives, mistakes, advice

OBJ, EXT = {}, {}

OBJ['classification'] = objectives(
    ('Classify fish and shellfish into round, flat, oily, freshwater, crustacean and mollusc groups.', 'تصنيف الأسماك والمأكولات البحرية إلى مستديرة ومفلطحة ودهنية ومياه عذبة وقشريات ورخويات.'),
    ('Choose a cooking method suited to the group.', 'اختيار طريقة طهي مناسبة للمجموعة.'))
EXT['classification'] = (
    H('Practical application: group to method', 'تطبيق عملي: من المجموعة إلى الطريقة') +
    TABLE([('Group', 'المجموعة'), ('Suitable methods', 'الطرق المناسبة'), ('Note', 'ملاحظة')], [
        [('Lean white fish', 'أسماك بيضاء قليلة الدهن'), ('Steaming, poaching, pan-frying, baking in parchment', 'بخار وسلق هادئ وقلي وخبز في ورق'), ('Dries quickly; do not overcook', 'تجف بسرعة؛ لا تفرط في الطهي')],
        [('Oily fish', 'أسماك دهنية'), ('Grilling, roasting, curing', 'شوي وتحمير وتمليح'), ('Fat protects flesh; spoils faster, so ice well', 'الدهن يحمي اللحم؛ وتتلف أسرع فبرّد جيدًا')],
        [('Crustaceans', 'القشريات'), ('Boiling, grilling, sautéing', 'سلق وشوي وتحمير'), ('Short cooking; a major allergen group', 'طهي قصير؛ مجموعة حساسية كبرى')],
        [('Molluscs', 'الرخويات'), ('Steaming open, grilling, raw if approved', 'تبخير حتى تنفتح وشوي ونيئة إن كانت معتمدة'), ('Source and tag rules apply (see safety)', 'تسري قواعد المصدر والبطاقة (انظر السلامة)')],
    ]) +
    mistakes(('Using a delicate flat fish for long, rough cooking.', 'استخدام سمك مفلطح رقيق لطهي طويل عنيف.'),
             ('Naming a species on the menu that is not what is served.', 'كتابة نوع في القائمة غير الذي يُقدَّم فعلًا.')) +
    advice('record the accepted species, market name and scientific name for each fish you buy; it helps allergen labelling and honest menu wording.',
           'سجّل النوع المعتمد والاسم التجاري والعلمي لكل سمكة تشتريها؛ فهذا يفيد وسم الحساسية وصدق وصف القائمة.'))

OBJ['freshness'] = objectives(
    ('Assess freshness with several indicators and decide to accept or reject.', 'تقييم الطزاجة بعدة مؤشرات وقرار القبول أو الرفض.'),
    ('Recognise signs of spoilage and temperature abuse.', 'التعرف على علامات التلف وسوء الحرارة.'))
EXT['freshness'] = (
    H('Freshness indicators', 'مؤشرات الطزاجة') +
    TABLE([('Indicator', 'المؤشر'), ('Fresh', 'طازج'), ('Reject', 'ارفض')], [
        [('Eyes', 'العينان'), ('Clear, full, bright', 'صافية ممتلئة لامعة'), ('Cloudy, sunken', 'عكرة غائرة')],
        [('Gills', 'الخياشيم'), ('Red to pink, moist', 'حمراء إلى وردية رطبة'), ('Brown, grey, slimy', 'بنية رمادية لزجة')],
        [('Flesh', 'اللحم'), ('Firm, springs back to the finger', 'متماسك يرتد تحت الإصبع'), ('Soft, leaves a dent', 'رخو يترك أثرًا')],
        [('Smell', 'الرائحة'), ('Clean, of the sea or water', 'نظيفة برائحة البحر أو الماء'), ('Sour, ammonia, strong', 'حامضة أو أمونيا أو قوية')],
        [('Temperature', 'الحرارة'), ('On ice, 5°C or below', 'على ثلج عند 5°م أو أقل'), ('Above 5°C at receipt', 'فوق 5°م عند الاستلام')],
    ]) +
    P('No single indicator decides: combine them with the delivery date, supplier records and temperature. Use the 5°C receiving limit of the FDA Food Code (§3-202.11) as the reject line for chilled fish.',
      'لا يحسم مؤشر واحد الأمر: اجمعها مع تاريخ التوريد وسجلات المورد والحرارة. واستخدم حد الاستلام 5°م في قانون FDA (البند 3-202.11) كخط رفض للسمك المبرد.') +
    mistakes(('Judging by smell alone while eyes and gills are poor.', 'الحكم بالرائحة وحدها بينما العيون والخياشيم رديئة.'),
             ('Accepting a delivery with no ice “because it is quick to use”.', 'قبول توريد بلا ثلج «لأنه سيُستخدم سريعًا».')) +
    advice('rotate who inspects deliveries so more than one person can judge freshness, and keep photos of accepted and rejected examples for training.',
           'بدّل من يفحص التوريدات ليستطيع أكثر من شخص تقييم الطزاجة، واحتفظ بصور لحالات القبول والرفض للتدريب.'))

OBJ['storage'] = objectives(
    ('Store fresh, frozen and live seafood correctly.', 'تخزين السمك الطازج والمجمد والحي تخزينًا صحيحًا.'),
    ('Thaw fish safely, including vacuum-packed frozen fish.', 'إذابة السمك بأمان بما فيه المجمد المفرغ.'))
EXT['storage'] = (
    H('Thawing frozen fish (FDA Food Code §3-501.13)', 'إذابة السمك المجمد') +
    UL(('Refrigerator at 5°C or below, or completely submerged under running water at 21°C or below. Raw animal food needing cooking must not spend more than 4 hours above 5°C in total.', 'في الثلاجة عند 5°م أو أقل أو مغمورًا كليًا تحت ماء جارٍ عند 21°م أو أقل. والغذاء الحيواني النيئ الذي سيطهى لا يتجاوز 4 ساعات إجمالًا فوق 5°م.'),
       ('<b>Vacuum or reduced-oxygen packed frozen fish labelled “keep frozen until used”:</b> take it out of the package before refrigerated thawing, or before or immediately when water thawing is complete (§3-501.13(E)). Thawing it inside the bag can allow <i>Clostridium botulinum</i> type E toxin to form.', '<b>السمك المجمد المفرغ أو المغلف بنقص الأكسجين والمكتوب عليه «يبقى مجمدًا حتى الاستخدام»:</b> أخرجه من العبوة قبل الإذابة في الثلاجة أو قبل اكتمال الإذابة بالماء أو عندها فورًا (البند 3-501.13(هـ)). فإذابته داخل الكيس قد تسمح بتكوّن سم <i>Clostridium botulinum</i> النوع E.'),
       ('Reduced-oxygen packaging of raw fish by the kitchen is generally not allowed unless the fish stays frozen and is labelled so (§3-502.12).', 'تغليف السمك النيئ بنقص الأكسجين في المطبخ غير مسموح عمومًا ما لم يبق مجمدًا ويُوسم بذلك (البند 3-502.12).')) +
    H('Live shellfish', 'المحار الحي') +
    UL(('Keep tagged shellstock in its container, cold, covered with a damp cloth, and not submerged in fresh water.', 'احفظ المحار ببطاقته في عبوته باردًا ومغطى بقماش رطب وغير مغمور في ماء عذب.'),
       ('Discard dead shellstock and shellstock with broken shells (§3-202.17).', 'أتلف المحار الميت والمكسور القشرة (البند 3-202.17).')) +
    mistakes(('Thawing a whole vacuum pack in warm water.', 'إذابة عبوة مفرغة كاملة في ماء دافئ.'),
             ('Letting fish sit in meltwater.', 'ترك السمك في ماء الثلج الذائب.'),
             ('Refreezing thawed fish with no record.', 'إعادة تجميد سمك مذاب دون سجل.')) +
    advice('plan thawing a day ahead on a drained tray in the cold room, and label the thaw time on the container.',
           'خطط للإذابة قبل يوم في صينية مصفاة داخل غرفة التبريد، واكتب وقت الإذابة على الوعاء.'))

OBJ['filleting'] = objectives(
    ('Fillet round and flat fish and remove skin and pin bones.', 'تخلية الأسماك المستديرة والمفلطحة ونزع الجلد والأشواك.'),
    ('Record the yield of a fillet test.', 'تسجيل عائد اختبار التخلية.'))
EXT['filleting'] = (
    H('Practical application: fillet yield test', 'تطبيق عملي: اختبار عائد التخلية') +
    P('Weigh the whole fish, then the clean fillets, the head, frame, skin and trim. Yield % = fillet weight ÷ whole weight × 100. Example: 5.0 kg whole fish gives 2.0 kg of fillets, so the yield is 40%. Cost per kg of fillet = cost per kg whole ÷ 0.40. The figure is only an illustration; it varies with species, size and skill.',
      'زن السمكة كاملة ثم الفيليه النظيف والرأس والهيكل والجلد والقصاصات. العائد % = وزن الفيليه ÷ الوزن الكامل × 100. مثال: 5.0 كجم سمكة كاملة أعطت 2.0 كجم فيليه فالعائد 40%. وتكلفة كيلو الفيليه = تكلفة كيلو السمكة الكاملة ÷ 0.40. الرقم توضيحي فقط ويختلف باختلاف النوع والحجم والمهارة.') +
    mistakes(('A dull knife that tears the flesh.', 'سكين غير حادة تمزق اللحم.'),
             ('Leaving flesh on the frame, which lowers yield and wastes money.', 'ترك اللحم على الهيكل فينخفض العائد ويُهدر المال.'),
             ('Filleting on a board used for raw meat without cleaning.', 'التخلية على لوح استُخدم للحم نيئ دون تنظيف.')) +
    advice('keep frames and heads for stock only if they are cleanly handled and chilled; remove gills and blood first.',
           'احتفظ بالهياكل والرؤوس للمرق فقط إن تم تداولها وتبريدها نظيفة؛ وأزل الخياشيم والدم أولًا.'))

OBJ['methods'] = objectives(
    ('Select and execute pan-frying, grilling, steaming, poaching and baking for fish.', 'اختيار وتنفيذ القلي والشوي والبخار والسلق الهادئ والخبز للسمك.'),
    ('Judge doneness by appearance and by probe.', 'الحكم على النضج بالمظهر وبالمسبار.'))
EXT['methods'] = (
    H('Doneness and undercooked service', 'النضج والتقديم غير تام الطهي') +
    P('The FDA reference for fish is 63°C for 15 seconds (§3-401.11(A)(1)(b)). Serving fish that is raw or lightly cooked (for example tuna or salmon served medium-rare) on guest request is allowed only under the code’s conditions, including a consumer advisory (§3-603.11), and not for highly susceptible populations.',
      'مرجع FDA للسمك 63°م لمدة 15 ثانية (البند 3-401.11(A)(1)(b)). وتقديم السمك نيئًا أو قليل الطهي (مثل التونة أو السلمون المتوسط) بطلب الضيف مسموح بشروط القانون فقط ومنها تنبيه المستهلك (البند 3-603.11)، ولا يُقدَّم للفئات شديدة التأثر.') +
    mistakes(('Moving the fish too early so the skin sticks and tears.', 'تحريك السمك مبكرًا فيلتصق الجلد ويتمزق.'),
             ('Cooking from cold in a pan that is not hot enough.', 'الطهي من البارد في مقلاة غير ساخنة بما يكفي.'),
             ('Trusting a time table without probing.', 'الاعتماد على جدول زمن دون قياس.')) +
    advice('use the time guide to plan the pass, and the probe to decide; remove delicate fillets a little early because carryover continues.',
           'استخدم الدليل الزمني لتخطيط الخدمة والمسبار للحسم؛ وأخرج الفيليه الرقيق مبكرًا قليلًا لأن الحرارة المتبقية تستمر.'))

OBJ['safety'] = objectives(
    ('Control parasites, histamine, shellfish hazards and cross-contamination.', 'ضبط الطفيليات والهيستامين ومخاطر المحار والتلوث المتبادل.'),
    ('Keep the records the FDA Food Code requires for raw fish and shellfish.', 'حفظ السجلات التي يتطلبها قانون FDA للسمك النيئ والمحار.'))
EXT['safety'] = (
    H('Parasite destruction for raw or undercooked fish (§3-402.11)', 'قتل الطفيليات للسمك النيئ أو غير تام الطهي') +
    UL(('Freeze and hold at −20°C or below for at least 7 days (168 hours); or', 'تجميد وحفظ عند −20°م أو أقل 7 أيام على الأقل (168 ساعة)؛ أو'),
       ('−35°C or below until solid, then at −35°C or below for at least 15 hours; or', '−35°م أو أقل حتى التصلب ثم عند −35°م أو أقل 15 ساعة على الأقل؛ أو'),
       ('−35°C or below until solid, then at −20°C or below for at least 24 hours.', '−35°م أو أقل حتى التصلب ثم عند −20°م أو أقل 24 ساعة على الأقل.')) +
    P('Exemptions in the code include molluscan shellfish, a scallop product of only the shucked adductor muscle, specified tuna species (yellowfin, bigeye, bluefin), aquacultured fish raised and fed as the code describes, and fish eggs removed from the skein and rinsed. The term “sushi grade” has no regulatory meaning. Keep freezing records, or the supplier’s written statement, for 90 calendar days (§3-402.12).',
      'تشمل الاستثناءات في القانون الرخويات ذات المصراعين، ومنتج الإسقلوب من العضلة المقرِّبة المقشورة فقط، وأنواعًا محددة من التونة (الزعنفة الصفراء والعين الكبيرة والزعنفة الزرقاء)، والأسماك المستزرعة المربّاة والمغذّاة كما يصف القانون، وبيض السمك المنزوع من الكيس والمشطوف. ومصطلح «درجة سوشي» لا معنى تنظيميًا له. احتفظ بسجلات التجميد أو بيان المورد الكتابي 90 يومًا تقويميًا (البند 3-402.12).') +
    H('Shellfish sources and tags', 'مصادر المحار وبطاقاته') +
    UL(('Fish must be commercially and legally caught or approved; recreationally caught molluscan shellfish may not be received (§3-201.14).', 'يجب أن يكون السمك مصيدًا تجاريًا وقانونيًا أو معتمدًا؛ ولا يُستلم المحار المصيد ترفيهيًا (البند 3-201.14).'),
       ('Keep the tag or label attached until the container is empty, record the date the last shellfish was served, and keep the tag for 90 calendar days from that date (§3-203.12).', 'أبقِ البطاقة ملصقة حتى تفرغ العبوة، وسجّل تاريخ تقديم آخر محارة، واحتفظ بالبطاقة 90 يومًا تقويميًا من ذلك التاريخ (البند 3-203.12).')) +
    mistakes(('Treating lemon juice or marinating as a parasite control.', 'اعتبار عصير الليمون أو التتبيل ضابطًا للطفيليات.'),
             ('Throwing away shellfish tags at the end of service.', 'رمي بطاقات المحار في نهاية الخدمة.'),
             ('Serving raw fish from an unknown source.', 'تقديم سمك نيئ من مصدر مجهول.')) +
    advice('ask suppliers for a written parasite-destruction statement and file it with the delivery note; it is faster than freezing your own fish.',
           'اطلب من الموردين بيانًا كتابيًا بقتل الطفيليات واحفظه مع إشعار التسليم؛ فهو أسرع من تجميد السمك بنفسك.'))

OBJ['allergens'] = objectives(
    ('Identify fish, crustacean and mollusc allergen groups and hidden sources.', 'تحديد مجموعات حساسية السمك والقشريات والرخويات والمصادر الخفية.'),
    ('Prevent cross-contact in frying and preparation.', 'منع الانتقال العرضي في القلي والتحضير.'))
EXT['allergens'] = (
    P('Fish and crustaceans are both among the nine major US allergens; the EU and UK lists name crustaceans, fish and molluscs separately. A guest allergic to one group is not necessarily allergic to another, but never assume: ask which are avoided and handle each as its own allergen. Anchovy in dressings, fish sauce, shrimp paste, fumet and stock are common hidden sources.',
      'السمك والقشريات كلاهما من المسببات التسعة الكبرى في الولايات المتحدة؛ وقوائم الاتحاد الأوروبي وبريطانيا تسمي القشريات والأسماك والرخويات منفصلة. وقد لا يكون من لديه حساسية من مجموعة حساسًا لغيرها، لكن لا تفترض: اسأل عما يتجنبه وعامل كل مجموعة مسببًا مستقلًا. والأنشوجة في التتبيلات وصلصة السمك ومعجون الجمبري والفوميه والمرق مصادر خفية شائعة.') +
    mistakes(('Frying allergen-free food in seafood oil.', 'قلي طعام خالٍ من المسبب في زيت المأكولات البحرية.'),
             ('Using one tong for prawns and fish.', 'استخدام ملقط واحد للجمبري والسمك.')) +
    advice('keep a seafood allergen line on the matrix: species, sauce, stock and fryer for every dish.',
           'اجعل في المصفوفة بند مسببات المأكولات البحرية: النوع والصلصة والمرق والقلاية لكل طبق.'))

OBJ['yield'] = objectives(
    ('Calculate yield and cost per usable kilo for seafood.', 'حساب العائد والتكلفة للكيلو الصالح من المأكولات البحرية.'),
    ('Diagnose common quality defects.', 'تشخيص عيوب الجودة الشائعة.'))

# ------------------------------------------------ P12b depth pass (verified: FDA Fish and Fishery Products Hazards and Controls Guidance, ch. 7)
_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('safety',
  H('Histamine (scombrotoxin): what the FDA guidance states', 'الهيستامين (سم السكومبرويد): ما يذكره إرشاد FDA') +
  P('The FDA Hazards and Controls Guidance (chapter 7) associates scombrotoxin poisoning primarily with tuna, mahi-mahi, marlin and bluefin; other species are listed in the guidance’s own table. In illness cases the histamine level has been above 200 ppm and often above 500 ppm. A level of 50 ppm histamine in the edible portion is used as a guidance level for rejection. Once histamine has formed it cannot be removed by heat (including canning/retorting) or by freezing, so the only control is temperature from the moment of catch.',
    'يربط الفصل 7 من إرشاد FDA للمخاطر والضوابط التسمم بالسكومبرويد بصورة أساسية بالتونة وماهي ماهي والمارلن والبلوفيش؛ وتُذكر أنواع أخرى في جدول الإرشاد نفسه. وفي حالات المرض كان مستوى الهيستامين فوق 200 جزء في المليون وغالبًا فوق 500. ويُستخدم مستوى 50 جزءًا في المليون في الجزء الصالح للأكل كمستوى إرشادي للرفض. وبعد تكوّن الهيستامين لا يزيله الطهي (بما فيه التعليب) ولا التجميد، فالضابط الوحيد هو الحرارة منذ لحظة الصيد.') +
  TABLE([('Condition (fresh fish not previously frozen or heat-processed)', 'الحالة (سمك طازج لم يُجمَّد أو يُعالج حراريًا من قبل)'), ('Cumulative exposure above 4.4°C (40°F)', 'التعرض التراكمي فوق 4.4°م (40°ف)')], [
    [('If any part of the time is above 21.1°C (70°F)', 'إذا كان أي جزء من الوقت فوق 21.1°م (70°ف)'), ('No more than 4 hours', '4 ساعات على الأكثر')],
    [('If no part of the time is above 21.1°C (70°F)', 'إذا لم يكن أي جزء من الوقت فوق 21.1°م (70°ف)'), ('No more than 8 hours', '8 ساعات على الأكثر')]]) +
  P('For fish previously frozen or heat-processed and open to recontamination the guidance gives 12 hours (any time above 21.1°C) or 24 hours (none above 21.1°C). These limits are for processors and primary suppliers; for the kitchen they mean: receive scombroid fish cold with a temperature record, keep it on ice, and reject fish that has been out of temperature or shows any sign of decomposition. Ask suppliers for their time-and-temperature records.',
    'وللسمك المجمد أو المعالج حراريًا سابقًا والمعرض لإعادة التلوث يعطي الإرشاد 12 ساعة (إذا كان أي وقت فوق 21.1°م) أو 24 ساعة (إذا لم يكن فوقها). وهذه الحدود للمعالجين والموردين الأوائل؛ وللمطبخ تعني: استلم سمك السكومبرويد باردًا مع سجل حرارة، وأبقِه على الثلج، وارفض السمك الذي تعرض لحرارة غير مناسبة أو تظهر عليه أي علامة تحلل. واطلب من الموردين سجلات الزمن والحرارة.') +
  NOTE('Do not rely on smell or appearance alone. A guest who becomes ill soon after eating these fish needs medical attention; report the lot to the supplier and, where required, the authority, and keep a sample.',
       'لا تعتمد على الرائحة أو المظهر وحدهما. والضيف الذي يمرض بعد وقت قصير من أكل هذه الأسماك يحتاج رعاية طبية؛ أبلغ المورد وعند الاقتضاء الجهة الرقابية عن التشغيلة واحتفظ بعينة.'))

_ins('safety',
  H('Parasite destruction by freezing (FDA Food Code 2026 §3-402.11)', 'قتل الطفيليات بالتجميد (قانون FDA 2026 البند 3-402.11)') +
  P('Raw, raw-marinated, partially cooked or marinated-partially cooked fish served ready to eat must first be frozen by one of two routes: −20°C (−4°F) or colder for at least 7 days in a freezer; or −35°C (−31°F) or colder until solid and then held at −35°C for at least 15 hours, or at −20°C for at least 24 hours. The code exempts molluscan shellfish, shucked scallop adductor muscle, certain tuna species, certain farmed fish raised on pelleted feed with no live parasites, and rinsed fish eggs removed from the skein.',
    'يجب أولًا تجميد السمك النيئ أو المتبّل النيئ أو المطهو جزئيًا أو المتبّل المطهو جزئيًا المقدم جاهزًا للأكل بإحدى طريقتين: −20°م (−4°ف) أو أقل لمدة 7 أيام على الأقل في الفريزر؛ أو −35°م (−31°ف) أو أقل حتى يتجمد تمامًا ثم الحفظ عند −35°م 15 ساعة على الأقل أو عند −20°م 24 ساعة على الأقل. ويستثني القانون الرخويات وعضلة إغلاق المحار المقشّرة وبعض أنواع التونة وبعض الأسماك المستزرعة على علف مكبّس بلا طفيليات حية وبيض السمك المغسول المنزوع من الكيس.'))

EXTRA_QUIZ = [
 (('Which freezing option meets FDA parasite destruction?', 'أي خيار تجميد يحقق قتل الطفيليات وفق FDA؟'),
  ('−20°C or below for at least 7 days', '−20°م أو أقل 7 أيام على الأقل'), [('−10°C for 24 hours', '−10°م لمدة 24 ساعة'), ('−18°C for 12 hours', '−18°م لمدة 12 ساعة'), ('0°C for 7 days', '0°م لمدة 7 أيام')],
  ('Other options use −35°C.', 'والخيارات الأخرى تستخدم −35°م.')),
 (('Which fish is exempt from the freezing requirement under §3-402.11(B)?', 'أي سمك مستثنى من شرط التجميد في البند 3-402.11(B)؟'),
  ('Aquacultured fish raised and fed as the code describes', 'سمك مستزرع مربّى ومغذّى كما يصف القانون'), [('Wild-caught cod', 'قد بري'), ('Wild herring', 'رنجة برية'), ('Any fish sold as “sushi grade”', 'أي سمك يُباع باسم «درجة سوشي»')],
  ('“Sushi grade” has no regulatory meaning.', 'مصطلح «درجة سوشي» لا معنى تنظيميًا له.')),
 (('Shellfish tags must be kept for:', 'مدة حفظ بطاقات المحار:'),
  ('90 calendar days from the date the last shellfish was served', '90 يومًا تقويميًا من تاريخ تقديم آخر محارة'), [('7 days', '7 أيام'), ('30 days', '30 يومًا'), ('One year', 'سنة')],
  ('§3-203.12.', 'البند 3-203.12.')),
 (('Frozen fish in a bag labelled “keep frozen until used” should be thawed:', 'سمك مجمد في كيس مكتوب عليه «يبقى مجمدًا حتى الاستخدام» يُذاب:'),
  ('After removing it from the package', 'بعد إخراجه من العبوة'), [('Inside the bag in the refrigerator', 'داخل الكيس في الثلاجة'), ('Inside the bag on the counter', 'داخل الكيس فوق الطاولة'), ('Inside the bag in warm water', 'داخل الكيس في ماء دافئ')],
  ('Thawing in the bag risks botulinum type E toxin.', 'الإذابة داخل الكيس تخاطر بسم البوتولينوم النوع E.')),
 (('In allergen management, fish and crustaceans are:', 'في إدارة الحساسية، السمك والقشريات:'),
  ('Separate allergen groups to be handled and declared separately', 'مجموعتا حساسية منفصلتان تعالجان وتعلنان على حدة'), [('One group', 'مجموعة واحدة'), ('Not allergens', 'ليستا من المسببات'), ('Allergens only in Europe', 'مسببات في أوروبا فقط')],
  ('A guest may react to one group only, but never assume.', 'قد يتحسس الضيف لمجموعة فقط، لكن لا تفترض.')),
 (('The “10 minutes per 2.5 cm” guide for fish is:', 'دليل «10 دقائق لكل 2.5 سم» للسمك هو:'),
  ('A rule of thumb to be confirmed with a probe', 'قاعدة تقريبية تُؤكَّد بالمسبار'), [('An FDA legal limit', 'حد قانوني من FDA'), ('A guarantee of safety', 'ضمان للسلامة'), ('Only for microwave cooking', 'لطهي الميكروويف فقط')],
  ('The FDA reference is 63°C for 15 s.', 'ومرجع FDA هو 63°م لمدة 15 ثانية.')),
 (('A guest asks for salmon cooked medium-rare. This is:', 'يطلب ضيف سلمونًا متوسط النضج. هذا:'),
  ('Allowed only under the code’s conditions with a consumer advisory', 'مسموح بشروط القانون فقط مع تنبيه للمستهلك'), [('Always allowed', 'مسموح دائمًا'), ('Allowed with a verbal warning only', 'مسموح بتحذير شفهي فقط'), ('Never allowed anywhere', 'ممنوع في كل مكان')],
  ('§3-401.11(C)–(D) and §3-603.11.', 'البنود 3-401.11(C)–(D) و3-603.11.')),
 (('Chilled fish is delivered at 9°C. You should:', 'وصل سمك مبرد بحرارة 9°م. ماذا تفعل؟'),
  ('Reject and record it', 'ترفضه وتسجل'), [('Accept and ice it', 'تقبله وتثلجه'), ('Cook it at once and keep quiet', 'تطهوه فورًا دون إبلاغ'), ('Freeze it', 'تجمده')],
  ('It exceeds the 5°C receiving limit.', 'يتجاوز حد الاستلام 5°م.')),
 (('A 5.0 kg whole fish gives 2.0 kg of fillets. The yield is:', 'سمكة كاملة 5.0 كجم أعطت 2.0 كجم فيليه. العائد:'),
  ('40%', '40%'), [('25%', '25%'), ('60%', '60%'), ('250%', '250%')],
  ('Fillet weight ÷ whole weight × 100.', 'وزن الفيليه ÷ الوزن الكامل × 100.')),
]

EXTRA_REFS_DEPTH = [('U.S. FDA. <i>Fish and Fishery Products Hazards and Controls Guidance</i>, chapter 7 (scombrotoxin/histamine).', 'https://www.fda.gov/files/food/published/Fish-and-Fishery-Products-Hazards-and-Controls-Guidance-Chapter-7-Download.pdf')]
EXTRA_REFS = [
 ('U.S. Food and Drug Administration. <i>Food Code 2026</i> (published 30 September 2026): §§3-201.14, 3-201.15, 3-202.17, 3-202.18, 3-203.12, 3-401.11, 3-402.11, 3-402.12, 3-501.13, 3-502.12, 3-603.11.', 'https://www.fda.gov/media/194741/download?attachment'),
]
EXTRA_REFS_DEPTH.append(('U.S. FDA. <i>Food Code 2026</i> (§3-402.11).', 'https://www.fda.gov/media/194741/download?attachment='))
EXTRA_REFS = EXTRA_REFS + EXTRA_REFS_DEPTH
