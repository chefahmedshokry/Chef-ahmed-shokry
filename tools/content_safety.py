from lib import t, P, H, UL, OL, NOTE, TABLE

CHAPTERS = []
def ch(slug, en, ar, *blocks):
    CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('hazards', 'Food safety foundations and hazard types', 'أسس سلامة الغذاء وأنواع المخاطر',
 P('<b>Food safety</b> is the assurance that food will not harm the consumer when it is prepared and eaten as intended. <b>Food hygiene</b> is the set of conditions and practices that achieve it. A <b>hazard</b> is an agent in food that can cause harm; <b>risk</b> is how likely and how serious that harm is.',
   '<b>سلامة الغذاء</b> هي ضمان ألا يضر الغذاء المستهلك عند تحضيره وتناوله بالطريقة المقصودة. و<b>صحة الغذاء</b> هي الظروف والممارسات التي تحقق ذلك. و<b>الخطر Hazard</b> عامل في الغذاء يمكن أن يسبب ضررًا، أما <b>درجة المخاطرة Risk</b> فهي احتمال حدوث الضرر وشدته.'),
 TABLE([('Hazard','الخطر'),('Examples','أمثلة'),('Main controls','الضوابط الرئيسية')], [
  [('Biological','بيولوجي'),('Bacteria, viruses, parasites, toxins made by microbes','بكتيريا وفيروسات وطفيليات وسموم ميكروبية'),('Time and temperature, hygiene, safe sources','الزمن والحرارة والنظافة والمصادر الآمنة')],
  [('Chemical','كيميائي'),('Cleaning chemicals, pesticide residue, natural toxins, excess additives','مواد التنظيف وبقايا المبيدات والسموم الطبيعية والإضافات الزائدة'),('Approved suppliers, labelled separate storage, measured dosing','موردون معتمدون وتخزين منفصل معلّم وجرعات مقاسة')],
  [('Physical','فيزيائي'),('Glass, metal, plastic, bone fragments, stones, hair','زجاج ومعدن وبلاستيك وشظايا عظام وحصى وشعر'),('Maintenance, sieving, glass and blade policy, inspection','الصيانة والغربلة وسياسة الزجاج والشفرات والفحص')],
  [('Allergen','مسببات الحساسية'),('Undeclared milk, egg, nuts, sesame and others','حليب أو بيض أو مكسرات أو سمسم وغيرها دون إعلان'),('Matrix, segregation, accurate communication','المصفوفة والفصل والتواصل الدقيق')],
 ]),
 NOTE('<b>WHO Five Keys to Safer Food:</b> keep clean; separate raw and cooked; cook thoroughly; keep food at safe temperatures; use safe water and raw materials. Use them for briefings; a commercial kitchen still needs a documented system.',
      '<b>المفاتيح الخمسة لمنظمة الصحة العالمية:</b> حافظ على النظافة؛ افصل النيئ عن المطهو؛ اطهُ جيدًا؛ احفظ الطعام عند حرارة آمنة؛ استخدم ماءً وخامات آمنة. استخدمها في الإيجاز اليومي، لكن المطبخ التجاري يحتاج أيضًا إلى نظام موثق.'))

ch('microbiology', 'Food microbiology and foodborne illness', 'ميكروبيولوجيا الغذاء والأمراض المنقولة بالغذاء',
 P('Bacteria can multiply in food; viruses and parasites do not multiply in food but are carried by it. Bacterial growth depends on <b>food, acidity, time, temperature, oxygen and moisture</b>. The kitchen controls time and temperature most directly. Food that looks and smells normal can still cause illness.',
   'تتكاثر البكتيريا في الغذاء، أما الفيروسات والطفيليات فلا تتكاثر فيه لكنه ينقلها. ويعتمد نمو البكتيريا على <b>الغذاء والحموضة والزمن والحرارة والأكسجين والرطوبة</b>، وأكثر ما يتحكم فيه المطبخ مباشرة هو الزمن والحرارة. والغذاء الذي يبدو سليمًا في الشكل والرائحة قد يسبب المرض.'),
 TABLE([('Organism','الكائن'),('Typical kitchen sources','مصادره المعتادة في المطبخ'),('Key control','الضابط الأساسي')], [
  [('<i>Salmonella</i>'),('Poultry, eggs, meat, produce, ill handlers','الدواجن والبيض واللحوم والخضراوات والعاملون المرضى'),('Cook, prevent cross-contamination','الطهي ومنع التلوث المتبادل')],
  [('<i>Campylobacter</i>'),('Raw poultry, unpasteurised milk','الدواجن النيئة والحليب غير المبستر'),('Do not wash raw poultry; cook fully','عدم غسل الدواجن النيئة وتمام الطهي')],
  [('STEC <i>(E. coli)</i>'),('Minced beef, raw produce','اللحم البقري المفروم والخضراوات النيئة'),('Cook minced meat through; wash produce','طهي المفروم تمامًا وغسل الخضراوات')],
  [('<i>Listeria monocytogenes</i>'),('Chilled ready-to-eat foods, soft cheese, smoked fish','الأغذية المبردة الجاهزة والجبن الطري والسمك المدخن'),('It grows in the refrigerator: limit shelf life, clean drains and slicers','ينمو في الثلاجة: قلّل الصلاحية ونظف المصارف وآلات التقطيع')],
  [('<i>Clostridium perfringens</i>'),('Large batches of stew, sauce, meat','الكميات الكبيرة من اليخنات والصلصات واللحوم'),('Rapid cooling, thorough reheating','تبريد سريع وإعادة تسخين جيدة')],
  [('<i>Bacillus cereus</i>'),('Cooked rice, pasta, starches','الأرز المطهو والمكرونة والنشويات'),('Hold hot or cool rapidly; toxin may survive reheating','حفظ ساخن أو تبريد سريع؛ السم قد يقاوم إعادة التسخين')],
  [('<i>Staphylococcus aureus</i>'),('Hands, nose, skin lesions','اليدان والأنف وجروح الجلد'),('Handwashing, cover wounds, limit handling','غسل اليدين وتغطية الجروح وتقليل اللمس')],
  [('<i>Clostridium botulinum</i>'),('Faulty canning, garlic in oil, unvalidated vacuum packing','التعليب الخاطئ والثوم في الزيت والتفريغ دون تحقق'),('Validated process only; chill','عملية متحقق منها فقط مع التبريد')],
  [('Norovirus, hepatitis A','نوروفيروس والتهاب الكبد A'),('Ill food handlers, shellfish, contaminated water','العاملون المرضى والمحار والماء الملوث'),('Exclude ill staff, handwashing, approved shellfish','استبعاد المرضى وغسل اليدين ومحار من مصدر معتمد')],
  [('Parasites (e.g. <i>Anisakis</i>)','الطفيليات (مثل <i>Anisakis</i>)'),('Raw or lightly cooked fish','السمك النيئ أو قليل الطهي'),('Validated freezing or cooking','التجميد المتحقق منه أو الطهي')],
 ]),
 H('Professional response to a complaint','الاستجابة المهنية لشكوى مرضية'),
 OL(('Record who, what was eaten, when, symptoms and onset time.','سجّل الشخص وما تناوله ومتى والأعراض ووقت بدئها.'),('Hold and label any remaining food; do not discard evidence.','احتجز المتبقي من الطعام وعلّمه ولا تتلف الدليل.'),('Inform management and the food safety lead; follow legal notification duties.','أبلغ الإدارة ومسؤول سلامة الغذاء واتبع واجبات الإخطار القانونية.'),('Review logs, staff illness reports and suppliers. Do not speculate to the guest or admit a cause before investigation.','راجع السجلات وبلاغات مرض العاملين والموردين. لا تخمّن للضيف ولا تقر بسبب قبل التحقيق.')))

ch('chemical-physical', 'Chemical and physical hazards', 'المخاطر الكيميائية والفيزيائية',
 UL(('Store chemicals below and away from food, in labelled original or clearly identified containers. Never reuse a food container for a chemical or the reverse.','خزّن الكيماويات أسفل الغذاء وبعيدًا عنه في عبوات أصلية أو معرّفة بوضوح، ولا تستخدم عبوة غذاء لمادة كيميائية أو العكس.'),
    ('Keep safety data sheets available and dilute only as the label states.','احتفظ بصحائف بيانات السلامة وخفف فقط حسب تعليمات العبوة.'),
    ('Natural toxins: green or sprouting potatoes, raw or undercooked kidney beans, certain fish (scombroid histamine, ciguatera) and wild mushrooms need specific controls. Cooking does not destroy histamine.','السموم الطبيعية: البطاطس الخضراء أو المنبتة، والفاصوليا الحمراء النيئة أو غير تامة الطهي، وبعض الأسماك (الهيستامين وسيجواتيرا)، والفطر البري تحتاج ضوابط خاصة. الطهي لا يقضي على الهيستامين.'),
    ('Use an approved-supplier list for mushrooms and seafood.','اعتمد قائمة موردين معتمدين للفطر والمأكولات البحرية.'),
    ('Physical controls: covered lights, no loose glass in preparation areas, counted blades, intact utensils, sieved flour, a metal-scourer ban and a recorded breakage procedure.','الضوابط الفيزيائية: أغطية للمصابيح، ومنع الزجاج المكشوف في مناطق التحضير، وعدّ الشفرات، وأدوات سليمة، ونخل الدقيق، ومنع سلك الجلي المعدني، وإجراء مسجل للكسر.')),
 NOTE('<b>Glass breakage:</b> stop, isolate the area, discard all exposed food, clean, inspect, and record before restarting.','<b>عند كسر الزجاج:</b> أوقف العمل واعزل المنطقة وأتلف كل طعام مكشوف ونظّف وافحص وسجّل قبل استئناف العمل.'))

ch('allergens', 'Allergen management', 'إدارة مسببات الحساسية',
 P('A food allergy can cause a severe, rapid reaction from a very small amount. Cooking does not reliably remove allergens, and removing a visible ingredient from a finished plate does not make it safe.',
   'قد تسبب الحساسية الغذائية تفاعلًا شديدًا وسريعًا من كمية ضئيلة جدًا. والطهي لا يزيل مسببات الحساسية بصورة يُعتمد عليها، ونزع المكوّن الظاهر من الطبق الجاهز لا يجعله آمنًا.'),
 TABLE([('EU / UK: 14 declarable','الاتحاد الأوروبي وبريطانيا: 14 مسببًا'),('US: 9 major','الولايات المتحدة: 9 رئيسية')], [
  [('Cereals containing gluten, crustaceans, eggs, fish, peanuts, soybeans, milk, tree nuts, celery, mustard, sesame, sulphur dioxide and sulphites (above 10 mg/kg or mg/L), lupin, molluscs','الحبوب المحتوية على الجلوتين، القشريات، البيض، الأسماك، الفول السوداني، الصويا، الحليب، المكسرات، الكرفس، الخردل، السمسم، ثاني أكسيد الكبريت والكبريتيت (أكثر من 10 ملجم/كجم أو لتر)، الترمس، الرخويات'),
   ('Milk, egg, fish, crustacean shellfish, tree nuts, wheat, peanuts, soybeans, sesame','الحليب، البيض، الأسماك، القشريات، المكسرات، القمح، الفول السوداني، الصويا، السمسم')],
 ]),
 P('Lists differ by country. Apply the list required where you operate and record any extra allergen a guest reports.','تختلف القوائم بين الدول. طبّق القائمة المطلوبة في بلد التشغيل، وسجّل أي مسبب إضافي يبلغ عنه الضيف.'),
 H('Service procedure','إجراء الخدمة'),
 OL(('Order taker records the allergy and table, and tells the chef in charge directly.','يسجل آخذ الطلب الحساسية ورقم المائدة ويبلغ الشيف المسؤول مباشرة.'),
    ('Chef checks current recipe and labels, including stocks, pastes, oils and fryer use.','يراجع الشيف الوصفة الحالية والملصقات بما فيها المرق والمعاجين والزيوت واستخدام المقلاة.'),
    ('Wash hands; use cleaned or dedicated equipment; prepare separately and cover.','اغسل اليدين واستخدم أدوات منظفة أو مخصصة وحضّر منفصلًا وغطِّ.'),
    ('One named person delivers the plate and confirms it to the guest.','شخص محدد يسلّم الطبق ويؤكده للضيف.'),
    ('If it cannot be made safely, say so honestly. In a reaction, call emergency services at once.','إن تعذر إعداده بأمان فصرّح بذلك. وعند حدوث تفاعل اتصل بالطوارئ فورًا.')))

ch('hygiene', 'Personal hygiene, handwashing and illness reporting', 'النظافة الشخصية وغسل اليدين والإبلاغ عن المرض',
 H('Handwashing (FDA Food Code: at least 20 seconds)','غسل اليدين (قانون FDA: 20 ثانية على الأقل)'),
 OL(('Rinse under warm running water.','اشطف بماء جارٍ دافئ.'),('Apply soap and rub hands, between fingers, thumbs, under nails and exposed arms for 10–15 seconds.','ضع الصابون وافرك اليدين وما بين الأصابع والإبهامين وتحت الأظافر والساعدين المكشوفين 10–15 ثانية.'),('Rinse thoroughly.','اشطف جيدًا.'),('Dry with a single-use towel or approved dryer; avoid recontaminating on taps and doors.','جفف بمنديل أحادي الاستخدام أو مجفف معتمد، وتجنب إعادة التلوث من الصنبور والأبواب.')),
 P('<b>When:</b> before starting; after the toilet, breaks, smoking, coughing, waste, cleaning or touching face; between raw and ready-to-eat work; before new gloves. Gloves never replace handwashing.','<b>متى:</b> قبل البدء، وبعد دورة المياه والاستراحة والتدخين والسعال والنفايات والتنظيف ولمس الوجه، وبين العمل على النيئ والجاهز للأكل، وقبل ارتداء قفاز جديد. القفاز لا يغني عن غسل اليدين.'),
 H('Written employee illness policy (FDA Food Code 2026)','سياسة مكتوبة لمرض العاملين (قانون FDA 2026)'),
 P('Maintain a written employee health and illness policy and make it available as required by the adopted code. It should define how employees report symptoms and diagnoses, who receives the report, when duties must be restricted or the employee excluded, return-to-work criteria, and the manager’s documentation and notification responsibilities. Apply the jurisdiction-specific rules; do not treat a generic 24- or 48-hour interval as universal.','احتفظ بسياسة مكتوبة لصحة العاملين والإبلاغ عن المرض، وأتحها وفق ما يتطلبه القانون المعتمد. يجب أن تحدد كيفية إبلاغ العاملين عن الأعراض والتشخيصات، والشخص الذي يتلقى البلاغ، ومتى تُقيّد المهام أو يُستبعد العامل، وشروط العودة للعمل، ومسؤوليات المدير في التوثيق والإخطار. طبّق قواعد الجهة المحلية؛ ولا تعتبر مدة 24 أو 48 ساعة قاعدة عالمية موحدة.'),
 H('Report before and during a shift','أبلغ قبل الوردية وأثناءها'),
 P('Vomiting, diarrhoea, jaundice, sore throat with fever, or an infected open wound; and a diagnosis of norovirus, hepatitis A, <i>Shigella</i>, STEC, typhoid fever or nontyphoidal <i>Salmonella</i>. The manager restricts or excludes according to local law. A common rule for vomiting or diarrhoea is to stay away until at least 24–48 hours symptom-free; confirm yours.','القيء، الإسهال، اليرقان، التهاب الحلق المصحوب بحمى، أو جرح مفتوح ملتهب؛ وتشخيص نوروفيروس أو التهاب الكبد A أو <i>Shigella</i> أو STEC أو حمى التيفود أو <i>Salmonella</i> غير التيفية. يقيّد المدير العامل أو يستبعده وفق القانون المحلي. ومن القواعد الشائعة في القيء والإسهال الابتعاد حتى مرور 24–48 ساعة على الأقل دون أعراض؛ تأكد من القاعدة عندكم.'),
 UL(('Clean uniform, hair restraint, short clean nails, no hand jewellery beyond what the local code allows.','زي نظيف وغطاء شعر وأظافر قصيرة نظيفة ودون حلي في اليدين إلا ما يسمح به القانون المحلي.'),('Cover cuts with a visible waterproof dressing and a glove.','غطِّ الجروح بضمادة مقاومة للماء ظاهرة اللون وقفاز.'),('Taste with a clean spoon each time.','تذوق بملعقة نظيفة كل مرة.')))

ch('receiving-storage', 'Receiving and storage controls', 'ضوابط الاستلام والتخزين',
 H('At the dock','عند الاستلام'),
 OL(('Receive at a planned time with a probe, scale and specification.','استلم في موعد مخطط ومعك المسبار والميزان والمواصفة.'),('Check vehicle cleanliness, supplier approval, packaging, dates and labels.','افحص نظافة السيارة واعتماد المورد والعبوات والتواريخ والملصقات.'),('Chilled high-risk food: 5°C or below (FDA), unless law permits otherwise for that item. Frozen food must be solid with no sign of thawing.','الغذاء المبرد عالي الخطورة: 5°م أو أقل (FDA) ما لم يسمح القانون بغير ذلك للصنف. المجمد يكون صلبًا دون آثار ذوبان.'),('Reject, record the reason and tell purchasing.','ارفض وسجّل السبب وأبلغ المشتريات.'),('Put away chilled and frozen items first.','خزّن المبرد والمجمد أولًا.')),
 H('Cold room order, top to bottom','ترتيب غرفة التبريد من الأعلى للأسفل'),
 OL(('Ready-to-eat and cooked food','الأغذية الجاهزة للأكل والمطهوة'),('Washed fruit and vegetables','الخضراوات والفاكهة المغسولة'),('Raw fish and seafood','السمك والمأكولات البحرية النيئة'),('Raw whole beef, veal and lamb','قطع البقري والعجل والضأن النيئة'),('Raw minced meat','اللحم المفروم النيئ'),('Raw poultry','الدواجن النيئة')),
 P('Keep unwashed produce separate and protected. Store food covered, labelled and off the floor. Apply FEFO (first expired, first out) and FIFO.','احفظ الخضراوات غير المغسولة منفصلة ومحمية. خزّن الطعام مغطى وملصقًا ومرفوعًا عن الأرض. طبّق FEFO (الأقرب انتهاءً يخرج أولًا) وFIFO.'))

ch('cross-cleaning', 'Cross-contamination, cleaning and sanitizing', 'التلوث المتبادل والتنظيف والتطهير',
 P('<b>Cleaning</b> removes visible soil and food residue. <b>Sanitizing (disinfection)</b> reduces microorganisms to a safe level. A dirty surface cannot be sanitized effectively.','<b>التنظيف</b> يزيل الأوساخ وبقايا الطعام. و<b>التطهير</b> يقلل الميكروبات إلى مستوى آمن. ولا يمكن تطهير سطح متسخ بفاعلية.'),
 OL(('Remove food and scrape.','أزل الطعام واكشط البقايا.'),('Wash with detergent.','اغسل بالمنظف.'),('Rinse.','اشطف.'),('Sanitize at the labelled concentration, temperature and contact time; verify with test strips.','طهّر بالتركيز والحرارة وزمن التلامس المذكورة على العبوة وتحقق بشرائط الاختبار.'),('Air-dry and protect.','اترك ليجف بالهواء واحمِه.')),
 TABLE([('Item','العنصر'),('Frequency','التكرار'),('Verification','التحقق')], [
  [('Boards, knives, probes','الألواح والسكاكين والمسبار'),('Between tasks; after raw food','بين المهام وبعد الطعام النيئ'),('Visual, test strips','نظري وشرائط اختبار')],
  [('Slicer, mincer','آلة التقطيع والمفرمة'),('Dismantle after raw use and at set intervals; follow local code (commonly every 4 h in continuous use)','تفكك بعد استخدام النيئ وعلى فترات محددة وفق القانون (شائعًا كل 4 ساعات عند الاستمرار)'),('Supervisor check, swab plan','فحص المشرف وخطة المسحات')],
  [('Floors, drains','الأرضيات والمصارف'),('Daily and as needed','يوميًا وعند الحاجة'),('Closing checklist','قائمة الإغلاق')],
  [('Hoods, cold rooms, ice machine','الشفاطات وغرف التبريد وماكينة الثلج'),('Scheduled by risk and manufacturer','حسب المخاطر وتعليمات الشركة'),('Signed record','سجل موقع')],
 ]),
 P('Prevent cross-contamination by separating in space or time, using colour coding where it helps, keeping cloths controlled and never placing cooked food on a tray that held raw food.','امنع التلوث المتبادل بالفصل المكاني أو الزمني، والترميز اللوني حيث يفيد، وضبط قطع القماش، وعدم وضع المطهو على صينية حملت النيئ.'))

ch('pests', 'Pest control', 'مكافحة الآفات',
 P('Integrated pest management prevents entry, removes food, water and shelter, monitors, and treats only with a licensed contractor.','تقوم الإدارة المتكاملة للآفات على منع الدخول، وإزالة الغذاء والماء والمأوى، والمراقبة، والمعالجة بواسطة شركة مرخصة فقط.'),
 UL(('Seal gaps; use door closers and screens.','سد الفتحات واستخدم غالقات الأبواب والشبك.'),('Check deliveries and discard infested stock.','افحص التوريدات وأتلف المخزون المصاب.'),('Keep waste covered and removed; clean under equipment.','غطِّ النفايات وأزلها ونظف تحت المعدات.'),('Keep a sighting log, device map and contractor reports. Never spray pesticide around open food.','احتفظ بسجل المشاهدات وخريطة المصائد وتقارير الشركة. لا ترش المبيدات حول غذاء مكشوف.')))

ch('temperatures', 'Temperature control: cooking, cooling, reheating and holding', 'ضبط الحرارة: الطهي والتبريد وإعادة التسخين والحفظ',
 P('The figures below are from the <b>US FDA Food Code 2026</b>. This is a model code, not automatically the law in every country or locality. Confirm the adopted local code and approved HACCP plan before applying a limit.','الأرقام التالية من <b>قانون الغذاء الأمريكي FDA 2026</b>. وهو نموذج مرجعي وليس قانونًا نافذًا تلقائيًا في كل دولة أو منطقة. تحقق من القانون المحلي المعتمد وخطة الهاسب قبل تطبيق أي حد.'),
 TABLE([('Food or step','الغذاء أو الخطوة'),('FDA reference','مرجع FDA')], [
  [('Poultry, stuffing, stuffed foods','الدواجن والحشوات والأغذية المحشوة'),('74°C, instantaneous','74°م لحظيًا')],
  [('Minced meat, minced fish','اللحم والسمك المفروم'),('68°C for 17 s','68°م لمدة 17 ثانية')],
  [('Fish and intact meat; raw eggs cooked to order','السمك واللحم السليم؛ البيض المطهو حسب الطلب'),('63°C for 15 s','63°م لمدة 15 ثانية')],
  [('Whole meat roasts','قطع التحمير الكبيرة'),('Time–temperature table, e.g. 62.8°C for 4 min','جدول زمن وحرارة، مثل 62.8°م لمدة 4 دقائق')],
  [('Plant food for hot holding','أغذية نباتية للحفظ الساخن'),('57°C','57°م')],
  [('Microwave-cooked raw animal food','غذاء حيواني نيئ مطهو بالميكروويف'),('74°C in all parts, then stand covered 2 min','74°م في جميع الأجزاء ثم يترك مغطى دقيقتين')],
  [('Cooling','التبريد'),('57°C to 21°C in 2 h; to 5°C within 6 h total','من 57°م إلى 21°م خلال ساعتين، وإلى 5°م خلال 6 ساعات إجمالًا')],
  [('Reheating for hot holding','إعادة التسخين للحفظ الساخن'),('74°C for 15 s, within 2 h','74°م لمدة 15 ثانية خلال ساعتين')],
  [('Hot / cold holding','الحفظ الساخن / البارد'),('57°C or above / 5°C or below','57°م أو أعلى / 5°م أو أقل')],
 ]),
 NOTE('Cooling: the standard two-stage limits remain 57°C to 21°C within 2 hours, then to 5°C or below within 6 hours total. The 2026 Food Code adds specific cooling-method provisions, including a maximum 2-inch (about 5 cm) food depth for the specified method. Alternative methods must meet the code conditions and regulatory approval where required. Validate cooling on the actual batch, pan, equipment and refrigerator.','التبريد: تظل الحدود القياسية على مرحلتين من 57°م إلى 21°م خلال ساعتين، ثم إلى 5°م أو أقل خلال إجمالي 6 ساعات. ويضيف إصدار 2026 أحكامًا محددة لطرق التبريد، منها ألا يزيد عمق الطعام على بوصتين (نحو 5 سم) للطريقة المحددة. ويجب أن تستوفي الطرق البديلة شروط القانون وموافقة الجهة الرقابية عند اللزوم. تحقّق من التبريد على الدفعة والوعاء والمعدات والثلاجة الفعلية.'),
 NOTE('Chemical sanitizers for food-contact equipment: follow the product label and applicable code. The 2026 FDA Food Code clarifies temperature and test-kit provisions for certain chemical sanitizing solutions. These equipment-sanitizer rules are not produce-wash instructions.','المطهرات الكيميائية لمعدات ملامسة الغذاء: اتبع ملصق المنتج والقانون المعمول به. ويوضح إصدار FDA لعام 2026 أحكام الحرارة وأدوات الاختبار لبعض محاليل التطهير الكيميائي. هذه الأحكام تخص مطهرات المعدات ولا تُعد تعليمات لغسل الخضراوات والفاكهة.'),
 H('Parasite destruction by freezing (fish served raw or partly cooked)','قتل الطفيليات بالتجميد (سمك يقدم نيئًا أو قليل الطهي)'),
 UL(('−20°C or below for at least 7 days (168 h); or','−20°م أو أقل لمدة 7 أيام على الأقل (168 ساعة)، أو'),('−35°C or below until solid, then at −35°C for at least 15 h; or','−35°م أو أقل حتى التصلب ثم عند −35°م لمدة 15 ساعة على الأقل، أو'),('−35°C or below until solid, then at −20°C or below for at least 24 h.','−35°م أو أقل حتى التصلب ثم عند −20°م أو أقل لمدة 24 ساعة على الأقل.')),
 P('The code has species exemptions and record requirements. Freezing does not kill all bacteria.','يتضمن القانون استثناءات لبعض الأنواع ومتطلبات توثيق. والتجميد لا يقضي على كل البكتيريا.'),
 H('Probe calibration (ice-point check)','معايرة المسبار (نقطة الثلج)'),
 OL(('Fill a container with crushed ice, add clean water, stir.','املأ وعاء بثلج مجروش وأضف ماءً نظيفًا وقلّب.'),('Immerse the sensing part without touching the sides; wait to stabilise.','اغمر جزء الاستشعار دون لمس الجوانب وانتظر الثبات.'),('It should read 0°C within the tolerance in your procedure (often ±1°C). Adjust or remove from use and record.','يجب أن يقرأ 0°م ضمن السماحية في إجرائكم (غالبًا ±1°م). اضبطه أو أوقفه وسجّل.')))

ch('haccp', 'HACCP: principles and a worked plan', 'الهاسب: المبادئ وخطة تطبيقية',
 P('<b>HACCP</b> (Hazard Analysis and Critical Control Point) identifies significant hazards and controls them at defined steps. It rests on prerequisite programmes: supplier approval, hygiene, cleaning, pest control, maintenance, allergen control and training.','<b>الهاسب</b> (تحليل المخاطر ونقاط التحكم الحرجة) يحدد المخاطر المهمة ويتحكم فيها عند خطوات محددة. ويقوم على البرامج التمهيدية: اعتماد الموردين والنظافة والتنظيف ومكافحة الآفات والصيانة وضبط الحساسية والتدريب.'),
 H('Five preliminary steps','خمس خطوات تمهيدية'),
 OL(('Assemble the HACCP team.','تكوين فريق الهاسب.'),('Describe the product.','وصف المنتج.'),('Identify intended use and consumers.','تحديد الاستخدام المقصود والمستهلكين.'),('Draw the flow diagram.','رسم مخطط التدفق.'),('Confirm it on site.','تأكيد المخطط في الموقع.')),
 H('Seven principles','المبادئ السبعة'),
 OL(('Conduct a hazard analysis and identify control measures.','تحليل المخاطر وتحديد إجراءات التحكم.'),('Determine critical control points (CCPs).','تحديد نقاط التحكم الحرجة.'),('Establish validated critical limits.','وضع حدود حرجة متحقق منها.'),('Establish a monitoring system.','وضع نظام مراقبة.'),('Establish corrective actions.','وضع الإجراءات التصحيحية.'),('Validate the plan and establish verification.','التحقق من صلاحية الخطة ووضع إجراءات التحقق.'),('Establish documentation and records.','إنشاء التوثيق والسجلات.')),
 H('Worked example: cooked and chilled chicken for banquets','مثال تطبيقي: دجاج مطهو ومبرد للولائم'),
 P('Illustrative only, using FDA limits. A real plan needs your product, equipment and local law.','مثال توضيحي بحدود FDA. الخطة الفعلية تحتاج منتجك ومعداتك وقانون بلدك.'),
 TABLE([('CCP','نقطة التحكم'),('Hazard','الخطر'),('Critical limit','الحد الحرج'),('Monitoring','المراقبة'),('Corrective action','الإجراء التصحيحي'),('Verification','التحقق')], [
  [('Cooking','الطهي'),('Survival of pathogens','بقاء الممرضات'),'74°C',('Probe thickest piece, each batch','قياس أسمك قطعة في كل دفعة'),('Continue cooking; recheck','متابعة الطهي وإعادة القياس'),('Daily log review, calibration','مراجعة يومية ومعايرة')],
  [('Cooling','التبريد'),('Spore germination and growth','إنبات الأبواغ ونموها'),('21°C in 2 h; 5°C in 6 h total','21°م خلال ساعتين و5°م خلال 6 ساعات'),('Time and temperature log','سجل الزمن والحرارة'),('Before 2 h: reheat to 74°C and restart once if the plan allows; otherwise discard','قبل ساعتين: أعد التسخين إلى 74°م وابدأ مرة واحدة إن سمحت الخطة، وإلا أتلف'),('Supervisor sign-off','توقيع المشرف')],
  [('Reheating','إعادة التسخين'),('Growth during holding','النمو أثناء الحفظ'),('74°C within 2 h','74°م خلال ساعتين'),('Probe each batch','قياس كل دفعة'),('Continue if within time; else discard','تابع إن كان ضمن الوقت وإلا أتلف'),('Log review','مراجعة السجل')],
 ]),
 NOTE('A CCP is a step where control is essential. Not every important task is a CCP; many are controlled by prerequisite programmes.','نقطة التحكم الحرجة خطوة يكون التحكم فيها أساسيًا. ليست كل مهمة مهمة نقطة حرجة؛ فكثير منها تضبطه البرامج التمهيدية.'))

ch('records-recall', 'Documentation, traceability, recalls and inspection', 'التوثيق والتتبع وسحب المنتجات والتفتيش',
 P('Records show what actually happened. Write them at the time of the check, sign them, never backfill, and keep them for the period required by law.','تُظهر السجلات ما حدث فعلًا. اكتبها وقت الفحص ووقّعها ولا تملأها بأثر رجعي، واحتفظ بها المدة التي يفرضها القانون.'),
 H('Traceability: one step back, one step forward','التتبع: خطوة للخلف وخطوة للأمام'),
 P('Keep supplier, product, lot, delivery date and, for produced food, batch code, production date and where it was served or sent.','احتفظ بالمورد والمنتج ورقم التشغيلة وتاريخ التوريد، وللمنتج المحضر كود الدفعة وتاريخ الإنتاج وأين قُدّم أو أُرسل.'),
 H('Recall procedure','إجراء السحب'),
 OL(('Verify the notice and identify lots.','تحقق من الإشعار وحدد التشغيلات.'),('Isolate stock and dishes made from it; label “DO NOT USE”.','اعزل المخزون والأطباق المصنعة منه وعلّمها «ممنوع الاستخدام».'),('Inform management and, where required, the authority.','أبلغ الإدارة والجهة المختصة عند الوجوب.'),('Return or destroy as instructed; reconcile quantities and record.','أعد أو أتلف حسب التعليمات وطابق الكميات وسجّل.'),('Run a mock recall periodically and time it.','نفّذ سحبًا تجريبيًا دوريًا وقِس زمنه.')),
 H('Kitchen inspection round','جولة التفتيش'),
 UL(('Temperatures of cold rooms and hot holding match logs.','حرارة غرف التبريد والحفظ الساخن تطابق السجلات.'),('Every container labelled and in date.','كل وعاء ملصق وضمن الصلاحية.'),('Hand sinks stocked and unobstructed.','أحواض غسل اليدين مجهزة وغير معاقة.'),('Raw and ready-to-eat separated; chemicals apart.','النيئ مفصول عن الجاهز والكيماويات بعيدة.'),('Findings have an owner, date and close-out.','لكل ملاحظة مسؤول وموعد وإغلاق.')),
 P('In Egypt the competent authority is the National Food Safety Authority (established by Law No. 1 of 2017); in Dubai, Dubai Municipality. Check their current requirements.','الجهة المختصة في مصر هي الهيئة القومية لسلامة الغذاء (المنشأة بالقانون رقم 1 لسنة 2017)، وفي دبي بلدية دبي. راجع متطلباتهما السارية.'))

ch('troubleshooting', 'Common failures and corrective actions', 'الأخطاء الشائعة والإجراءات التصحيحية',
 TABLE([('Situation','الموقف'),('Immediate action','الإجراء الفوري'),('Root-cause fix','معالجة السبب')], [
  [('Cold room reads 9°C','غرفة التبريد 9°م'),('Check food temperature and duration; move; discard by plan','افحص حرارة الطعام والمدة وانقله وأتلف حسب الخطة'),('Door, seal, loading, service call; add alarm','الباب والإطار والتحميل وطلب الصيانة وإضافة إنذار')],
  [('Soup still 35°C after 3 h','شوربة 35°م بعد 3 ساعات'),('Discard: first cooling limit missed','أتلف: تجاوزت حد التبريد الأول'),('Shallow pans, ice bath, schedule','أوانٍ ضحلة وحمام ثلج وجدولة')],
  [('Unlabelled container','وعاء دون ملصق'),('Discard unless identity and time are certain from records','أتلف ما لم تثبت هويته ووقته من السجلات'),('Labels at every station','ملصقات في كل محطة')],
  [('Same utensil on raw and cooked','أداة واحدة للنيئ والمطهو'),('Hold and assess or discard the cooked food','احتجز المطهو وقيّمه أو أتلفه'),('Extra utensils, retraining','أدوات إضافية وإعادة تدريب')],
  [('Staff member vomits at work','عامل يتقيأ أثناء العمل'),('Send home; discard exposed food; clean with a virucidal procedure','أعده للمنزل وأتلف المكشوف ونظف بإجراء مضاد للفيروسات'),('Illness reporting culture; spill kit','ثقافة الإبلاغ وحقيبة الانسكاب')],
 ]))

import content_safety_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]

_OLD_QUIZ = [
 (('Which organism grows at refrigeration temperatures?','أي كائن ينمو في حرارة الثلاجة؟'), [('Listeria monocytogenes','Listeria monocytogenes'),('Norovirus','نوروفيروس'),('Anisakis','Anisakis')], 0, ('Limit chilled shelf life and clean drains and slicers.','قلّل صلاحية المبردات ونظف المصارف وآلات التقطيع.')),
 (('FDA cooking reference for poultry?','مرجع FDA لطهي الدواجن؟'), [('63°C','63°م'),('68°C','68°م'),('74°C','74°م')], 2, ('Verify your local limit.','تحقق من حدك المحلي.')),
 (('Where does raw poultry go in the cold room?','أين توضع الدواجن النيئة في غرفة التبريد؟'), [('Top shelf','الرف العلوي'),('Bottom shelf','الرف السفلي'),('Beside salads','بجوار السلطات')], 1, ('Drips must not reach other food.','حتى لا تتساقط السوائل على غيرها.')),
 (('Correct order?','ما الترتيب الصحيح؟'), [('Sanitize, then wash','تطهير ثم غسل'),('Scrape, wash, rinse, sanitize, air-dry','كشط وغسل وشطف وتطهير وتجفيف بالهواء'),('Wipe with a dry cloth only','مسح بقماش جاف فقط')], 1, ('Soil blocks sanitizer.','الأوساخ تعطل المطهر.')),
 (('A guest has a sesame allergy and the dish has sesame oil dressing. You should:','ضيف لديه حساسية سمسم والطبق بتتبيلة زيت سمسم. ماذا تفعل؟'), [('Wipe the dressing off','تمسح التتبيلة'),('Prepare a new safe plate separately, or decline honestly','تحضر طبقًا آمنًا جديدًا منفصلًا أو تعتذر بصراحة'),('Use less dressing','تقلل التتبيلة')], 1, ('Traces can trigger a reaction.','الآثار قد تسبب تفاعلًا.')),
 (('Which is a HACCP principle?','أي مما يلي مبدأ من مبادئ الهاسب؟'), [('Establish critical limits','وضع حدود حرجة'),('Choose menu prices','تحديد أسعار القائمة'),('Schedule staff','جدولة العاملين')], 0, ('It is principle 3.','هو المبدأ الثالث.')),
 (('Hands should be washed for at least (FDA):','مدة غسل اليدين على الأقل (FDA):'), [('5 seconds','5 ثوانٍ'),('20 seconds','20 ثانية'),('2 minutes','دقيقتان')], 1, ('With 10–15 seconds of vigorous rubbing.','منها 10–15 ثانية فرك قوي.')),
 (('Chilled chicken arrives at 11°C. You should:','وصل دجاج مبرد بحرارة 11°م. ماذا تفعل؟'), [('Accept and chill quickly','تستلمه وتبرده سريعًا'),('Reject and record','ترفضه وتسجل'),('Cook it immediately without record','تطهوه فورًا دون تسجيل')], 1, ('It exceeds the receiving limit.','تجاوز حد الاستلام.')),
]

# Assessment: 16 questions, 4 options, correct-answer position set by a fixed balanced pattern
# (positions 0-3 each used four times) so the answer cannot be guessed from its place.
_DISTRACTOR = [
 ('Salmonella', 'Salmonella'), ('72°C','72°م'), ('On the middle shelf','الرف الأوسط'), ('Rinse only, then sanitize','شطف فقط ثم تطهير'),
 ('Remove the sesame seeds only','إزالة بذور السمسم فقط'), ('Choose menu items','اختيار أصناف القائمة'), ('10 seconds','10 ثوانٍ'), ('Accept it if it smells fresh','تقبله إن كانت رائحته طازجة')]
_PATTERN = [2, 0, 3, 1, 1, 3, 0, 2, 3, 1, 2, 0, 0, 2, 1, 3]

def _build_quiz():
    base = []
    for (q, opts, ans, why), d in zip(_OLD_QUIZ, _DISTRACTOR):
        correct = opts[ans]
        others = [o for i, o in enumerate(opts) if i != ans] + [d]
        base.append((q, correct, others, why))
    for q, correct, others, why in X.EXTRA_QUIZ:
        base.append((q, correct, others, why))
    out = []
    for n, (q, correct, others, why) in enumerate(base):
        pos = _PATTERN[n]
        opts = others[:pos] + [correct] + others[pos:]
        out.append((q, opts, pos, why))
    return out

QUIZ = _build_quiz()
assert len(QUIZ) == 16 and all(len(o) == 4 for _, o, _, _ in QUIZ)

CHECKLIST = [('Washes hands correctly at the required moments','يغسل اليدين بشكل صحيح في المواقف المطلوبة'),('Calibrates and sanitizes a probe','يعاير المسبار ويطهره'),('Receives and rejects a delivery correctly','يستلم ويرفض التوريد بشكل صحيح'),('Arranges a cold room by risk','يرتب غرفة التبريد حسب المخاطر'),('Completes a two-stage cooling log','يستكمل سجل التبريد على مرحلتين'),('Handles an allergen order end to end','ينفذ طلب حساسية من البداية للنهاية'),('States the CCPs, limits and corrective actions of the station','يذكر نقاط التحكم والحدود والإجراءات التصحيحية لمحطته')]

FORMS = [
 ('temperature-log','Temperature log','سجل درجات الحرارة', [('Date and time','التاريخ والوقت'),('Unit or food','الوحدة أو الغذاء'),('Reading °C','القراءة °م'),('Limit','الحد'),('Action','الإجراء'),('Signature','التوقيع')]),
 ('cooling-log','Cooling log','سجل التبريد', [('Food and batch','الغذاء والدفعة'),('Start time / °C','وقت البدء / °م'),('At 2 h: °C','بعد ساعتين: °م'),('Final time / °C','الوقت النهائي / °م'),('Corrective action','الإجراء التصحيحي'),('Signature','التوقيع')]),
 ('receiving-log','Receiving log','سجل الاستلام', [('Date','التاريخ'),('Supplier','المورد'),('Product and lot','المنتج والتشغيلة'),('Temperature °C','الحرارة °م'),('Accept / reject and reason','قبول / رفض والسبب'),('Signature','التوقيع')]),
 ('cleaning-schedule','Cleaning schedule','جدول التنظيف', [('Area or item','المنطقة أو العنصر'),('Frequency','التكرار'),('Chemical and dilution','المادة والتخفيف'),('Contact time','زمن التلامس'),('Done by','المنفذ'),('Checked by','المراجع')]),
 ('haccp-worksheet','HACCP worksheet','ورقة عمل الهاسب', [('Step','الخطوة'),('Hazard','الخطر'),('Control measure','إجراء التحكم'),('Critical limit','الحد الحرج'),('Monitoring','المراقبة'),('Corrective action','الإجراء التصحيحي')]),
]

REFS = [
 ('U.S. Food and Drug Administration. <i>Food Code 2026</i>.','https://www.fda.gov/food/fda-food-code/food-code-2026'),
 ('U.S. Food and Drug Administration. <i>Summary of Changes in the 2026 FDA Food Code</i>.','https://www.fda.gov/food/fda-food-code/summary-changes-2026-fda-food-code'),
 ('U.S. Food and Drug Administration. <i>Food Code 2022</i> (previous edition for comparison).','https://www.fda.gov/media/164194/download'),
 ('U.S. Food and Drug Administration. <i>The FASTER Act: Sesame Is the Ninth Major Food Allergen</i>.','https://www.fda.gov/food/food-allergies/faster-act-sesame-ninth-major-food-allergen'),
 ('Regulation (EU) No 1169/2011, Annex II (UK retained version).','https://www.legislation.gov.uk/eur/2011/1169/annex/II'),
 ('FAO/WHO Codex Alimentarius. <i>General Principles of Food Hygiene</i>, CXC 1-1969.','https://openknowledge.fao.org/handle/20.500.14283/cc6125en'),
 ('World Health Organization. <i>Five Keys to Safer Food Manual</i>.','https://www.who.int/publications/i/item/9789241594639'),
 ('Egypt. Law No. 1 of 2017 establishing the National Food Safety Authority (UNEP LEAP record).','https://leap.unep.org/en/countries/eg/national-legislation/law-no1-2017-establishing-national-food-safety-authority-nfsa'),
 ('Dubai Municipality. <i>Food Code</i> (2013 edition).','https://dmpmedia.dm.gov.ae/uploads/2024/10/Food-Code-2013-English.pdf'),
]
REFS += X.EXTRA_REFS
