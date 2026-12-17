"""Section 13, part two: Europe, Asia and the Americas."""
from content_cuisines import cu, rc, QUIZ, REFS

# ---------- Italian ----------
cu('italian', 'Italian cuisine', 'المطبخ الإيطالي',
 ('A country unified in 1861, with strongly regional cooking built on seasonal produce and protected local products. In December 2025 UNESCO inscribed Italian cooking as intangible heritage.',
  'دولة توحدت عام 1861 بمطابخ إقليمية قوية تقوم على المنتج الموسمي والمنتجات المحلية المحمية. وفي ديسمبر 2025 أدرجت اليونسكو الطبخ الإيطالي تراثًا غير مادي.'),
 [(('North','الشمال'), ('Butter, rice and polenta; risotto, pesto of Liguria, filled pasta of Emilia','الزبدة والأرز والبولنتا، والريزوتو، وبيستو ليجوريا، والمكرونة المحشوة في إميليا')),
  (('Centre','الوسط'), ('Tuscan beans and bread; Roman pasta; offal cooking','فاصوليا توسكانا وخبزها، ومكرونة روما، وأحشاء الذبيحة')),
  (('South','الجنوب'), ('Durum pasta, tomato, vegetables; Neapolitan pizza','مكرونة القمح الصلب والطماطم والخضار وبيتزا نابولي')),
  (('Islands','الجزر'), ('Sicilian Arab-influenced sweet-sour; Sardinian breads and pecorino','الحلو الحامض المتأثر بالعرب في صقلية، وخبز سردينيا وجبنها'))],
 ('Extra virgin olive oil, durum semolina, tomatoes, aged cheeses, basil, anchovy, capers, balsamic of Modena, rice for risotto.','زيت الزيتون البكر الممتاز وسميد القمح الصلب والطماطم والأجبان المعتقة والريحان والأنشوجة والكبر وخل بلسمك مودينا وأرز الريزوتو.'),
 ('Soffritto, mantecatura (emulsifying fat and starch off heat), pasta finished in its sauce with cooking water, long ragù.','السوفريتو، والمانتيكاتورا (استحلاب الدهن مع النشا خارج النار)، وإنهاء المكرونة في الصلصة بماء سلقها، والراجو الطويل.'),
 [(('Antipasti','المقبلات'), ('Caponata, vitello tonnato, bruschetta','كابوناتا وفيتيلو توناتو وبروسكيتا')), (('Primi','الطبق الأول'), ('Risotto alla milanese, orecchiette, lasagne, minestrone','ريزوتو ميلانو وأوريكيتي ولازانيا ومينستروني')),
  (('Secondi','الطبق الثاني'), ('Ossobuco, saltimbocca, cacciucco','أوسوبوكو وسالتيمبوكا وكاتشوكو')), (('Dolci','الحلويات'), ('Panna cotta, cannoli, tiramisù','بانا كوتا وكانولي وتيراميسو'))],
 ('Carbonara and amatriciana use guanciale (pork); a halal beef or turkey version is an adaptation and must be named as one. Do not add cream to classic carbonara or cacio e pepe.',
  'الكاربونارا والأماتريتشانا تستخدمان الجوانشالي (خنزير)، والنسخة الحلال بلحم بقري أو ديك رومي تعديل يجب ذكره. ولا تضف الكريمة إلى الكاربونارا أو الكاتشو إي بيبي التقليدية.'),
 ('Halal cured beef for guanciale; vinegar and stock for wine; vegetarian hard cheese where rennet matters.','لحم بقري مقدد حلال بدل الجوانشالي، وخل ومرق بدل النبيذ، وجبن صلب نباتي المنفحة عند الحاجة.'),
 ('Open raviolo, clarified tomato water, aged-cheese espuma with precise portions of pasta.','رافيولو مفتوح، وماء طماطم رائق، ورغوة جبن معتق مع حصص مكرونة دقيقة.'),
 ('Cheese and cured-meat origin claims (DOP) must match the invoice.','ادعاءات المنشأ المحمي للأجبان واللحوم يجب أن تطابق الفاتورة.'))
rc('CUI-010', 'Tonnarelli Cacio e Pepe', 'مكرونة كاتشو إي بيبي', 1000, 250, 10, 15,
 [('Tonnarelli or spaghetti, dry','مكرونة تونارللي أو سباجيتي',400),('Pecorino Romano, very finely grated','جبن بيكورينو رومانو مبشور ناعمًا',200),('Black peppercorns','فلفل أسود حب',8),('Water for pasta','ماء السلق',3000,'ml'),('Salt','ملح',15)],
 [('Toast and crush pepper.','حمص الفلفل واسحقه.'),('Boil pasta in less water than usual to concentrate starch.','اسلق المكرونة بماء أقل من المعتاد لتركيز النشا.'),('Make a paste of cheese with cooled starchy water (below boiling).','اصنع عجينة من الجبن بماء النشا بعد أن يهدأ عن الغليان.'),('Toss drained pasta with pepper off heat, then the paste, loosening until glossy.','قلّب المكرونة مع الفلفل خارج النار ثم مع العجينة وخفف حتى تلمع.')],
 ('Serve at once, hot.','تقدم فورًا ساخنة.'), ('Creamy coating, al dente.','كسوة كريمية ومكرونة متماسكة القلب.'), ('Pale glossy sauce, black flecks.','صلصة فاتحة لامعة بنقاط سوداء.'), ('Sharp, salty, peppery.','حاد مالح فلفلي.'),
 ('Wheat, milk.','القمح والحليب.'), ('Water too hot, so the cheese clumps.','ماء شديد السخونة فيتكتل الجبن.'), ('Check rennet source: traditional Pecorino uses animal rennet.','تحقق من مصدر المنفحة، فالبيكورينو التقليدي يستخدم منفحة حيوانية.'), ('Warm bowl, extra pepper.','طبق دافئ مع فلفل إضافي.'))

# ---------- French ----------
cu('french', 'French cuisine', 'المطبخ الفرنسي',
 ('Regional home cooking and a codified professional school (Carême, Escoffier) that shaped the brigade system. The gastronomic meal of the French was inscribed by UNESCO in 2010; baguette craft in 2022.',
  'طبخ منزلي إقليمي ومدرسة مهنية مقننة (كاريم وإسكوفييه) صاغت نظام البريجاد. أدرجت اليونسكو الوجبة الفرنسية عام 2010 وحرفة خبز الباجيت عام 2022.'),
 [(('Normandy and Brittany','نورماندي وبريتاني'), ('Butter, cream, apples, seafood, crêpes','الزبدة والكريمة والتفاح والبحريات والكريب')), (('Lyon and Burgundy','ليون وبورجوندي'), ('Braises, charcuterie, mustard','اليخنات واللحوم المصنعة والخردل')),
  (('South-west and Alsace','الجنوب الغربي والألزاس'), ('Duck confit, cassoulet; choucroute and tarte flambée','كونفي البط والكاسوليه، والشوكروت')), (('Provence','بروفانس'), ('Olive oil, garlic, bouillabaisse, ratatouille','زيت الزيتون والثوم والبويابيس والراتاتوي'))],
 ('Butter, crème fraîche, stocks, shallot, thyme and bay, mustard, wine and vinegar, cheeses, flour for roux.','الزبدة والقشدة الحامضة والمرق والشالوت والزعتر والغار والخردل والنبيذ والخل والأجبان ودقيق الرو.'),
 ('Mother sauces, sauté and deglaze, braising, confit, laminated and choux pastry, strict mise en place.','الصلصات الأم، والسوتيه مع فك الرواسب، والتسبيك، والكونفي، والعجائن المورقة والشو، والتحضير المسبق الصارم.'),
 [(('Entrées','المقبلات'), ('Soupe à l’oignon, salade niçoise, pâté en croûte','شوربة البصل وسلطة نيسواز وباتيه بالعجين')), (('Plats','الرئيسية'), ('Pot-au-feu, blanquette, sole meunière, confit','بوتوفو وبلانكيت وصول مونيير وكونفي')), (('Cheese and desserts','الأجبان والحلويات'), ('Tarte Tatin, soufflé, mille-feuille','تارت تاتان وسوفليه وميل فوي'))],
 ('Classical names carry defined garnishes; changing them changes the dish. Regional cooking is not the same as haute cuisine.','الأسماء الكلاسيكية تعني مكونات محددة وتغييرها يغير الطبق. والطبخ الإقليمي غير المطبخ الراقي.'),
 ('For halal kitchens: replace wine with reduced grape juice plus vinegar or stock, lardons with smoked halal beef, and state it.','للمطابخ الحلال: استبدل النبيذ بعصير عنب مختزل مع خل أو مرق، واللاردون بلحم بقري مدخن حلال، واذكر ذلك.'),
 ('Lighter reductions instead of heavy roux, precise temperatures for proteins, classic technique in smaller courses.','اختزالات أخف بدل الرو الثقيل، وحرارة دقيقة للبروتين، وتقنية كلاسيكية في أطباق أصغر.'),
 ('Use French terms correctly on prep lists and teach their meaning, not only the sound.','استخدم المصطلحات الفرنسية صحيحة في قوائم التحضير وعلّم معناها لا نطقها فقط.'))
rc('CUI-011', 'Gratin Dauphinois', 'جراتان دوفينوا', 1500, 150, 30, 90,
 [('Waxy-floury potatoes, sliced 3 mm','بطاطس شرائح 3 مم',1200),('Cream','كريمة',500,'ml'),('Milk','حليب',300,'ml'),('Garlic','ثوم',10),('Salt','ملح',16),('Butter','زبدة',20),('Nutmeg and pepper','جوزة طيب وفلفل',3)],
 [('Do not wash sliced potatoes: keep the starch.','لا تغسل الشرائح للحفاظ على النشا.'),('Simmer in seasoned milk, cream and garlic for a few minutes.','اغلها دقائق في الحليب والكريمة المتبلين مع الثوم.'),('Layer in a buttered dish.','رتبها في صينية مدهونة.'),('Bake about 150°C until tender and golden; rest before cutting.','اخبز نحو 150°م حتى الطراوة واللون وأرِح قبل التقطيع.')],
 ('Oven 150°C; hold ≥57°C.','الفرن 150°م والحفظ 57°م أو أعلى.'), ('Tender layers bound by cream.','طبقات طرية متماسكة بالكريمة.'), ('Golden top, clean cut.','سطح ذهبي وقطع نظيف.'), ('Rich, gentle garlic.','غني بثوم خفيف.'),
 ('Milk.','الحليب.'), ('Washing the potatoes; oven too hot, splitting the cream.','غسل البطاطس أو فرن شديد يفصل الكريمة.'), ('The classic Dauphinois has no cheese.','النسخة الكلاسيكية دون جبن.'), ('Square or ring portion with a jus.','حصة مربعة أو دائرية مع صلصة جوس.'))

# ---------- Spanish ----------
cu('spanish', 'Spanish cuisine', 'المطبخ الإسباني',
 ('Roman, Andalusi and Atlantic exchange histories; after 1492 American ingredients (tomato, pepper, potato) reshaped it. Contemporary Spanish chefs strongly influenced modern technique.',
  'تاريخ روماني وأندلسي وتبادل أطلسي، وبعد 1492 أعادت المكونات الأمريكية (الطماطم والفلفل والبطاطس) تشكيله. وكان للطهاة الإسبان المعاصرين أثر كبير في التقنيات الحديثة.'),
 [(('Andalusia','الأندلس'), ('Gazpacho, salmorejo, frying, sherry vinegar','الجزباتشو والسالموريخو والقلي وخل الشيري')), (('Valencia and Catalonia','فالنسيا وكتالونيا'), ('Rice and fideuà; romesco, crema catalana','الأرز والفيدوا، وصلصة روميسكو وكريما كاتالانا')),
  (('Basque Country and Galicia','الباسك وغاليسيا'), ('Pil-pil cod, pintxos; octopus and shellfish','القد بيل بيل والبينتشوس، والأخطبوط والمحار')), (('Castile and centre','قشتالة والوسط'), ('Roasts, garlic soup, cocido','المشويات وشوربة الثوم والكوثيدو'))],
 ('Olive oil, garlic, pimentón (sweet, hot, smoked), saffron, bomba rice, almonds, sherry vinegar, salt cod.','زيت الزيتون والثوم والبابريكا الإسبانية (حلوة وحارة ومدخنة) والزعفران وأرز بومبا واللوز وخل الشيري والقد المملح.'),
 ('Sofrito, rice cooked in a wide thin layer without stirring, emulsifying with gelatin from fish, plancha, escabeche.','السوفريتو، وطهي الأرز طبقة رقيقة واسعة دون تقليب، والاستحلاب بجيلاتين السمك، والبلانشا، والإسكابيتشي.'),
 [(('Tapas','التاباس'), ('Tortilla, croquetas, gambas al ajillo','التورتيا والكروكيت وجمبري بالثوم')), (('Mains','الرئيسية'), ('Paella valenciana, fabada, merluza en salsa verde','باييا فالنسية وفابادا وسمك بالصلصة الخضراء')), (('Sweets','الحلويات'), ('Tarta de Santiago, churros, turrón','تارت سانتياغو والتشوروس والتورون'))],
 ('Paella valenciana has a specific traditional ingredient set; a seafood rice is a different dish. Chorizo and jamón are pork and need halal alternatives where required.','للباييا الفالنسية مكونات تقليدية محددة، وأرز البحريات طبق مختلف. والتشوريزو والخامون خنزير ويلزم بديل حلال حيث يطلب.'),
 ('Short-grain rice replaces bomba with less liquid tolerance; smoked beef sausage (halal) replaces chorizo.','يعوض الأرز القصير أرز بومبا مع تحمل أقل للسائل، وسجق بقري مدخن حلال يعوض التشوريزو.'),
 ('Gazpacho as a chilled clear consommé; tortilla with a controlled centre using pasteurised egg.','جزباتشو رائقًا باردًا، وتورتيا بقلب محكوم ببيض مبستر.'),
 ('Raw cold soups depend on washed produce and cold chain; make daily.','الشوربات الباردة النيئة تعتمد على غسل المنتج وسلسلة التبريد، وتحضر يوميًا.'))
rc('CUI-012', 'Andalusian Gazpacho', 'جزباتشو أندلسي', 1500, 200, 25, 0,
 [('Ripe tomatoes','طماطم ناضجة',1100),('Cucumber, peeled','خيار مقشر',150),('Green pepper','فلفل أخضر',100),('Garlic','ثوم',5),('Stale white bread','خبز أبيض بائت',60),('Olive oil','زيت زيتون',100,'ml'),('Sherry-type vinegar','خل عنب معتق',25,'ml'),('Water','ماء',100,'ml'),('Salt','ملح',10)],
 [('Wash produce thoroughly in potable water.','اغسل الخضار جيدًا بماء صالح للشرب.'),('Blend everything except oil until very smooth.','اخلط كل المكونات عدا الزيت حتى النعومة.'),('Stream in oil to emulsify; pass.','أضف الزيت خيطًا حتى الاستحلاب وصفِّ.'),('Chill to ≤5°C; adjust vinegar and salt cold.','برد إلى 5°م أو أقل واضبط الخل والملح باردًا.')],
 ('≤5°C.','5°م أو أقل.'), ('Smooth, lightly creamy.','ناعم كريمي خفيف.'), ('Orange-red.','برتقالي محمر.'), ('Fresh, sharp, fruity oil.','منعش حامض بنكهة الزيت.'),
 ('Wheat.','القمح.'), ('Unripe tomato; serving warm.','طماطم غير ناضجة أو تقديمه دافئًا.'), ('Vinegar labelled “sherry” is derived from wine; use another vinegar for strict halal policy.','خل الشيري مشتق من النبيذ، فاستخدم خلًا آخر عند تطبيق سياسة حلال صارمة.'), ('Chilled bowl with diced garnish.','سلطانية باردة مع مكعبات للتزيين.'))

# ---------- Greek ----------
cu('greek', 'Greek cuisine', 'المطبخ اليوناني',
 ('Mountains and islands, olive oil, pulses and greens, with a fasting calendar of the Orthodox church that produced a deep plant repertoire. The Mediterranean diet (including Greece) is on the UNESCO list.',
  'جبال وجزر وزيت زيتون وبقول وورقيات، وتقويم صيام أرثوذكسي أنتج مطبخًا نباتيًا عميقًا. والنظام الغذائي المتوسطي (ومنه اليونان) مدرج لدى اليونسكو.'),
 [(('Crete','كريت'), ('Wild greens, barley rusk (dakos), oil','الأعشاب البرية والداكوس والزيت')), (('Islands','الجزر'), ('Seafood, fava of Santorini, capers','البحريات وفافا سانتوريني والكبر')),
  (('North (Macedonia, Thrace)','الشمال'), ('Pies, peppers, Asia Minor refugee dishes','الفطائر والفلفل وأطباق لاجئي آسيا الصغرى')), (('Epirus and mainland','إبيروس والبر'), ('Filo pies, sheep dairy, lamb','فطائر الفيلو وألبان الغنم والضأن'))],
 ('Olive oil, oregano, dill, feta (protected origin), strained yoghurt, giant beans, filo, lemon, honey.','زيت الزيتون والأوريجانو والشبت وجبن الفيتا (منشأ محمي) والزبادي المصفى والفاصوليا العملاقة والفيلو والليمون والعسل.'),
 ('Ladera (vegetables stewed in oil), avgolemono (egg-lemon liaison), filo pies, charcoal grilling.','اللاديرا (خضار مطهية بالزيت)، والأفجوليمونو (ربط بالبيض والليمون)، وفطائر الفيلو، والشوي على الفحم.'),
 [(('Meze','المزة'), ('Tzatziki, fava, spanakopita','تزاتزيكي وفافا وسباناكوبيتا')), (('Soups','الشوربات'), ('Fasolada, avgolemono','فاسولادا وأفجوليمونو')), (('Mains','الرئيسية'), ('Moussaka, pastitsio, grilled fish, gemista','مسقعة يونانية وباستيتسيو وسمك مشوي ومحشي')), (('Sweets','الحلويات'), ('Galaktoboureko, baklava, loukoumades','جالاكتوبوريكو وبقلاوة ولقمة القاضي'))],
 ('“Feta” means a specific protected cheese; white cheese of another origin should be named white cheese. Several dishes are shared with Turkey and the Levant.','«فيتا» اسم لجبن محمي محدد، وغيره يسمى جبنًا أبيض. وعدة أطباق مشتركة مع تركيا والشام.'),
 ('Drained plain yoghurt for strained yoghurt; local white beans for gigantes.','زبادي مصفى بدل اليوناني، وفاصوليا بيضاء محلية بدل العملاقة.'),
 ('Fava purée under seared octopus; spanakopita as a crisp cigar.','هريس الفافا تحت أخطبوط محمر، وسباناكوبيتا على شكل أصابع.'),
 ('Avgolemono must be tempered and must reach a safe temperature without curdling.','الأفجوليمونو يعدل حرارته تدريجيًا ويبلغ حرارة آمنة دون تخثر.'))
rc('CUI-013', 'Fasolada', 'فاسولادا (شوربة الفاصوليا)', 2500, 300, 20, 100,
 [('Dried white beans','فاصوليا بيضاء جافة',450),('Onion','بصل',200),('Carrot','جزر',200),('Celery','كرفس',120),('Tomato','طماطم',350),('Olive oil','زيت زيتون',120,'ml'),('Water','ماء',2200,'ml'),('Salt','ملح',18),('Parsley','بقدونس',30)],
 [('Soak beans for at least 5 hours (overnight is fine); discard the water and rinse. Add fresh water and boil vigorously for at least 30 minutes, then simmer until the white beans are completely tender. Cooking time varies by variety, age, size and equipment.','انقع الفاصوليا 5 ساعات على الأقل (أو ليلة كاملة)، ثم تخلص من ماء النقع واشطفها. أضف ماءً جديدًا واغلِها بشدة 30 دقيقة على الأقل، ثم اترك الفاصوليا البيضاء على نار هادئة حتى تنضج وتطرى تمامًا. يختلف زمن الطهي حسب الصنف والعمر والحجم والمعدات.'),('Sweat vegetables in part of the oil.','شوّح الخضار في بعض الزيت.'),('Add beans, water and tomato; simmer until creamy.','أضف الفاصوليا والماء والطماطم حتى الطراوة والقوام.'),('Salt; finish with remaining oil and parsley.','ملّح وأنهِ بباقي الزيت والبقدونس.')],
 ('Soak at least 5 h, discard the water, boil vigorously in fresh water at least 30 min, then cook until completely tender. Hold ≥57°C or cool rapidly under the approved two-stage process.','انقع 5 ساعات على الأقل، وتخلص من ماء النقع، واغلِ بشدة في ماء جديد 30 دقيقة على الأقل، ثم اطهُ حتى الطراوة التامة. احفظها عند 57°م أو أعلى أو برّدها سريعًا وفق عملية التبريد المعتمدة على مرحلتين.'), ('Tender beans in a lightly thick broth.','حبات طرية في مرق متماسك قليلًا.'), ('Orange-tinted, glossy.','مائل للبرتقالي لامع.'), ('Sweet vegetable, fruity oil.','حلاوة الخضار ونكهة الزيت.'),
 ('Celery (a listed allergen in the EU).','الكرفس (مسبب حساسية مدرج أوروبيًا).'), ('Skipping the hard boil (kidney-type beans hold lectins).','إهمال الغلي القوي (بعض الفاصوليا تحتوي ليكتينات).'), ('Improves the next day if chilled correctly.','تتحسن في اليوم التالي إذا بردت صحيحًا.'), ('Bowl with olives and bread.','سلطانية مع زيتون وخبز.'))

# ---------- Turkish ----------
cu('turkish', 'Turkish cuisine', 'المطبخ التركي',
 ('Central Asian, Anatolian and Ottoman palace traditions across seven geographical regions. Turkish coffee culture and lavash/yufka flatbread practices appear on UNESCO lists.',
  'تقاليد من آسيا الوسطى والأناضول والقصر العثماني عبر سبعة أقاليم جغرافية. وثقافة القهوة التركية وتقليد الخبز الرقيق (لافاش ويوفكا) مدرجان لدى اليونسكو.'),
 [(('Aegean','إيجه'), ('Olive-oil vegetables, wild herbs','خضار بزيت الزيتون والأعشاب')), (('Black Sea','البحر الأسود'), ('Anchovy, maize, kale','الأنشوجة والذرة والكرنب')),
  (('South-east (Gaziantep, Urfa)','الجنوب الشرقي'), ('Kebabs, pistachio baklava, chilli flakes','الكباب وبقلاوة الفستق ورقائق الفلفل')), (('Central Anatolia','وسط الأناضول'), ('Mantı, wheat dishes, pastırma of Kayseri','المانتي وأطباق القمح وبسطرمة قيصرية'))],
 ('Bulgur, yoghurt, red pepper paste, isot and Aleppo-type flakes, sumac, dried mint, lentils, aubergine, pistachio.','البرغل والزبادي ومعجون الفلفل ورقائق الإيسوت والسماق والنعناع الجاف والعدس والباذنجان والفستق.'),
 ('Zeytinyağlı (oil-braised vegetables served cool), ocakbaşı grilling, hand-stretched yufka, hand-minced kebab.','الزيتينيالي (خضار بالزيت تقدم فاترة)، وشوي الأوجاكباشي، وفرد اليوفكا، وفرم الكباب بالساطور.'),
 [(('Meze','المزة'), ('Haydari, çiğ köfte (meatless in commercial form)','حيدري وتشي كفتة (بلا لحم تجاريًا)')), (('Soups','الشوربات'), ('Mercimek, yayla','شوربة العدس ويايلا')), (('Mains','الرئيسية'), ('Adana kebab, İskender, hünkâr beğendi, pide','كباب أضنة وإسكندر وخنكار بيندي والبيدا')), (('Sweets','الحلويات'), ('Baklava, künefe, sütlaç','بقلاوة وكنافة وأرز باللبن'))],
 ('Adana kebab has a registered local specification; a generic minced skewer should not borrow the name.','لكباب أضنة مواصفة محلية مسجلة، فلا يطلق الاسم على أي سيخ مفروم.'),
 ('A mix of sweet paprika and chilli approximates Turkish pepper paste when simmered with tomato paste.','يقارب مزيج البابريكا والشطة المطبوخ مع معجون الطماطم معجونَ الفلفل التركي.'),
 ('Smoked aubergine cream with slow-cooked lamb; kataifi nests with clotted cream.','كريمة باذنجان مدخنة مع ضأن مطهو ببطء، وأعشاش كنافة بالقشطة.'),
 ('Raw çiğ köfte with meat is a serious hazard; serve the meatless version.','تشي كفتة باللحم النيء خطر جسيم، فقدم النسخة دون لحم.'))
rc('CUI-014', 'İmam Bayıldı', 'إمام بايلدي (باذنجان محشي بالزيت)', 1800, 300, 30, 75,
 [('Small aubergines','باذنجان صغير',1400),('Onion, sliced','بصل شرائح',500),('Tomato','طماطم',500),('Garlic','ثوم',40),('Olive oil','زيت زيتون',150,'ml'),('Sugar','سكر',10),('Salt','ملح',16),('Parsley','بقدونس',40),('Water','ماء',150,'ml')],
 [('Stripe-peel aubergines, salt briefly and dry.','قشر الباذنجان خطوطًا وملحه قليلًا وجففه.'),('Colour in oil until softened.','حمّره في الزيت حتى يلين.'),('Cook onion, garlic and tomato with sugar; add parsley.','اطهُ البصل والثوم والطماطم مع السكر وأضف البقدونس.'),('Split, fill, add water and oil; cover and bake about 170°C until very soft.','شقه واحشه وأضف الماء والزيت وغطِّ واخبز نحو 170°م حتى يطرى جدًا.'),('Cool in its juices; serve cool or at controlled room service time.','برده في عصارته وقدمه فاترًا ضمن وقت محكوم.')],
 ('Chill to ≤5°C; time out of control logged.','برد إلى 5°م أو أقل وسجل وقت الخروج من التبريد.'), ('Silky, intact.','حريري متماسك.'), ('Dark skin, red filling.','قشرة داكنة وحشوة حمراء.'), ('Sweet onion, fruity oil.','حلاوة البصل ونكهة الزيت.'),
 ('None of the major allergens by ingredient.','لا مسببات رئيسية من المكونات.'), ('Undercooked aubergine; skimping on onion.','باذنجان ناقص الطهي أو بصل قليل.'), ('Better the day after.','أطيب في اليوم التالي.'), ('One per portion with juices.','حبة لكل حصة مع عصارتها.'))

# ---------- Indian ----------
cu('indian', 'Indian cuisine', 'المطبخ الهندي',
 ('A subcontinent of many languages, religions and climates, with Mughal, Persian, Portuguese and British-era exchanges. There is no single “Indian curry”.','شبه قارة متعددة اللغات والأديان والمناخات، مع تبادل مغولي وفارسي وبرتغالي وبريطاني. ولا يوجد «كاري هندي» واحد.'),
 [(('North','الشمال'), ('Wheat breads, dairy, tandoor, dal makhani','خبز القمح والألبان والتنور ودال مخني')), (('South','الجنوب'), ('Rice, idli and dosa, sambar, coconut, curry leaf','الأرز والإدلي والدوسا والسامبار وجوز الهند وورق الكاري')),
  (('East','الشرق'), ('Mustard oil, fish, milk sweets of Bengal','زيت الخردل والسمك وحلويات البنغال')), (('West','الغرب'), ('Gujarati vegetarian thali, Goan seafood with vinegar, Parsi dhansak','ثالي جوجارات النباتي وبحريات جوا بالخل ودهانساك البارسي'))],
 ('Pulses, basmati and regional rices, ghee, mustard and coconut oils, turmeric, cumin, coriander, mustard seed, asafoetida (often compounded with wheat), tamarind, yoghurt.','البقول والأرز والسمن وزيتا الخردل وجوز الهند والكركم والكمون والكزبرة وبذر الخردل والحلتيت (غالبًا مخلوط بالقمح) والتمر الهندي والزبادي.'),
 ('Tadka (tempering spices in hot fat), bhuna (reducing masala), dum, tandoor, fermentation of batters.','التادكا (قلي التوابل في دهن ساخن)، والبونا (تكثيف الماسالا)، والدم، والتنور، وتخمير العجائن.'),
 [(('Snacks','الوجبات الخفيفة'), ('Chaat, samosa, dhokla','تشات وسمبوسة ودوكلا')), (('Mains','الرئيسية'), ('Biryani (several schools), rogan josh, fish moilee, palak paneer','برياني بمدارسه وروجان جوش وسمك مويلي وبالاك بانير')), (('Sweets','الحلويات'), ('Kheer, gulab jamun, rasgulla, payasam','كير وجلاب جامون وراسجولا وباياسام'))],
 ('Toast and grind spices for the dish; one curry powder for everything erases regional identity.','حمّص واطحن توابل كل طبق، فمسحوق كاري واحد لكل شيء يمحو الهوية الإقليمية.'),
 ('Garlic and onion can stand in for asafoetida except for guests whose diet excludes them.','يعوض البصل والثوم الحلتيت إلا للضيوف الممتنعين عنهما.'),
 ('Dal as a smooth velouté with spiced butter at the pass; tandoori fish with precise doneness.','دال كفيلوتيه ناعم مع زبدة متبلة عند الخروج، وسمك تندوري بنضج دقيق.'),
 ('Check compound spices for wheat, mustard and nuts; mustard and sesame are listed allergens in several countries.','افحص الخلطات بحثًا عن القمح والخردل والمكسرات، والخردل والسمسم مسببا حساسية في دول عدة.'))
rc('CUI-015', 'Tarka Dal', 'دال تاركا', 2000, 250, 15, 60,
 [('Split pigeon peas or red lentils','عدس أصفر أو أحمر',400),('Water','ماء',1600,'ml'),('Turmeric','كركم',5),('Ghee','سمن',60),('Cumin seed','كمون حب',8),('Mustard seed','بذر خردل',5),('Garlic','ثوم',25),('Ginger','زنجبيل',20),('Green chilli','فلفل أخضر',20),('Tomato','طماطم',250),('Salt','ملح',14)],
 [('Rinse pulses until the water clears.','اغسل البقول حتى يصفو الماء.'),('Simmer with turmeric, skimming, until collapsed.','اطهُ مع الكركم مع إزالة الرغوة حتى يتهرى.'),('Cook ginger, chilli and tomato; add to dal; season.','اطهُ الزنجبيل والفلفل والطماطم وأضفها واضبط الملح.'),('Heat ghee; bloom seeds, then garlic until golden; pour over.','سخن السمن وفجّر الحبوب ثم الثوم حتى يشقر وصبه فوق.')],
 ('Hold ≥57°C.','الحفظ 57°م أو أعلى.'), ('Smooth, pourable.','ناعم ينسكب.'), ('Golden with red-brown tarka.','ذهبي مع تقلية بنية محمرة.'), ('Earthy, garlicky, warm.','ترابي بنكهة الثوم والدفء.'),
 ('Milk (ghee), mustard.','الحليب (السمن) والخردل.'), ('Burnt garlic; under-cooked pulses.','ثوم محروق أو بقول ناقصة الطهي.'), ('Thickens on standing: adjust with boiling water.','يثقل بالوقوف فاضبطه بماء مغلي.'), ('Bowl with rice or bread.','سلطانية مع أرز أو خبز.'))

# ---------- Japanese ----------
cu('japanese', 'Japanese cuisine', 'المطبخ الياباني',
 ('Rice, sea and fermentation, shaped by seasonality (shun) and a sense of hospitality. Washoku was inscribed by UNESCO in 2013.','الأرز والبحر والتخمير، تصوغها الموسمية (شون) وروح الضيافة. أدرجت اليونسكو الواشوكو عام 2013.'),
 [(('Kanto (Tokyo)','كانتو (طوكيو)'), ('Darker soy, Edo-style sushi, soba','صويا أغمق وسوشي إيدو والسوبا')), (('Kansai (Kyoto, Osaka)','كانساي (كيوتو وأوساكا)'), ('Light dashi, kaiseki, okonomiyaki','داشي خفيف وكايسيكي وأوكونومياكي')),
  (('Hokkaido','هوكايدو'), ('Seafood, dairy, miso ramen','البحريات والألبان ورامن الميسو')), (('Kyushu and Okinawa','كيوشو وأوكيناوا'), ('Tonkotsu (pork) ramen; a distinct Ryukyu cuisine','رامن التونكوتسو (خنزير) ومطبخ ريوكيو المتميز'))],
 ('Kombu, katsuobushi, short-grain rice, soy sauce, miso, mirin, sake, rice vinegar, nori, wasabi.','الكومبو والكاتسوبوشي والأرز القصير وصلصة الصويا والميسو والميرين والساكي وخل الأرز والنوري والواسابي.'),
 ('Dashi extraction, precise knife work, steaming, simmering (nimono), tempura, rice washing and seasoning.','استخلاص الداشي، ودقة السكين، والبخار، والنيمونو، والتمبورا، وغسل الأرز وتتبيله.'),
 [(('Structure','البنية'), ('Ichiju sansai: soup, three dishes, rice and pickles','إيتشيجو سانساي: شوربة وثلاثة أطباق وأرز ومخلل')), (('Dishes','الأطباق'), ('Sashimi, yakimono, nimono, donburi, noodles','ساشيمي وياكيمونو ونيمونو ودونبوري ونودلز')), (('Sweets','الحلويات'), ('Wagashi, mochi','واجاشي وموتشي'))],
 ('Mirin and sake contain alcohol and many soy sauces contain wheat; a halal or gluten-free version needs certified alternatives and should be declared.','الميرين والساكي كحوليان وكثير من صلصات الصويا بها قمح، والنسخة الحلال أو الخالية من الجلوتين تحتاج بدائل موثقة وتعلن.'),
 ('For mirin use a non-alcoholic seasoning or sugar with rice vinegar; tamari only if its label says gluten-free.','بدل الميرين تتبيلة دون كحول أو سكر مع خل أرز، والتاماري فقط إذا نصت بطاقته على خلوه من الجلوتين.'),
 ('Seasonal single-ingredient courses, clear broths, restraint in garnish.','أطباق موسمية بمكون رئيسي واحد ومرق رائق وزينة مقتصدة.'),
 ('Raw fish requires approved suppliers and parasite-destruction freezing with records; sushi rice needs acidification under a validated plan if held warm.','السمك النيء يتطلب موردًا معتمدًا وتجميدًا للقضاء على الطفيليات مع سجلات، وأرز السوشي يحتاج تحميضًا بخطة موثقة إذا حفظ دافئًا.'))
rc('CUI-016', 'Oyakodon (alcohol-free)', 'أوياكودون دون كحول', 1600, 400, 20, 20,
 [('Chicken thigh, bite pieces','أوراك دجاج قطع صغيرة',500),('Eggs, pasteurised','بيض مبستر',400),('Onion, sliced','بصل شرائح',250),('Dashi','داشي',300,'ml'),('Soy sauce','صلصة صويا',60,'ml'),('Sugar','سكر',25),('Rice vinegar','خل أرز',10,'ml'),('Cooked short-grain rice','أرز قصير مطهو',800),('Spring onion','بصل أخضر',40)],
 [('Simmer onion in dashi, soy, sugar and vinegar.','اطهُ البصل في الداشي والصويا والسكر والخل.'),('Add chicken; cook to 74°C.','أضف الدجاج حتى 74°م.'),('Pour in lightly beaten egg in two additions; cover until set to the safe target.','صب البيض المخفوق قليلًا على دفعتين وغطِّ حتى يتماسك للحرارة الآمنة.'),('Slide over hot rice.','انقله فوق الأرز الساخن.')],
 ('Chicken ≥74°C; egg per policy, pasteurised.','الدجاج 74°م أو أعلى، والبيض مبستر حسب السياسة.'), ('Tender chicken, soft egg, separate rice.','دجاج طري وبيض ناعم وأرز منفصل.'), ('Yellow and white marbling.','تموج أصفر وأبيض.'), ('Sweet-savoury umami.','حلو مالح أومامي.'),
 ('Egg, soy, wheat (soy sauce), fish (dashi).','البيض والصويا والقمح والسمك.'), ('Over-stirring; hard egg; thick rice layer.','تقليب زائد أو بيض جاف.'), ('Cook one or two portions per pan.','اطهُ حصة أو حصتين في كل مقلاة.'), ('Donburi bowl, spring onion on top.','سلطانية دونبوري مع البصل الأخضر.'))

# ---------- Chinese ----------
cu('chinese', 'Chinese cuisine', 'المطبخ الصيني',
 ('Several great regional schools (often grouped as eight) across wheat north and rice south, including the long Chinese Muslim (Hui) and Uyghur halal traditions.','مدارس إقليمية كبرى (تُجمع غالبًا في ثمانٍ) بين شمال القمح وجنوب الأرز، ومنها تقاليد الحلال العريقة لمسلمي الهوي والأويغور.'),
 [(('Guangdong','غوانغدونغ'), ('Fresh ingredients, steaming, dim sum, roast meats','الطزاجة والبخار والديم سم والمشويات')), (('Sichuan and Hunan','سيتشوان وهونان'), ('Chilli, Sichuan pepper (mala), ferments','الفلفل وفلفل سيتشوان والمخمرات')),
  (('Shandong and north','شاندونغ والشمال'), ('Wheat noodles, dumplings, vinegar, scallion','نودلز القمح والزلابية والخل والبصل')), (('Jiangsu, Zhejiang and east','جيانغسو وتشجيانغ والشرق'), ('Delicate braises, sweet-savoury, river fish','يخنات رقيقة وحلو مالح وسمك الأنهار'))],
 ('Light and dark soy, black vinegar, doubanjiang, fermented black beans, ginger, scallion, garlic, sesame oil, starch, Shaoxing wine.','الصويا الفاتحة والغامقة والخل الأسود ومعجون الدوبانجيانج والفاصوليا السوداء المخمرة والزنجبيل والبصل الأخضر والثوم وزيت السمسم والنشا ونبيذ شاوشينج.'),
 ('Stir-frying with high heat (wok hei), velveting, steaming, red-braising, controlled knife cuts for even cooking.','القلي السريع بحرارة عالية، وتغليف اللحم بالنشا (فيلفتينج)، والبخار، والتسبيك الأحمر، وتقطيع متساوٍ.'),
 [(('Small eats','المأكولات الصغيرة'), ('Dim sum, jiaozi, scallion pancake','ديم سم وجياوزي وفطيرة البصل')), (('Mains','الرئيسية'), ('Mapo tofu, steamed fish, kung pao chicken, red-braised beef','مابو توفو وسمك على البخار ودجاج كونج باو ولحم مسبك')), (('Soups and sweets','الشوربات والحلويات'), ('Wonton soup, tang yuan, mango pudding','شوربة وونتون وتانج يوان وبودنج مانجو'))],
 ('Takeaway adaptations abroad are their own tradition; label them as such rather than as regional classics.','تكييفات المطاعم الخارجية تقليد قائم بذاته، فسمها كذلك لا على أنها كلاسيكيات إقليمية.'),
 ('For halal kitchens replace Shaoxing wine with stock and a little rice vinegar; beef replaces pork in mapo tofu.','للمطابخ الحلال يعوض المرق مع قليل من خل الأرز نبيذ شاوشينج، ولحم البقر بدل الخنزير في المابو توفو.'),
 ('Precise steaming with table-side hot oil; tea-smoked duck in small portions.','بخار دقيق مع زيت ساخن على المائدة، وبط مدخن بالشاي بحصص صغيرة.'),
 ('Wok stations need extraction, dry floors and a fire plan; cooked rice for frying must be cooled rapidly first.','محطة الووك تحتاج شفاطًا وأرضية جافة وخطة حريق، وأرز القلي يبرد سريعًا أولًا.'))
rc('CUI-017', 'Mapo Tofu with Beef', 'مابو توفو باللحم البقري', 1200, 300, 20, 20,
 [('Soft or medium tofu, cubes','توفو طري مكعبات',700),('Minced beef','لحم بقري مفروم',200),('Doubanjiang','معجون دوبانجيانج',45),('Fermented black beans','فاصوليا سوداء مخمرة',15),('Garlic and ginger','ثوم وزنجبيل',30),('Stock','مرق',300,'ml'),('Cornstarch','نشا',15),('Water','ماء',40,'ml'),('Sichuan pepper, ground','فلفل سيتشوان مطحون',4),('Neutral oil','زيت محايد',50,'ml'),('Spring onion','بصل أخضر',40)],
 [('Steep tofu in hot salted water.','انقع التوفو في ماء ساخن مملح.'),('Fry beef until crisp and above 68°C.','حمر اللحم حتى يقرمش ويتجاوز 68°م.'),('Add pastes and aromatics until the oil turns red.','أضف المعاجين والمنكهات حتى يحمر الزيت.'),('Add stock and tofu; simmer gently.','أضف المرق والتوفو وسبكها بهدوء.'),('Thicken with slurry in stages; finish with pepper and scallion.','كثف بمحلول النشا على دفعات وأنهِ بالفلفل والبصل.')],
 ('Beef ≥68°C held 17 s.','اللحم 68°م لمدة 17 ثانية.'), ('Silky intact cubes, clinging sauce.','مكعبات حريرية متماسكة وصلصة ملتصقة.'), ('Glossy red.','أحمر لامع.'), ('Hot, numbing, savoury.','حار مخدر مالح.'),
 ('Soy, wheat (in many pastes).','الصويا والقمح (في أغلب المعاجين).'), ('Broken tofu; slurry added at once.','توفو مفتت أو نشا دفعة واحدة.'), ('Check the paste label for alcohol and wheat.','راجع بطاقة المعجون للكحول والقمح.'), ('Hot bowl with rice.','طبق ساخن مع الأرز.'))

# ---------- Thai ----------
cu('thai', 'Thai cuisine', 'المطبخ التايلندي',
 ('Balance of salty, sour, sweet, hot and aromatic across central, northern, north-eastern (Isan) and southern cooking, with a distinct Thai Muslim table in the south.','توازن المالح والحامض والحلو والحار والعطري في الوسط والشمال والشمال الشرقي (إيسان) والجنوب، مع مائدة إسلامية تايلندية في الجنوب.'),
 [(('Central','الوسط'), ('Coconut curries, royal court refinement, pad thai','كاري جوز الهند ورقي مطبخ البلاط والباد تاي')), (('North','الشمال'), ('Khao soi, herbal relishes, sticky rice','خاو سوي والمغمسات العشبية والأرز اللزج')),
  (('Isan','إيسان'), ('Som tam, larb, grilled chicken','سوم تام ولارب ودجاج مشوي')), (('South','الجنوب'), ('Turmeric, fierce curries, seafood, massaman links','الكركم والكاري الحار والبحريات والماسامان'))],
 ('Fish sauce, palm sugar, lime, tamarind, bird’s eye chilli, lemongrass, galangal, kaffir lime, holy and sweet basil, shrimp paste, coconut milk.','صلصة السمك وسكر النخيل والليم والتمر الهندي والفلفل الصغير وعشبة الليمون والخولنجان وأوراق الليم الكافيري والريحان وعجينة الجمبري وحليب جوز الهند.'),
 ('Mortar pounding, cracking coconut cream before adding curry paste, stir-frying, grilling over charcoal.','الدق في الهاون، وفصل دهن جوز الهند قبل إضافة معجون الكاري، والقلي السريع، والشوي على الفحم.'),
 [(('Salads','السلطات'), ('Som tam, yam, larb','سوم تام ويام ولارب')), (('Soups','الشوربات'), ('Tom yam, tom kha','توم يام وتوم خا')), (('Curries and mains','الكاري والرئيسية'), ('Green, red, massaman; pad kraprao','أخضر وأحمر وماسامان وباد كرابراو')), (('Sweets','الحلويات'), ('Mango sticky rice, coconut custards','أرز لزج بالمانجو وكسترد جوز الهند'))],
 ('Sweet basil is not holy basil, and ginger is not galangal; each swap changes the dish.','الريحان الحلو ليس المقدس، والزنجبيل ليس خولنجانًا، وكل استبدال يغير الطبق.'),
 ('A soy-based seasoning replaces fish sauce for vegetarian versions; green mango or carrot can stand in for green papaya.','تتبيلة صويا بدل صلصة السمك للنسخ النباتية، والمانجو الأخضر أو الجزر بدل البابايا الخضراء.'),
 ('Refined curries with separately cooked proteins; aromatic consommé version of tom yam.','كاري مصفى مع بروتين مطهو منفردًا، وتوم يام على هيئة كونسوميه عطري.'),
 ('Peanut, fish, shellfish and soy are frequent; prepare allergy orders with clean mortars.','الفول السوداني والسمك والقشريات والصويا متكررة، فجهز طلبات الحساسية بهاون نظيف منفصل.'))
rc('CUI-018', 'Som Tam', 'سوم تام (سلطة البابايا الخضراء)', 800, 200, 25, 0,
 [('Green papaya, shredded','بابايا خضراء مبشورة',450),('Cherry tomatoes','طماطم كرزية',120),('Long beans','لوبيا طويلة',80),('Garlic','ثوم',10),('Bird’s eye chilli','فلفل صغير حار',8),('Palm sugar','سكر نخيل',35),('Fish sauce','صلصة سمك',40,'ml'),('Lime juice','عصير ليم',55,'ml'),('Roasted peanuts','فول سوداني محمص',50),('Dried shrimp','جمبري مجفف',20)],
 [('Wash produce thoroughly in potable water, then shred; keep cold.','اغسل الخضار جيدًا بماء صالح للشرب ثم ابشرها واحفظها باردة.'),('Pound garlic and chilli, then sugar.','دق الثوم والفلفل ثم السكر.'),('Add beans and tomatoes; bruise lightly.','أضف اللوبيا والطماطم ورضها قليلًا.'),('Add liquids, papaya, shrimp and peanuts; toss and serve.','أضف السوائل والبابايا والجمبري والفول وقلب وقدم.')],
 ('≤5°C until service.','5°م أو أقل حتى التقديم.'), ('Crisp and juicy.','مقرمش عصيري.'), ('Pale green with red.','أخضر فاتح مع أحمر.'), ('Sour, salty, sweet, hot.','حامض مالح حلو حار.'),
 ('Peanut, fish, crustaceans.','الفول السوداني والسمك والقشريات.'), ('Pounding the papaya to pulp; dressing early.','دق البابايا حتى العصر أو التتبيل المبكر.'), ('Adjust chilli to the guest.','اضبط الحرارة حسب الضيف.'), ('Heap on a plate with cabbage wedges.','كومة مع قطع الكرنب.'))

# ---------- Mexican ----------
cu('mexican', 'Mexican cuisine', 'المطبخ المكسيكي',
 ('Mesoamerican maize, bean, squash and chilli foundations with Spanish and later influences. Traditional Mexican cuisine was inscribed by UNESCO in 2010.','أساس وسط أمريكي من الذرة والفاصوليا والقرع والفلفل، مع تأثيرات إسبانية ولاحقة. أدرجت اليونسكو المطبخ المكسيكي التقليدي عام 2010.'),
 [(('Oaxaca','أواهاكا'), ('Many moles, tlayudas, quesillo','أنواع المولي والتلايودا وجبن كيسيّو')), (('Puebla','بويبلا'), ('Mole poblano, chiles en nogada','مولي بوبلانو وتشيلي إن نوجادا')),
  (('Yucatán','يوكاتان'), ('Achiote, sour orange, pit cooking','الأتشيوتي والبرتقال المر والطهي في الحفرة')), (('North and coasts','الشمال والسواحل'), ('Wheat tortillas, grilled beef; ceviche and Veracruz fish','تورتيا القمح واللحم المشوي، والسيفيتشي وسمك فيراكروز'))],
 ('Nixtamalised maize, fresh and dried chillies, tomatillo, tomato, coriander, epazote, Mexican oregano, cacao, pumpkin seeds.','الذرة المعالجة بالقلوي والفلفل الطازج والمجفف والتوماتيو والطماطم والكزبرة والإيبازوتي والأوريجانو المكسيكي والكاكاو وبذر القرع.'),
 ('Nixtamalisation, dry roasting on the comal, toasting and rehydrating chillies, grinding sauces, slow cooking.','النكستمالة، والتحميص الجاف على الكومال، وتحميص الفلفل المجفف ونقعه، وطحن الصلصات، والطهي البطيء.'),
 [(('Street and table','الشارع والمائدة'), ('Tacos, tamales, sopes, pozole','تاكو وتامالي وسوبيس وبوزولي')), (('Mains','الرئيسية'), ('Mole, cochinita (pork), pescado a la veracruzana','مولي وكوتشينيتا (خنزير) وسمك فيراكروز')), (('Sweets and drinks','الحلويات والمشروبات'), ('Flan, churros, chocolate, aguas frescas','فلان وتشوروس وشوكولاتة وعصائر'))],
 ('Tex-Mex is a related but distinct American cuisine. Cochinita and many pozoles are pork; halal chicken or lamb versions are adaptations.','التكس مكس مطبخ أمريكي قريب لكنه مستقل. والكوتشينيتا وكثير من البوزولي خنزير، ونسخ الدجاج أو الضأن الحلال تعديلات.'),
 ('Unripe tomato with lime approximates tomatillo only loosely; use dried chillies by type, not a generic chilli powder.','الطماطم الخضراء مع الليم تقارب التوماتيو تقريبًا فقط، واستخدم الفلفل المجفف بأنواعه لا مسحوقًا عامًا.'),
 ('Mole with precise roasted duck; heritage maize tostada with crudo of pasteurised or frozen-treated fish.','مولي مع بط محمر بدقة، وتوستادا ذرة تراثية مع سمك معالج بالتجميد.'),
 ('Lime does not cook ceviche safely; treat it as raw fish.','الليمون لا يطهو السيفيتشي طهيًا آمنًا فاعتبره سمكًا نيئًا.'))
rc('CUI-019', 'Salsa Verde Cocida', 'الصلصة المكسيكية الخضراء المطبوخة', 800, 50, 10, 20,
 [('Tomatillos, husked','توماتيو منزوع القشر',700),('Serrano chilli','فلفل سيرانو',25),('White onion','بصل أبيض',80),('Garlic','ثوم',8),('Coriander','كزبرة خضراء',30),('Water','ماء',100,'ml'),('Salt','ملح',8),('Oil','زيت',15,'ml')],
 [('Simmer tomatillos and chillies until olive-coloured.','اسلق التوماتيو والفلفل حتى يتغير للزيتوني.'),('Blend with onion, garlic, coriander and salt.','اخلط مع البصل والثوم والكزبرة والملح.'),('Fry the sauce briefly in hot oil.','اقلِ الصلصة قليلًا في زيت ساخن.'),('Simmer to coating consistency; cool rapidly.','اتركها حتى القوام المناسب وبردها سريعًا.')],
 ('Cool 57→21°C in 2 h, to 5°C in 6 h total.','برد 57←21°م خلال ساعتين وإلى 5°م خلال 6 ساعات.'), ('Loose, slightly textured.','سائلة بقوام خفيف.'), ('Olive green.','أخضر زيتوني.'), ('Sharp, fresh heat.','حامض بحرارة منعشة.'),
 ('None of the major allergens by ingredient.','لا مسببات رئيسية من المكونات.'), ('Overboiling to bitterness; no salt balance.','غلي زائد يسبب المرارة.'), ('Also the base for chilaquiles.','أساس طبق التشيلاكيليس أيضًا.'), ('Small bowl or under the protein.','سلطانية صغيرة أو تحت البروتين.'))

# ---------- American ----------
cu('american', 'American cuisine (United States)', 'المطبخ الأمريكي (الولايات المتحدة)',
 ('Indigenous foods, African and African American foundations, European, Latin American, Asian and Middle Eastern migration. It is far more than burgers and fried food.','أطعمة السكان الأصليين، وأسس أفريقية وأفريقية أمريكية، وهجرات أوروبية ولاتينية وآسيوية وشرق أوسطية. وهو أوسع بكثير من البرجر والمقليات.'),
 [(('New England','نيو إنجلاند'), ('Shellfish, chowders, baked beans','المحار وشوربة التشودر والفاصوليا المخبوزة')), (('South and Lowcountry','الجنوب'), ('Biscuits, greens, Gullah Geechee rice cooking','البسكويت والورقيات وطبخ الأرز لشعب الجولا')),
  (('Louisiana','لويزيانا'), ('Creole and Cajun: gumbo, jambalaya','الكريول والكيجون: الجمبو والجامبالايا')), (('Texas and barbecue belts','تكساس وأحزمة الشواء'), ('Smoked beef in Texas; pork traditions elsewhere','اللحم البقري المدخن في تكساس وتقاليد الخنزير في غيرها')),
  (('West and Pacific','الغرب والمحيط الهادئ'), ('Californian produce cuisine; Hawaiian local food','مطبخ المنتج في كاليفورنيا وطعام هاواي المحلي'))],
 ('Maize, beans, squash, wild rice, cranberry, pecan, maple, buttermilk, hot sauces, smoke woods.','الذرة والفاصوليا والقرع والأرز البري والتوت البري والبيكان والقيقب واللبن الرايب والصلصات الحارة وأخشاب التدخين.'),
 ('Low-and-slow smoking, roux-based gumbo, pan frying, quick breads, grilling.','التدخين البطيء، والجمبو على الرو، والقلي في المقلاة، والخبز السريع، والشوي.'),
 [(('Starters and soups','المقبلات والشوربات'), ('Chowder, gumbo, Cobb and Caesar (born in Mexico) salads','تشودر وجمبو وسلطة كوب وسيزر (نشأت في المكسيك)')), (('Mains','الرئيسية'), ('Brisket, fried chicken, crab cakes, jambalaya','بريسكت ودجاج مقلي وكعك السلطعون وجامبالايا')), (('Sweets','الحلويات'), ('Pecan pie, cheesecake, cornbread (also savoury), brownies','فطيرة البيكان وتشيز كيك وخبز الذرة والبراوني'))],
 ('Credit the communities behind the dishes; barbecue styles are regional and not interchangeable.','انسب الأطباق لمجتمعاتها، وأساليب الشواء إقليمية لا يحل أحدها محل الآخر.'),
 ('Soured milk (milk with lemon) replaces buttermilk; halal smoked beef sausage replaces pork andouille.','حليب مع ليمون بدل اللبن الرايب، وسجق بقري مدخن حلال بدل أندوي الخنزير.'),
 ('Smoked short rib with precise slicing; heirloom-grain grits; refined regional pies.','ضلع قصير مدخن بتقطيع دقيق، وعصيدة ذرة من سلالات تراثية، وفطائر إقليمية مصقولة.'),
 ('Long smoking must pass safely through the danger zone: log smoker and core temperatures.','التدخين الطويل يجب أن يعبر منطقة الخطر بأمان: سجل حرارة المدخنة وقلب اللحم.'))
rc('CUI-020', 'Skillet Cornbread', 'خبز الذرة في المقلاة', 900, 90, 15, 25,
 [('Cornmeal','دقيق ذرة',250),('Plain flour','دقيق قمح',80),('Buttermilk','لبن رايب',400,'ml'),('Eggs','بيض',100),('Butter, melted','زبدة مذابة',90),('Sugar','سكر',20),('Baking powder','بيكنج بودر',12),('Bicarbonate of soda','بيكربونات',3),('Salt','ملح',6)],
 [('Heat oven and skillet to 210°C.','سخن الفرن والمقلاة على 210°م.'),('Mix dry ingredients; whisk wet separately.','اخلط الجاف واخفق السائل منفردًا.'),('Combine briefly.','اجمعهما بتقليب قصير.'),('Butter the hot skillet, pour, bake until a probe comes out clean.','ادهن المقلاة الساخنة وصب واخبز حتى يخرج العود نظيفًا.')],
 ('Oven 210°C.','الفرن 210°م.'), ('Crisp edge, tender crumb.','حافة مقرمشة ولب طري.'), ('Golden-brown.','بني ذهبي.'), ('Maize, buttery, slight tang.','ذرة وزبدة وحموضة خفيفة.'),
 ('Wheat, milk, egg.','القمح والحليب والبيض.'), ('Overmixing; cold skillet.','خلط زائد أو مقلاة باردة.'), ('Sweetness varies by region and household.','تختلف الحلاوة حسب الإقليم والبيت.'), ('Wedges with butter and honey.','مثلثات مع زبدة وعسل.'))

QUIZ += [
 (('Classic cacio e pepe contains:','الكاتشو إي بيبي الكلاسيكية تحتوي على:'), [('Cream','كريمة'),('Pecorino, pepper and pasta water','بيكورينو وفلفل وماء السلق'),('Garlic','ثوم')], 1, ('The emulsion comes from starch and cheese.','الاستحلاب من النشا والجبن.')),
 (('Lime juice on raw fish:','عصير الليم على السمك النيء:'), [('Replaces cooking safely','يغني عن الطهي بأمان'),('Does not make it safe','لا يجعله آمنًا'),('Kills all parasites','يقتل كل الطفيليات')], 1, ('Treat ceviche as raw.','عامل السيفيتشي كنيء.')),
 (('Mirin in a halal kitchen:','الميرين في مطبخ حلال:'), [('Contains alcohol; use a declared alternative','به كحول فاستخدم بديلًا معلنًا'),('Is always alcohol-free','خالٍ من الكحول دائمًا'),('Is a soy product','منتج صويا')], 0, ('Check every label.','راجع كل بطاقة.')),
]
REFS += [
 ('Hazan, M. (1992). <i>Essentials of Classic Italian Cooking</i>. Knopf.', None),
 ('Escoffier, A. (1903). <i>Le Guide Culinaire</i>.', None),
 ('Casas, P. (1982). <i>The Foods and Wines of Spain</i>. Knopf.', None),
 ('Kochilas, D. (2001). <i>The Glorious Foods of Greece</i>. William Morrow.', None),
 ('Jaffrey, M. (1973). <i>An Invitation to Indian Cooking</i>. Knopf.', None),
 ('Tsuji, S. (1980). <i>Japanese Cooking: A Simple Art</i>. Kodansha.', None),
 ('Dunlop, F. (2012). <i>Every Grain of Rice</i>. Bloomsbury.', None),
 ('Thompson, D. (2002). <i>Thai Food</i>. Ten Speed Press.', None),
 ('Kennedy, D. (2000). <i>The Essential Cuisines of Mexico</i>. Clarkson Potter.', None),
 ('U.S. FDA. <i>Food Code 2026</i> (cooking, cooling and holding limits).', 'https://www.fda.gov/media/194741/download?attachment'),
]
