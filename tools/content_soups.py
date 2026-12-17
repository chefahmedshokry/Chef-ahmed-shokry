from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('classification', 'Classification of soups', 'تصنيف الشوربات',
 P('A <b>soup</b> is a liquid-based dish served as food in its own right. Classify it by how it gets its body; that decides the method, the faults to expect and how it holds.', '<b>الشوربة</b> طبق سائل يقدم كغذاء قائم بذاته. صنّفها حسب مصدر قوامها، فهو يحدد الطريقة والعيوب المتوقعة وسلوكها أثناء الحفظ.'),
 TABLE([('Family','العائلة'),('Body from','مصدر القوام'),('Examples','أمثلة')], [
  [('Clear','صافية'),('Stock or broth; gelatin only','المرق والجيلاتين فقط'),('Consommé, broth with garnish','الكونسوميه والمرقة بالزينة')],
  [('Velouté','فيلوتيه'),('Roux, often finished with a liaison of yolk and cream','الرو ويُنهى غالبًا بليزون من الصفار والقشدة'),('Chicken or mushroom velouté','فيلوتيه الدجاج أو الفطر')],
  [('Cream','كريمية'),('Béchamel or velouté base, finished with cream','أساس بشاميل أو فيلوتيه مع القشدة'),('Cream of celery','كريمة الكرفس')],
  [('Purée','مهروسة'),('The blended starchy vegetables or pulses','الخضراوات النشوية أو البقول المهروسة'),('Lentil, pumpkin','العدس والقرع')],
  [('Bisque','بيسك'),('Shellfish stock thickened with rice or roux, finished with cream','مرق قشريات مكثف بالأرز أو الرو ومنهى بالقشدة'),('Shrimp bisque','بيسك الجمبري')],
  [('Chowder','تشاودر'),('Chunky; potato, milk or tomato','قطع واضحة مع البطاطس والحليب أو الطماطم'),('Seafood chowder','تشاودر المأكولات البحرية')],
 ]))

ch('bases', 'Bases, thickening and ingredient functionality', 'الأساسات والتكثيف ووظائف المكونات',
 TABLE([('Method','الطريقة'),('How it works','كيف تعمل'),('Typical rate per 1 L','المعدل المعتاد لكل لتر'),('Watch for','انتبه إلى')], [
  [('Roux','الرو'),('Fat separates starch granules; they swell near boiling','الدهن يفصل حبيبات النشا التي تنتفخ قرب الغليان'),('30–50 g flour + equal butter','30–50 جم دقيق + وزنها زبدة'),('Lumps, raw flour taste','التكتل وطعم الدقيق النيئ')],
  [('Starch slurry','محلول النشا'),('Dispersed cold, gelatinises on heating','يذاب باردًا ويتهلم بالتسخين'),('10–25 g cornstarch','10–25 جم نشا ذرة'),('Thins with long boiling or stirring','يخف بالغليان أو التقليب الطويل')],
  [('Vegetable or pulse purée','هريس خضراوات أو بقول'),('Starch and fibre suspend in the liquid','النشا والألياف تتعلق في السائل'),('150–300 g cooked solids','150–300 جم مكونات مطهوة'),('Separation on standing','الانفصال عند الوقوف')],
  [('Liaison','ليزون'),('Yolk proteins thicken gently; temper first','بروتينات الصفار تكثف برفق بعد المعادلة'),('2–3 yolks + 150–250 ml cream','2–3 صفار + 150–250 مل قشدة'),('Curdling above about 85°C; food safety','التخثر فوق نحو 85°م وسلامة الغذاء')],
 ]),
 P('Rates are starting points. Adjust by test, and judge thickness at serving temperature.', 'المعدلات نقاط بداية. اضبطها بالتجربة وقيّم القوام عند حرارة التقديم.'))

ch('technique', 'Master method, texture and body', 'الطريقة الرئيسية والقوام',
 OL(('Sweat aromatics in fat without colour (or brown deliberately for roasted soups).','شوّح العطريات في الدهن دون تلوين (أو حمّرها عمدًا للشوربات المحمرة).'),('Add the main ingredient and develop its flavour.','أضف المكوّن الرئيسي وطوّر نكهته.'),('Add hot or cold stock according to the thickener: cold liquid onto hot roux, or hot onto cool roux, with whisking.','أضف المرق حسب المكثف: سائل بارد على رو ساخن أو ساخن على رو بارد مع الخفق.'),('Simmer until tender and starch is cooked.','اطهُ بهدوء حتى تلين المكونات وينضج النشا.'),('Blend and pass if smooth; vent the blender and fill no more than half with hot liquid.','اخلط وصفِّ للنعومة؛ افتح فتحة التهوية ولا تملأ الخلاط بسائل ساخن أكثر من النصف.'),('Finish with cream, butter or acid; season at serving temperature.','أنهِ بالقشدة أو الزبدة أو الحمض وتبّل عند حرارة التقديم.')),
 P('<b>Body standard:</b> a smooth soup coats a spoon lightly and pours in a continuous stream; a drawn line closes slowly. It should not leave a watery ring on the bowl.', '<b>معيار القوام:</b> الشوربة الناعمة تغلف الملعقة بخفة وتنصب في خيط متصل ويلتئم الخط المرسوم ببطء، ولا تترك حلقة مائية في الطبق.'))

ch('balance', 'Flavour balancing and garnishing', 'موازنة النكهة والتزيين',
 TABLE([('If the soup tastes','إذا كان طعمها'),('Try, on a 100 ml sample','جرّب على عينة 100 مل')], [
  [('Flat','باهت'),('A pinch of salt, then a few drops of acid','رشة ملح ثم قطرات حمض')],[('Too sharp','حامضًا'),('Cream, butter or a little sweetness from cooked onion','قشدة أو زبدة أو حلاوة البصل المطهو')],[('Too salty','مالحًا'),('Dilute with unsalted base and re-thicken','خفف بأساس غير مملح وأعد التكثيف')],[('Too rich','دسمًا'),('Acid, herbs, a lighter garnish','حمض وأعشاب وزينة أخف')]]),
 P('A garnish must add texture, freshness or identity, be cut to fit a spoon, be edible and be prepared safely. Keep crisp garnishes separate until service and repeat no flavour without purpose.', 'يجب أن تضيف الزينة قوامًا أو انتعاشًا أو هوية، وأن تناسب الملعقة وتؤكل وتحضر بأمان. أبقِ المقرمشات منفصلة حتى التقديم.'))

ch('regional', 'Regional and international soups', 'شوربات إقليمية وعالمية',
 TABLE([('Origin','المنشأ'),('Soup','الشوربة'),('Defining technique','السمة التقنية')], [
  [('Egypt','مصر'),('Molokhia','الملوخية'),('Finely chopped jute leaves in broth with a garlic-coriander taqliya','ورق الملوخية المخروط في مرق مع تقلية الثوم والكزبرة')],
  [('Egypt / Levant','مصر / الشام'),('Shorbat adas','شوربة العدس'),('Red lentils, cumin, lemon','عدس أصفر وكمون وليمون')],
  [('France','فرنسا'),('Soupe à l’oignon','شوربة البصل'),('Slow caramelisation, gratin','كرملة بطيئة وتحمير بالجبن')],
  [('Italy','إيطاليا'),('Minestrone','مينستروني'),('Seasonal vegetables, pulses, pasta','خضراوات موسمية وبقول ومكرونة')],
  [('Thailand','تايلاند'),('Tom yum','توم يم'),('Lemongrass, galangal, lime leaf; hot and sour','عشب الليمون والخولنجان وورق الليم، حار حامض')],
  [('Japan','اليابان'),('Miso shiru','حساء الميسو'),('Dashi; miso added off the boil','مرق داشي ويضاف الميسو بعيدًا عن الغليان')],
  [('Spain','إسبانيا'),('Gazpacho','جازباتشو'),('Raw, cold, emulsified with oil','نيئة وباردة ومستحلبة بالزيت')],
  [('Morocco','المغرب'),('Harira','الحريرة'),('Pulses, tomato, herbs, spices','بقول وطماطم وأعشاب وتوابل')]]),
 P('Recipes vary by region and household; record which version your menu represents.', 'تختلف الوصفات بين المناطق والبيوت؛ وثّق النسخة التي تمثلها قائمتك.'))

ch('production', 'Production planning, holding, service and safety', 'تخطيط الإنتاج والحفظ والخدمة والسلامة',
 UL(('Litres = covers × portion (usually 180–250 ml) + agreed margin.','اللترات = عدد الحصص × حجم الحصة (غالبًا 180–250 مل) + هامش متفق عليه.'),('Hold hot at or above your legal limit (FDA: 57°C); measure the centre and stir.','احفظ ساخنًا عند الحد القانوني أو أعلى (FDA: 57°م) وقس المنتصف وقلّب.'),('Hold small batches and replace the container; never top up old with new.','احفظ دفعات صغيرة واستبدل الوعاء ولا تخلط الجديد بالقديم.'),('Cool thick soups in pans about 5 cm deep; they lose heat slowly. FDA Food Code 2026 §3-501.14: cool from 57°C to 21°C within 2 h, then to ≤5°C within a total of 6 h from 57°C.','برّد الشوربات الكثيفة في أوانٍ بعمق نحو 5 سم لأنها تفقد الحرارة ببطء. FDA: من 57 إلى 21°م خلال ساعتين وإلى 5°م خلال 6 ساعات.'),('Cold soups stay at 5°C or below; raw vegetables need validated washing.','الشوربات الباردة عند 5°م أو أقل، والخضراوات النيئة تحتاج غسلًا متحققًا منه.'),('Thick soups tighten on chilling; when reheating cooked TCS soup for hot holding, reheat all parts to 74°C for 15 seconds within 2 h; then adjust with hot stock.','تزداد الشوربات كثافة بالتبريد؛ عند إعادة تسخين شوربة مطهوة من نوع TCS للحفظ الساخن، أعد تسخين جميع أجزائها إلى 74°م لمدة 15 ثانية خلال ساعتين؛ ثم اضبط القوام بمرق ساخن.')),
 P('<b>Costing:</b> cost per portion = batch ingredient cost ÷ portions actually served, plus garnish. Track holding waste; it often costs more than the recipe error.', '<b>التكلفة:</b> تكلفة الحصة = تكلفة خامات الدفعة ÷ الحصص المقدمة فعلًا، مع الزينة. تابع هدر الحفظ فهو غالبًا أغلى من خطأ الوصفة.'))

ch('faults', 'Common faults and corrections', 'العيوب الشائعة وتصحيحها',
 TABLE([('Fault','العيب'),('Cause','السبب'),('Correction','التصحيح')], [
  [('Lumpy','متكتلة'),('Liquid added too fast','إضافة السائل بسرعة'),('Blend and pass','اخلط وصفِّ')],
  [('Too thick','كثيفة'),('Reduction, holding, excess starch','تبخر أو حفظ أو نشا زائد'),('Add hot stock and reseason','أضف مرقًا ساخنًا وأعد التتبيل')],
  [('Too thin','خفيفة'),('Low solids or starch','قلة المواد الصلبة أو النشا'),('Reduce or add cooked slurry and boil','اختزل أو أضف محلول نشا واغلِ')],
  [('Curdled','متخثرة'),('Acid or overheating with dairy or yolk','حمض أو حرارة زائدة مع الألبان'),('Blend; prevent by tempering and low heat','اخلط، والوقاية بالمعادلة والحرارة الهادئة')],
  [('Grainy purée','هريس محبب'),('Undercooked solids','مكونات غير تامة الطهي'),('Cook further, blend, pass','أكمل الطهي واخلط وصفِّ')],
  [('Scorched','محترقة'),('Thick soup on direct heat','شوربة كثيفة على نار مباشرة'),('Do not scrape; move to a clean pot; discard if tainted','لا تكشط القاع؛ انقل لقدر نظيف وأتلف إذا ظهر الطعم')]]))

SACH = I('Bay leaf and thyme','ورق غار وزعتر',3)
RECIPES = [
 R('SOU-001','Cream of Mushroom (velouté method)','كريمة الفطر بطريقة الفيلوتيه',('Velouté','فيلوتيه'),2400,200,25,45,
  [I('Mushrooms','فطر',800,'g','Sliced','شرائح'),I('Onion','بصل',200,'g','Small dice','مكعبات صغيرة'),I('Butter','زبدة',80),I('Flour','دقيق',70),I('White chicken or vegetable stock (STK-001/005)','مرق دجاج أبيض أو خضراوات',2000,'ml'),I('Cooking cream','كريمة طبخ',250,'ml'),I('Salt','ملح',14),I('White pepper','فلفل أبيض',2),SACH],
  [('Sweat onion in butter; add mushrooms and cook until their water evaporates.','شوّح البصل في الزبدة ثم الفطر حتى يتبخر ماؤه.'),('Stir in flour and cook 3 minutes.','أضف الدقيق واطهُ 3 دقائق.'),('Whisk in stock gradually; simmer with herbs 25 minutes.','أضف المرق تدريجيًا مع الخفق واطهُ مع الأعشاب 25 دقيقة.'),('Remove herbs, blend, pass.','انزع الأعشاب واخلط وصفِّ.'),('Add cream, season and return to a simmer.','أضف الكريمة وتبّل وأعده للغليان الهادئ.')],
  ('Gentle simmer','غليان هادئ'),('Smooth, coats spoon','ناعم يغلف الملعقة'),('Even light brown','بني فاتح متجانس'),('Earthy, rounded','ترابية ومتوازنة'),('Gluten, milk, celery (stock)','الجلوتين والحليب والكرفس'),('Browning flour; skipping evaporation.','تحمير الدقيق وعدم تبخير ماء الفطر.'),('Keep a few sautéed slices for garnish.','احتفظ بشرائح مشوحة للزينة.'),('200 ml; sautéed mushroom and chive.','200 مل مع فطر مشوح وثوم معمر.')),
 R('SOU-002','Egyptian-style Lentil Soup','شوربة العدس على الطريقة المصرية',('Purée','مهروسة'),2500,250,15,45,
  [I('Red lentils','عدس أصفر',500,'g','Picked and rinsed','منقى ومغسول'),I('Onion','بصل',200),I('Carrot','جزر',150),I('Tomato','طماطم',150),I('Garlic','ثوم',15),I('Water or vegetable stock','ماء أو مرق خضراوات',2400,'ml'),I('Ground cumin','كمون مطحون',6),I('Salt','ملح',16),I('Ghee or oil','سمن أو زيت',40),I('Lemon juice','عصير ليمون',40,'ml')],
  [('Put lentils, chopped vegetables, garlic and liquid in a pot; boil and skim.','ضع العدس والخضراوات والثوم والسائل في القدر واغلِ واكشط.'),('Simmer 30–35 minutes until completely soft.','اطهُ 30–35 دقيقة حتى التهري.'),('Blend and pass.','اخلط وصفِّ.'),('Bloom cumin in ghee briefly and add.','قلّب الكمون في السمن لحظات وأضفه.'),('Season; add lemon at service.','تبّل وأضف الليمون عند التقديم.')],
  ('Gentle simmer','غليان هادئ'),('Creamy, pourable','كريمي قابل للسكب'),('Warm yellow-orange','أصفر برتقالي دافئ'),('Cumin, lemon, sweet onion','كمون وليمون وحلاوة بصل'),('Milk if ghee is used','الحليب عند استخدام السمن'),('Burning cumin; too thick after holding.','حرق الكمون وزيادة الكثافة بعد الحفظ.'),('Use oil for a vegan version.','استخدم الزيت لنسخة نباتية.'),('250 ml; toasted bread and lemon wedge (bread adds gluten).','250 مل مع خبز محمص وليمون (الخبز يضيف الجلوتين).')),
 R('SOU-003','Roasted Pumpkin Purée Soup','شوربة القرع العسلي المحمر',('Purée','مهروسة'),2400,200,20,60,
  [I('Pumpkin, peeled','قرع مقشر',1500,'g','3 cm cubes','مكعبات 3 سم'),I('Onion','بصل',200),I('Olive oil','زيت زيتون',50,'ml'),I('Vegetable stock','مرق خضراوات',1400,'ml'),I('Fresh ginger','زنجبيل طازج',15),I('Salt','ملح',13),I('Coconut milk or cream','حليب جوز هند أو كريمة',150,'ml')],
  [('Roast pumpkin with half the oil at 200°C until tender and lightly coloured, about 35 minutes.','حمّر القرع بنصف الزيت عند 200°م حتى يلين ويتلون قليلًا نحو 35 دقيقة.'),('Sweat onion and ginger in remaining oil.','شوّح البصل والزنجبيل بباقي الزيت.'),('Add pumpkin and stock; simmer 15 minutes.','أضف القرع والمرق واطهُ 15 دقيقة.'),('Blend, pass, finish and season.','اخلط وصفِّ وأنهِ وتبّل.')],
  ('Oven 200°C; gentle simmer','الفرن 200°م ثم غليان هادئ'),('Velvety','مخملي'),('Deep orange','برتقالي غامق'),('Sweet, roasted, warm','حلوة محمرة دافئة'),('Celery (stock); milk if cream is used','الكرفس، والحليب عند استخدام الكريمة'),('Burning the edges; watery pumpkin.','حرق الحواف أو قرع مائي.'),('Sweetness varies; correct with acid.','تختلف الحلاوة؛ صححها بالحمض.'),('200 ml; toasted seeds and a thread of oil.','200 مل مع لب محمص وخيط زيت.')),
 R('SOU-004','Shrimp Bisque','بيسك الجمبري',('Bisque','بيسك'),2000,200,30,50,
  [I('Shellfish stock (STK-006)','مرق القشريات',1800,'ml'),I('Shrimp, peeled','جمبري مقشر',400),I('Rice','أرز',100),I('Butter','زبدة',50),I('Onion','بصل',150),I('Tomato paste','معجون طماطم',40),I('Cream','كريمة',250,'ml'),I('Paprika','بابريكا',4),I('Salt','ملح',10),I('Lemon juice','عصير ليمون',20,'ml')],
  [('Sweat onion in butter; add paste and paprika briefly.','شوّح البصل بالزبدة ثم المعجون والبابريكا لحظات.'),('Add stock and rice; simmer until rice is very soft, 30 minutes.','أضف المرق والأرز واطهُ حتى يتهرى الأرز نحو 30 دقيقة.'),('Cook shrimp in the soup; reserve a few for garnish.','اطهُ الجمبري في الشوربة واحتفظ ببعضه للزينة.'),('Blend and pass through a fine chinois.','اخلط وصفِّ بمصفاة دقيقة.'),('Add cream, season, finish with lemon.','أضف الكريمة وتبّل وأنهِ بالليمون.')],
  ('Gentle simmer; shrimp fully cooked, 63°C','غليان هادئ؛ الجمبري تام النضج 63°م'),('Rich, smooth','غني ناعم'),('Coral orange','برتقالي مرجاني'),('Sweet shellfish','حلاوة المأكولات البحرية'),('Crustaceans, milk, celery','القشريات والحليب والكرفس'),('Boiling hard after cream; undercooked rice.','الغليان الشديد بعد الكريمة أو أرز غير ناضج.'),('Alcohol-free by design.','دون كحول عمدًا.'),('200 ml; reserved shrimp and herb oil.','200 مل مع الجمبري المحجوز وزيت أعشاب.')),
 R('SOU-005','Seafood Chowder','تشاودر المأكولات البحرية',('Chowder','تشاودر'),2500,250,30,40,
  [I('White fish fillet','فيليه سمك أبيض',400,'g','2 cm cubes','مكعبات 2 سم'),I('Shrimp, peeled','جمبري مقشر',300),I('Potato','بطاطس',500,'g','1 cm dice','مكعبات 1 سم'),I('Onion','بصل',200),I('Celery','كرفس',100),I('Butter','زبدة',60),I('Flour','دقيق',50),I('Fish fumet (STK-004)','فوميه السمك',1200,'ml'),I('Milk','حليب',500,'ml'),I('Cream','كريمة',150,'ml'),I('Salt','ملح',13)],
  [('Sweat onion and celery in butter; add flour, cook 2 minutes.','شوّح البصل والكرفس بالزبدة وأضف الدقيق دقيقتين.'),('Whisk in fumet; add potato and simmer until tender.','أضف الفوميه بالخفق ثم البطاطس واطهُ حتى تنضج.'),('Add hot milk and cream.','أضف الحليب والكريمة الساخنين.'),('Add seafood and poach gently until cooked through.','أضف المأكولات البحرية واسلقها برفق حتى تمام النضج.'),('Season and serve promptly.','تبّل وقدّم فورًا.')],
  ('Below boiling after dairy; seafood 63°C','دون الغليان بعد الألبان؛ البحريات 63°م'),('Creamy with defined pieces','كريمي بقطع واضحة'),('Ivory','عاجي'),('Sea, dairy, sweet vegetable','بحر وألبان وحلاوة خضار'),('Fish, crustaceans, milk, gluten, celery','السمك والقشريات والحليب والجلوتين والكرفس'),('Overcooking seafood; adding it too early.','الإفراط في طهي البحريات أو إضافتها مبكرًا.'),('For batch holding, add cooked seafood per batch.','للدفعات أضف البحريات لكل دفعة على حدة.'),('250 ml; parsley.','250 مل مع بقدونس.')),
 R('SOU-006','Onion Soup Gratinée (alcohol-free)','شوربة البصل بالجبن دون كحول',('Regional','إقليمية'),2400,300,25,100,
  [I('Onion','بصل',1500,'g','Even slices','شرائح متساوية'),I('Butter','زبدة',60),I('Brown stock (STK-003)','مرق بني',2500,'ml'),I('Thyme','زعتر',4),I('Apple cider vinegar','خل تفاح',20,'ml'),I('Salt','ملح',12),I('Bread','خبز',240,'g','8 slices','8 شرائح'),I('Gruyère-type cheese','جبن من نوع جرويير',200,'g','Grated; check rennet source','مبشور؛ تحقق من مصدر المنفحة')],
  [('Cook onions in butter slowly, deglazing with water, until deep mahogany, about 60 minutes.','اطهُ البصل بالزبدة ببطء مع الترطيب بالماء حتى لون بني محمر نحو 60 دقيقة.'),('Add vinegar, stock and thyme; simmer 30 minutes.','أضف الخل والمرق والزعتر 30 دقيقة.'),('Season; portion into ovenproof bowls.','تبّل ووزع في أطباق تتحمل الفرن.'),('Top with toasted bread and cheese; grill until bubbling.','ضع الخبز المحمص والجبن وحمّر حتى الفوران.')],
  ('Medium-low for onions; grill high','نار متوسطة هادئة للبصل ثم شواية عالية'),('Brothy with soft onion','مرق مع بصل طري'),('Deep amber, golden top','كهرماني بوجه ذهبي'),('Sweet, savoury, lightly sharp','حلوة عميقة بلمسة حموضة'),('Milk, gluten, celery','الحليب والجلوتين والكرفس'),('Rushing caramelisation; burnt bitterness.','استعجال الكرملة والمرارة المحترقة.'),('Warn guests that the bowl is very hot.','نبّه الضيف إلى سخونة الطبق.'),('One 300 ml bowl, served at once.','طبق 300 مل يقدم فورًا.')),
 R('SOU-007','Egyptian Molokhia','الملوخية المصرية',('Regional','إقليمية'),2000,250,30,20,
  [I('Molokhia leaves, finely chopped','ملوخية مخروطة',600,'g','Fresh or frozen','طازجة أو مجمدة'),I('Chicken broth (STK-007)','مرقة دجاج',1500,'ml'),I('Garlic','ثوم',30,'g','Crushed','مهروس'),I('Ground coriander','كزبرة مطحونة',8),I('Ghee','سمن',50),I('Salt','ملح',8)],
  [('Bring broth to a simmer.','ارفع المرقة للغليان الهادئ.'),('Whisk in molokhia; bring just back to a bubble. Do not boil hard or cover.','أضف الملوخية بالخفق حتى تعود للفوران فقط دون غليان شديد أو تغطية.'),('Fry garlic and coriander in ghee to golden.','حمّر الثوم والكزبرة بالسمن حتى الذهبي.'),('Stir the taqliya in; season and serve.','أضف التقلية وتبّل وقدّم.')],
  ('Gentle simmer','غليان هادئ'),('Silky; leaves stay suspended','حريري والورق معلق'),('Bright deep green','أخضر زاهٍ'),('Garlic, coriander, broth','ثوم وكزبرة ومرق'),('Milk (ghee), celery (broth)','الحليب والكرفس'),('Hard boiling, which makes the leaves sink; burnt garlic.','الغليان الشديد الذي يسقط الورق وحرق الثوم.'),('Season lightly first; broth may be salted.','ابدأ بملح قليل فالمرقة متبلة.'),('250 ml with rice and lemon or vinegar-onion.','250 مل مع أرز وليمون أو بصل بالخل.')),
]

import content_soups_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('A bisque is mainly based on:','يقوم البيسك أساسًا على:'),[('Shellfish','القشريات'),('Lentils','العدس'),('Milk only','الحليب فقط')],0,('Shellfish stock and flesh.','مرق القشريات ولحمها.')),
 (('Why temper a liaison?','لماذا نعادل الليزون؟'),[('To add colour','لإضافة لون'),('To stop the yolks curdling','لمنع تخثر الصفار'),('To salt the soup','للتمليح')],1,('Warm gradually.','سخّنه تدريجيًا.')),
 (('Where should you season a soup?','عند أي حرارة تتبل الشوربة؟'),[('Ice cold','باردة جدًا'),('At serving temperature','عند حرارة التقديم'),('Before any liquid','قبل أي سائل')],1,('Perception changes with temperature.','الإحساس بالطعم يتغير بالحرارة.')),
 (('A thick soup cools slowly. Best action?','شوربة كثيفة تبرد ببطء. الأفضل؟'),[('Leave overnight','تركها ليلًا'),('Shallow pans and rapid chilling','أوانٍ ضحلة وتبريد سريع'),('Cover the deep pot in the fridge','قدر عميق مغطى بالثلاجة')],1,('Depth controls cooling rate.','العمق يحدد سرعة التبريد.')),
 (('Why not boil molokhia hard?','لماذا لا نغلي الملوخية بشدة؟'),[('The leaves sink','يسقط الورق'),('It becomes clear','تصبح صافية'),('No reason','لا سبب')],0,('The suspension breaks.','ينفصل الورق عن السائل.')),
]
_DISTRACTOR = [('Beef bones only','عظام البقر فقط'),('To cool it quickly','لتبريده بسرعة'),('Any temperature','أي حرارة'),('Stir in raw rice','إضافة أرز نيئ'),('It turns sweet','تصبح حلوة')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Produces a smooth velouté without lumps','ينتج فيلوتيه ناعمة دون تكتل'),('Judges and corrects thickness at serving temperature','يقيّم القوام ويصححه عند حرارة التقديم'),('Blends hot liquid safely','يخلط السائل الساخن بأمان'),('Holds and cools a batch within limits, with records','يحفظ ويبرد الدفعة ضمن الحدود مع التسجيل'),('States allergens of each soup on the menu','يذكر مسببات الحساسية لكل شوربة')]
REFS = [('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1'),('Gisslen, W. <i>Professional Cooking</i>, 10th ed. Wiley.',None),('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('U.S. FDA. <i>Food Code 2026</i>.','https://www.fda.gov/media/194741/download?attachment')]
REFS += X.EXTRA_REFS
