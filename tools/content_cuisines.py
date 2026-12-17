"""Section 13. Twenty cuisines; each has context, regions, pantry, techniques, a repertoire and one standardized recipe.
The second half of the cuisines is in content_cuisines_world.py."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R
from cuisine_controls import CONTROLS

CHAPTERS, RECIPES = [], []

def cu(slug, en, ar, context, regions, pantry, techniques, repertoire, authentic, subs, modern, practice):
    CHAPTERS.append((slug, en, ar, ''.join([
        H('Context and history', 'السياق والتاريخ'), P(*context),
        H('Regional differences', 'الاختلافات الإقليمية'), TABLE([('Region','الإقليم'), ('Character and examples','الطابع والأمثلة')], [list(r) for r in regions]),
        H('Pantry', 'المؤونة الأساسية'), P(*pantry),
        H('Defining techniques', 'التقنيات المميزة'), P(*techniques),
        H('Repertoire by course', 'الأطباق حسب التصنيف'), TABLE([('Course','التصنيف'), ('Dishes','الأطباق')], [list(r) for r in repertoire]),
        H('Authenticity', 'الأصالة'), P(*authentic),
        H('Substitutions', 'البدائل'), P(*subs),
        H('Modern fine-dining interpretation', 'التقديم الفاخر المعاصر'), P(*modern),
        H('Professional practice', 'التطبيق المهني'), P(*practice),
    ])))

def rc(code, en, ar, yld, portion, prep, cook, ing, method, temp, tex, app, flav, allergens, mistakes, notes, plate):
    RECIPES.append(R(code, en, ar, ('International cuisine','مطبخ عالمي'), yld, portion, prep, cook, [I(*x) for x in ing], method,
                     temp, tex, app, flav, allergens, mistakes, notes, plate, unit='g',
                     ccp=CONTROLS[code],
                     store=('Chill promptly and hold at ≤5°C. This recipe does not establish a validated shelf life; follow the operation's approved date-marking plan.','برد سريعًا واحفظ عند 5°م أو أقل. لا تحدد هذه الوصفة مدة صلاحية متحققًا منها؛ اتبع خطة التأريخ المعتمدة للمنشأة.')))

# ---------- method ----------
CHAPTERS.append(('approach', 'How to study a cuisine professionally', 'كيف تدرس مطبخًا دراسة مهنية', ''.join([
    P('A national cuisine is not one menu. It is a set of regions, seasons, households, religions, trades and histories. Borders are recent; many dishes are shared by neighbours, and claims of single ownership are often disputed. This section names shared dishes as shared.',
      'المطبخ الوطني ليس قائمة واحدة، بل أقاليم ومواسم وبيوت وأديان وحِرف وتاريخ. الحدود السياسية حديثة، وكثير من الأطباق مشترك بين الجيران، وادعاءات الملكية المنفردة محل خلاف غالبًا. ولذلك يذكر هذا القسم الأطباق المشتركة بوصفها مشتركة.'),
    TABLE([('Step','الخطوة'), ('What to do','ما تفعله')], [
        [('Source','المصدر'), ('Read at least two reliable books and, where possible, cook with a person from that food culture','اقرأ كتابين موثوقين على الأقل، واطبخ إن أمكن مع شخص من تلك الثقافة')],
        [('Region and occasion','الإقليم والمناسبة'), ('Name the region and when the dish is eaten; do not sell a regional dish as the whole country','سمِّ الإقليم ووقت تقديم الطبق ولا تقدمه بوصفه البلد كله')],
        [('Baseline','المرجع'), ('Cook the traditional version first and record it as a standard recipe','اطهُ النسخة التقليدية أولًا وسجلها وصفة قياسية')],
        [('Change','التعديل'), ('Change one thing at a time; say on the menu when a dish is an interpretation','غيّر عنصرًا واحدًا في كل مرة، واذكر في القائمة أن الطبق إعادة تفسير')],
        [('Guest needs','احتياجات الضيف'), ('Declare allergens, pork, alcohol, animal rennet and gelatin','أعلن مسببات الحساسية والخنزير والكحول والمنفحة والجيلاتين الحيواني')]]),
    NOTE('The recipes here are professional house standards written for training. They are not the only authentic versions.', 'الوصفات هنا معايير تدريبية مهنية، وليست النسخ الأصيلة الوحيدة.'),
])))

# ---------- Egyptian ----------
cu('egyptian', 'Egyptian cuisine', 'المطبخ المصري',
 ('Built on the Nile valley: bread, legumes, grains, vegetables and leaves, with layers from ancient, Arab, Mamluk, Ottoman, Mediterranean and modern urban cooking. In December 2025 UNESCO inscribed koshari and its practices on the Representative List of intangible heritage.',
  'يقوم على وادي النيل: الخبز والبقول والحبوب والخضراوات والورقيات، مع طبقات من القديم والعربي والمملوكي والعثماني والمتوسطي والمديني الحديث. وفي ديسمبر 2025 أدرجت اليونسكو الكشري وممارساته في القائمة التمثيلية للتراث غير المادي.'),
 [(('Alexandria and north coast','الإسكندرية والساحل الشمالي'), ('Fish and seafood: sayadiyah, fried and singari fish, Alexandrian liver sandwiches','الأسماك والمأكولات البحرية: الصيادية والسمك المقلي والسنجاري والكبدة الإسكندراني')),
  (('Delta','الدلتا'), ('Stuffed duck and pigeon, rice in many forms, fatta, dairy','البط والحمام المحشي، والأرز بأنواعه، والفتة، والألبان')),
  (('Cairo','القاهرة'), ('Street food: koshari, ful, taameya, hawawshi','أكل الشارع: الكشري والفول والطعمية والحواوشي')),
  (('Upper Egypt','الصعيد'), ('Sun-proofed shamsi bread, feteer meshaltet, weika (okra), slow oven casseroles','العيش الشمسي والفطير المشلتت والويكة والطواجن البطيئة')),
  (('Nubia, Sinai, Siwa and Red Sea','النوبة وسيناء وسيوة والبحر الأحمر'), ('Flat breads and leaf stews; desert pit cooking; dates and olives; reef and coastal fish','الخبز المسطح وطبيخ الورقيات، والطهي في حفر الرمل، والتمر والزيتون، وأسماك الساحل'))],
 ('Fava beans, lentils, chickpeas, short-grain rice, wheat and freekeh, molokhia, okra, taro, onion, garlic, coriander, cumin, dukkah, ghee (samna), tahini, black and date honey.',
  'الفول والعدس والحمص والأرز المصري والقمح والفريك والملوخية والبامية والقلقاس والبصل والثوم والكزبرة والكمون والدقة والسمن والطحينة والعسل الأسود وعسل البلح.'),
 ('Tasha or taqliya (garlic and coriander fried in ghee and added to a dish), long gentle cooking of beans (tadmis), onion browning for stock and rice colour, stuffing (mahshi), oven casseroles in clay.',
  'الطشة أو التقلية (ثوم وكزبرة في السمن تضاف للطبق)، وتدميس الفول على نار هادئة، وتحمير البصل لإعطاء اللون والطعم، والمحشي، وطواجن الفخار.'),
 [(('Breakfast and street','الفطور والشارع'), ('Ful medames, taameya, eggs with basterma, feteer','الفول المدمس والطعمية والبيض بالبسطرمة والفطير')),
  (('Soups and leaves','الشوربات والورقيات'), ('Molokhia, lentil soup, orzo soup','الملوخية وشوربة العدس ولسان العصفور')),
  (('Mains','الأطباق الرئيسية'), ('Fatta, mahshi, moussaka (mesaqaa), torly, kofta and kebab, hamam mahshi','الفتة والمحشي والمسقعة والتورلي والكفتة والكباب والحمام المحشي')),
  (('Sweets and drinks','الحلويات والمشروبات'), ('Om Ali, roz bel laban, basbousa, kahk; karkade, sobia, qamar al-din','أم علي والأرز باللبن والبسبوسة والكحك، والكركديه والسوبيا وقمر الدين'))],
 ('Balance is in the finishing: sharp daqqa (garlic-vinegar) and chilli sauce for koshari, a fresh tasha for molokhia. Home versions differ widely; record which one you follow.',
  'التوازن في اللمسة الأخيرة: دقة الثوم والخل والشطة للكشري، والطشة الطازجة للملوخية. تختلف البيوت كثيرًا فسجل النسخة التي تتبعها.'),
 ('Samna may be replaced with a clarified butter or neutral oil with a little butter. Frozen minced molokhia is acceptable; dried molokhia gives a different, darker dish.',
  'يمكن استبدال السمن بزبدة مصفاة أو زيت محايد مع قليل من الزبدة. الملوخية المفرومة المجمدة مقبولة، أما الناشفة فتعطي طبقًا مختلفًا وأغمق.'),
 ('Plated koshari in layers with a crisp onion crown and sauces poured at the table; pigeon boned and filled with freekeh; molokhia served as a small velouté course.',
  'كشري مرتب في طبقات مع تاج من البصل المقرمش وتُصب الصلصات على المائدة، وحمام منزوع العظم محشو بالفريك، وملوخية تقدم كطبق شوربة صغير.'),
 ('Cook each koshari component separately and label it. Cooked rice and pasta are high-risk when held warm: keep above 57°C or cool quickly.',
  'اطهُ كل مكون من الكشري منفردًا وضع عليه بطاقة. الأرز والمكرونة المطهيان عاليا الخطورة إذا بقيا دافئين: احفظهما فوق 57°م أو بردهما سريعًا.'))
rc('CUI-001', 'Koshari', 'الكشري', 3000, 300, 40, 75,
 [('Short-grain rice','أرز مصري',400),('Brown lentils','عدس بني',300),('Small macaroni','مكرونة صغيرة',300),('Chickpeas, cooked','حمص مسلوق',300),('Onion, thin sliced','بصل شرائح رفيعة',800),('Tomato purée','عصير طماطم مكثف',800),('Garlic','ثوم',40),('White vinegar','خل أبيض',60,'ml'),('Vegetable oil','زيت نباتي',300,'ml'),('Cumin, coriander, chilli, salt','كمون وكزبرة وشطة وملح',40),('Water','ماء',1500,'ml')],
 [('Fry onion in oil until evenly golden; drain and keep the oil.','حمّر البصل حتى يصير ذهبيًا متساويًا وصفِّه واحتفظ بالزيت.'),('Boil lentils until just tender; keep the liquid.','اسلق العدس حتى يطرى دون أن يتهرى واحتفظ بمائه.'),('Cook rice with lentils in onion oil, measured liquid and salt; cover until dry and separate.','اطهُ الأرز مع العدس بزيت البصل وسائل مقاس وملح وغطِّ حتى يجف وينفصل.'),('Boil macaroni in salted water; drain.','اسلق المكرونة في ماء مملح وصفِّ.'),('Cook garlic in oil, add vinegar, then tomato and spices; simmer 20 minutes.','شوّح الثوم وأضف الخل ثم الطماطم والتوابل واتركها 20 دقيقة.'),('Layer rice-lentils, macaroni, chickpeas, sauce and onion at service.','رتب عند التقديم الأرز بالعدس ثم المكرونة والحمص والصلصة والبصل.')],
 ('Hot components held ≥57°C.','المكونات الساخنة 57°م أو أعلى.'), ('Separate rice, tender lentils, crisp onion.','أرز منفصل وعدس طري وبصل مقرمش.'), ('Clear layers, red sauce, golden onion.','طبقات واضحة وصلصة حمراء وبصل ذهبي.'), ('Earthy, sweet onion, sharp and spiced sauce.','ترابي مع حلاوة البصل وصلصة حادة متبلة.'),
 ('Wheat (macaroni).','القمح (المكرونة).'), ('Soft rice; burnt onion; lentils overcooked before joining rice.','أرز معجن أو بصل محروق أو عدس زائد الطهي قبل ضمه للأرز.'), ('Naturally plant-based when the oil is vegetable.','طبق نباتي بطبيعته عند استخدام زيت نباتي.'), ('Deep bowl; sauces and daqqa on the side.','سلطانية عميقة والصلصة والدقة على الجانب.'))

# ---------- Levantine ----------
cu('levantine', 'Levantine cuisine: the shared table', 'المطبخ الشامي: المائدة المشتركة',
 ('Bilad al-Sham (today mainly Lebanon, Syria, Palestine and Jordan) shares olive oil, wheat, pulses, yoghurt, herbs and the meze table. This chapter covers the common base; the next four show national and regional identities.',
  'تشترك بلاد الشام (لبنان وسوريا وفلسطين والأردن أساسًا) في زيت الزيتون والقمح والبقول واللبن والأعشاب ومائدة المزة. يعرض هذا الفصل الأساس المشترك، والفصول الأربعة التالية الهويات الوطنية والإقليمية.'),
 [(('Coast','الساحل'), ('Fish, citrus, tahini sauces, raw herbs','السمك والحمضيات وصلصات الطحينة والأعشاب النيئة')),
  (('Mountains','الجبال'), ('Preserves (mouneh), kishk, wild greens','المؤونة والكشك والأعشاب البرية')),
  (('Inland plains and steppe','السهول والبادية'), ('Wheat, lamb, dairy, jameed','القمح والضأن والألبان والجميد'))],
 ('Olive oil, bulgur, freekeh, chickpeas, lentils, tahini, labneh, za’atar, sumac, pomegranate molasses, allspice and seven-spice, rose and orange blossom water.',
  'زيت الزيتون والبرغل والفريك والحمص والعدس والطحينة واللبنة والزعتر والسماق ودبس الرمان والبهار الحلو والسبع بهارات وماء الورد والزهر.'),
 ('Emulsified tahini and pulse purées, fine knife work for salads, stuffing vegetables and leaves, kibbeh shaping, yoghurt cooking stabilised with starch or egg.',
  'هرس البقول واستحلاب الطحينة، والتقطيع الدقيق للسلطات، وحشو الخضار والأوراق، وتشكيل الكبة، وطبخ اللبن المثبت بالنشا أو البيض.'),
 [(('Cold meze','المزة الباردة'), ('Hummus, mutabbal, tabbouleh, fattoush, labneh','الحمص والمتبل والتبولة والفتوش واللبنة')),
  (('Hot meze','المزة الساخنة'), ('Falafel, sambousek, fried kibbeh','الفلافل والسمبوسك والكبة المقلية')),
  (('Mains','الأطباق الرئيسية'), ('Mahashi, shish barak, mujaddara, grills','المحاشي والشيش برك والمجدرة والمشاوي')),
  (('Sweets','الحلويات'), ('Ma’amoul, knafeh, muhallabia','المعمول والكنافة والمهلبية'))],
 ('Meze is a rhythm of cold, hot, crisp, creamy and sour, not a random platter. Each household balances lemon, garlic and tahini differently.',
  'المزة إيقاع بين البارد والساخن والمقرمش والكريمي والحامض وليست أطباقًا عشوائية، ولكل بيت ميزان خاص لليمون والثوم والطحينة.'),
 ('Lemon plus a little pomegranate molasses can partly replace sumac; yoghurt with salt, drained, replaces labneh. Canned chickpeas work when warmed and puréed hot.',
  'يعوض الليمون مع قليل من دبس الرمان جزءًا من السماق، واللبن المملح المصفى يعوض اللبنة، والحمص المعلب مناسب إذا سُخن وهُرس ساخنًا.'),
 ('Tasting-menu meze in small, sharply defined portions; warm hummus with a spoon of spiced lamb; fattoush bread as a crisp tuile.',
  'مزة في قائمة تذوق بحصص صغيرة محددة، وحمص دافئ مع لحم متبل، وخبز الفتوش رقاقة مقرمشة.'),
 ('Tahini contains sesame, a major allergen. Keep raw-herb salads at 5°C or below and dress late.',
  'الطحينة سمسم وهو مسبب حساسية رئيسي. احفظ سلطات الأعشاب عند 5°م أو أقل وتبّلها متأخرًا.'))
rc('CUI-002', 'Hummus bi Tahina', 'حمص بالطحينة', 1000, 80, 20, 90,
 [('Dried chickpeas','حمص جاف',350),('Tahini','طحينة',220),('Lemon juice','عصير ليمون',80,'ml'),('Garlic','ثوم',10),('Iced water','ماء مثلج',120,'ml'),('Salt','ملح',10),('Bicarbonate of soda','بيكربونات الصوديوم',3),('Olive oil','زيت زيتون',40,'ml')],
 [('Soak chickpeas 12 hours; drain.','انقع الحمص 12 ساعة وصفِّه.'),('Boil with bicarbonate until very soft and crushable.','اسلقه مع البيكربونات حتى يصير طريًا جدًا سهل السحق.'),('Steep crushed garlic in lemon with salt; strain.','انقع الثوم المهروس في الليمون والملح ثم صفِّه.'),('Purée hot chickpeas; add tahini and lemon; loosen with iced water until fluffy.','اهرس الحمص ساخنًا وأضف الطحينة والليمون وخففه بالماء المثلج حتى يصير هشًا.'),('Rest, adjust, finish with oil.','أرِحه واضبط الطعم وزينه بالزيت.')],
 ('Chill to ≤5°C.','برد إلى 5°م أو أقل.'), ('Smooth, light, holds a swirl.','ناعم خفيف يحتفظ بشكله.'), ('Pale ivory with glossy oil.','عاجي فاتح بزيت لامع.'), ('Nutty, lemony, gentle garlic.','طعم الطحينة والليمون وثوم لطيف.'),
 ('Sesame.','السمسم.'), ('Undercooked chickpeas; too much garlic; thinning before tasting.','حمص ناقص الطهي أو ثوم زائد أو تخفيف قبل التذوق.'), ('Skins soften with bicarbonate; peeling is optional.','البيكربونات تلين القشر والتقشير اختياري.'), ('Spread with a well; whole chickpeas, paprika, parsley.','افرده بتجويف وزينه بحبات حمص وبابريكا وبقدونس.'))

# ---------- Lebanese ----------
cu('lebanese', 'Lebanese cuisine', 'المطبخ اللبناني',
 ('Mediterranean coast and high mountain: a herb-forward kitchen with a strong tradition of preserving (mouneh) and a well-known restaurant meze that travelled with the diaspora. Al-man’ouche is on the UNESCO list (2023).',
  'ساحل متوسطي وجبل مرتفع: مطبخ تغلب عليه الأعشاب، وتقليد قوي للمؤونة، ومزة مطاعم انتشرت مع المهاجرين. والمنقوشة مدرجة في قائمة اليونسكو (2023).'),
 [(('Beirut and coast','بيروت والساحل'), ('Samke harra, fish with tarator, urban meze','السمكة الحرة والسمك بالطرطور ومزة المدينة')),
  (('Tripoli','طرابلس'), ('Moghrabieh and a celebrated sweets tradition','المغربية وتقليد حلويات عريق')),
  (('Bekaa (Zahle)','البقاع (زحلة)'), ('Grills, sfiha from Baalbek, dairy','المشاوي وصفيحة بعلبك والألبان')),
  (('South and mountains','الجنوب والجبل'), ('Frakeh with kamouneh (a raw preparation: high risk), kishk, wild greens','الفراكة والكمونة (نيئة وعالية الخطورة) والكشك والبقول البرية'))],
 ('Parsley, mint, fine bulgur, olive oil, lemon, sumac, za’atar, seven-spice, kishk, pomegranate molasses.',
  'البقدونس والنعناع والبرغل الناعم وزيت الزيتون والليمون والسماق والزعتر والسبع بهارات والكشك ودبس الرمان.'),
 ('Very fine herb cutting without bruising, saj and oven flatbreads, charcoal grilling, preserving in oil, salt and whey.',
  'تقطيع الأعشاب ناعمًا دون هرس، وخبز الصاج والفرن، والشوي على الفحم، والحفظ بالزيت والملح والمصل.'),
 [(('Salads','السلطات'), ('Tabbouleh, fattoush','التبولة والفتوش')), (('Bakery','المخبوزات'), ('Man’ouche, fatayer, lahm bi ajin','المنقوشة والفطاير واللحم بعجين')),
  (('Mains','الرئيسية'), ('Kibbeh bil sanieh, sayadieh, fasolia, moghrabieh','كبة بالصينية وصيادية وفاصوليا ومغربية')), (('Sweets','الحلويات'), ('Meghli, sfouf, knafeh','المغلي والصفوف والكنافة'))],
 ('Tabbouleh is a parsley salad with a little bulgur, not a grain salad. Raw meat dishes are traditional but carry real risk and need legal permission and strict sourcing; most hotels should not serve them.',
  'التبولة سلطة بقدونس بقليل من البرغل لا سلطة حبوب. أطباق اللحم النيء تقليدية لكنها خطرة وتتطلب إجازة نظامية ومصدرًا صارمًا، ولا يُنصح بتقديمها في أغلب الفنادق.'),
 ('Quinoa is a gluten-free variant and should be named as such. A cooked kibbeh replaces raw preparations safely.',
  'الكينوا بديل خالٍ من الجلوتين ويجب ذكره، والكبة المطهية بديل آمن للنيئة.'),
 ('Herb salad served in little gem leaves; kibbeh as a filled sphere over yoghurt foam; arak-free aniseed dressing for halal venues.',
  'تبولة في أوراق خس صغيرة، وكبة كروية محشوة فوق رغوة زبادي، وتتبيلة يانسون دون عرق للمنشآت الحلال.'),
 ('Wash herbs, dry completely, cut to order in batches, and dress at the pass.','اغسل الأعشاب وجففها تمامًا وقطعها على دفعات حسب الطلب وتبلها عند الخروج.'))
rc('CUI-003', 'Tabbouleh', 'تبولة', 1000, 125, 45, 0,
 [('Flat parsley, leaves','ورق بقدونس',450),('Mint leaves','ورق نعناع',50),('Tomato, fine dice','طماطم مكعبات ناعمة',300),('Spring onion','بصل أخضر',70),('Fine bulgur','برغل ناعم',50),('Lemon juice','عصير ليمون',80,'ml'),('Olive oil','زيت زيتون',90,'ml'),('Salt','ملح',10)],
 [('Wash and spin herbs until dry.','اغسل الأعشاب وجففها تمامًا.'),('Soften bulgur in tomato juice and part of the lemon.','طرِّ البرغل بعصير الطماطم وبعض الليمون.'),('Slice herbs once with a sharp knife.','اقطع الأعشاب بضربة واحدة بسكين حادة.'),('Combine; dress and season just before service.','اخلط وتبّل قبل التقديم مباشرة.')],
 ('Serve at ≤5°C.','تقدم عند 5°م أو أقل.'), ('Light, separate, juicy.','خفيفة منفصلة وعصيرية.'), ('Bright green with red dice.','أخضر زاهٍ مع مكعبات حمراء.'), ('Fresh, sour, grassy.','منعشة حامضة عشبية.'),
 ('Wheat (bulgur).','القمح (البرغل).'), ('Wet herbs; blunt knife; early salting.','أعشاب مبللة أو سكين غير حادة أو تمليح مبكر.'), ('Parsley is the main ingredient.','البقدونس هو المكون الأساسي.'), ('Lettuce cups or a low bowl.','مع أوراق الخس أو في طبق منخفض.'))

# ---------- Syrian ----------
cu('syrian', 'Syrian cuisine', 'المطبخ السوري',
 ('Ancient trade cities give Syria one of the most refined urban kitchens of the region; Aleppo and Damascus have distinct schools, and displacement since 2011 has carried these recipes worldwide.',
  'مدن التجارة القديمة منحت سوريا مطبخًا مدنيًا من أرقى مطابخ المنطقة، ولحلب ودمشق مدرستان متميزتان، وقد حمل النزوح منذ 2011 وصفاتها إلى العالم.'),
 [(('Aleppo','حلب'), ('Many kibbeh forms, muhammara, cherry kebab, Aleppo pepper and pistachio','أنواع كثيرة من الكبة والمحمرة وكباب الكرز وفلفل حلب والفستق')),
  (('Damascus','دمشق'), ('Fatteh, harraq osbao, kabab hindi, Damascene sweets','الفتة وحراق أصبعه والكباب الهندي والحلويات الشامية')),
  (('Coast','الساحل'), ('Fish, citrus, chilli, stuffed breads','السمك والحمضيات والفلفل والخبز المحشي')),
  (('East and south','الشرق والجنوب'), ('Freekeh, thareed, lamb and dairy','الفريك والثريد والضأن والألبان'))],
 ('Aleppo pepper, pomegranate molasses, red pepper paste, bulgur, freekeh, pistachio, walnuts, tamarind, quince and sour cherry.',
  'فلفل حلب ودبس الرمان ودبس الفليفلة والبرغل والفريك والفستق والجوز والتمر الهندي والسفرجل والكرز الحامض.'),
 ('Fruit-and-meat cooking, multiple kibbeh shaping and poaching methods, sun-dried pepper paste, sweet-sour balancing.',
  'طبخ اللحم مع الفاكهة، وطرق متعددة لتشكيل الكبة وسلقها، ودبس الفليفلة المجفف، وموازنة الحلو والحامض.'),
 [(('Meze','المزة'), ('Muhammara, baba ghanouj','المحمرة وبابا غنوج')), (('Mains','الرئيسية'), ('Kibbeh labaniyeh, kabab karaz, kawaj, yalanji','كبة لبنية وكباب كرز وقواج ويالنجي')), (('Sweets','الحلويات'), ('Halawet el jibn, booza, mabroumeh','حلاوة الجبن والبوظة والمبرومة'))],
 ('State whether a recipe is Aleppine, Damascene or coastal. The same name can mean different dishes.','اذكر هل الوصفة حلبية أم دمشقية أم ساحلية، فقد يدل الاسم الواحد على أطباق مختلفة.'),
 ('Aleppo pepper may be replaced by a mild fruity chilli flake with a little paprika and oil; it will not taste identical.','يعوض فلفل حلب برقائق فلفل خفيف مع بابريكا وزيت، لكن الطعم لن يتطابق.'),
 ('Muhammara as a glaze for grilled fish; sour cherry reduction with lamb loin; booza with pistachio crust.','المحمرة طلاء للسمك المشوي، واختزال الكرز الحامض مع خاصرة الضأن، وبوظة بقشرة فستق.'),
 ('Walnut, wheat and sesame appear often; keep a written allergen matrix for the meze station.','الجوز والقمح والسمسم متكررة، فاحتفظ بجدول مكتوب لمسببات الحساسية في محطة المزة.'))
rc('CUI-004', 'Muhammara', 'محمرة', 800, 60, 20, 30,
 [('Red bell pepper, raw','فلفل أحمر نيء',900),('Walnuts','جوز',150),('Breadcrumbs','بقسماط',60),('Pomegranate molasses','دبس رمان',50),('Aleppo pepper','فلفل حلب',10),('Olive oil','زيت زيتون',60,'ml'),('Cumin','كمون',4),('Salt','ملح',8)],
 [('Roast peppers until blistered; peel, seed and drain.','اشوِ الفلفل حتى ينتفخ جلده وقشره وانزع البذور وصفِّه.'),('Toast walnuts lightly.','حمص الجوز تحميصًا خفيفًا.'),('Pulse walnuts and crumbs, then pepper and seasonings to a coarse paste.','اطحن الجوز والبقسماط ثم أضف الفلفل والتتبيلة لعجينة خشنة.'),('Stream in oil; rest and adjust.','أضف الزيت تدريجيًا وأرِح واضبط الطعم.')],
 ('Chill to ≤5°C.','برد إلى 5°م أو أقل.'), ('Thick, slightly coarse.','كثيفة خشنة قليلًا.'), ('Deep brick red.','أحمر طوبي غامق.'), ('Sweet-sour, smoky, warm heat.','حلو حامض مدخن مع حرارة دافئة.'),
 ('Walnut (tree nut), wheat.','الجوز (مكسرات) والقمح.'), ('Watery peppers; over-blending to a purée.','فلفل غير مصفى أو خلط زائد.'), ('Flavour improves after some hours.','تتحسن النكهة بعد ساعات.'), ('Shallow bowl, oil, walnut pieces.','طبق مسطح مع زيت وقطع جوز.'))

# ---------- Palestinian ----------
cu('palestinian', 'Palestinian cuisine', 'المطبخ الفلسطيني',
 ('A kitchen of olive groves, wheat, village ovens and seasonal foraging, with Galilee, central highland, coastal and desert traditions. Olive harvest and family gatherings shape its signature dishes.',
  'مطبخ الزيتون والقمح وأفران القرى وجمع النباتات الموسمية، بتقاليد الجليل والمرتفعات الوسطى والساحل والبادية. وموسم الزيتون والتجمعات العائلية يصوغان أطباقه المميزة.'),
 [(('Galilee','الجليل'), ('Bulgur, kibbeh, wild herbs','البرغل والكبة والأعشاب البرية')),
  (('West Bank highlands','مرتفعات الضفة'), ('Musakhan, maftoul, taboon bread, maqluba','المسخن والمفتول وخبز الطابون والمقلوبة')),
  (('Gaza and coast','غزة والساحل'), ('Dill seed and green chilli, sumagiyya, seafood clay pots','عين جرادة (بذر الشبت) والفلفل الأخضر والسماقية وزبدية الجمبري')),
  (('South and desert','الجنوب والبادية'), ('Dried yoghurt, lamb, qidreh of Hebron','اللبن المجفف والضأن وقدرة الخليل'))],
 ('Olive oil, sumac, za’atar, onion, maftoul (hand-rolled wheat), freekeh, jameed or laban, dukka, carob, figs.',
  'زيت الزيتون والسماق والزعتر والبصل والمفتول والفريك والجميد أو اللبن والدقة والخروب والتين.'),
 ('Slow onion softening in generous oil, taboon and saj baking, hand-rolling and steaming maftoul, inverted pot cooking.',
  'تذبيل البصل ببطء في زيت وفير، والخبز في الطابون والصاج، وفتل المفتول وطهيه بالبخار، والطبخ في القدر المقلوب.'),
 [(('Table','المائدة'), ('Zeit and za’atar, labneh, galayet bandora','الزيت والزعتر واللبنة وقلاية البندورة')), (('Mains','الرئيسية'), ('Musakhan, maqluba, maftoul, mansaf, warak dawali','المسخن والمقلوبة والمفتول والمنسف وورق الدوالي')), (('Sweets','الحلويات'), ('Knafeh Nabulsiyeh, mutabbaq, qatayef','الكنافة النابلسية والمطبق والقطايف'))],
 ('Musakhan depends on good olive oil and plenty of sumac and onion; reducing them changes the dish.','المسخن يعتمد على زيت زيتون جيد ووفرة السماق والبصل، وتقليلها يغير الطبق.'),
 ('A sturdy flatbread replaces taboon; couscous is not the same as maftoul but can be named as a substitute.','يعوض خبز مسطح متين خبزَ الطابون، والكسكس ليس مفتولًا لكنه بديل يذكر صراحة.'),
 ('Individual musakhan with pulled chicken in thin bread rolls, sumac onion jam, pine nuts and oil pearls.','مسخن فردي بدجاج مفتت في لفائف خبز رقيق مع مربى البصل بالسماق والصنوبر.'),
 ('Hold chicken at 57°C or above; assemble with bread near service so the base stays textured.','احفظ الدجاج عند 57°م أو أعلى وركّبه على الخبز قرب التقديم ليحتفظ بقوامه.'))
rc('CUI-005', 'Musakhan', 'مسخن', 2400, 400, 30, 60,
 [('Chicken leg quarters','أوراك دجاج كاملة',1800),('Onion, sliced','بصل شرائح',1500),('Olive oil','زيت زيتون',300,'ml'),('Sumac','سماق',60),('Taboon or flat bread','خبز طابون أو مسطح',600),('Allspice, cardamom, salt, pepper','بهار وهيل وملح وفلفل',30),('Pine nuts','صنوبر',60)],
 [('Season chicken; roast to 74°C or above at the thickest part.','تبّل الدجاج واشوِه حتى 74°م أو أعلى في أسمك جزء.'),('Cook onion slowly in oil until soft and golden; add sumac.','اطهُ البصل ببطء في الزيت حتى يلين ويشقر ثم أضف السماق.'),('Brush bread with onion oil; spread onion.','ادهن الخبز بزيت البصل ووزع البصل.'),('Top with chicken; bake briefly; finish with toasted pine nuts.','ضع الدجاج واخبز قليلًا وزين بالصنوبر المحمص.')],
 ('Chicken core ≥74°C.','قلب الدجاج 74°م أو أعلى.'), ('Juicy chicken, silky onion, bread crisp at edges.','دجاج عصيري وبصل ناعم وخبز مقرمش الأطراف.'), ('Deep red-gold.','ذهبي محمر.'), ('Sumac sourness, sweet onion, fruity oil.','حموضة السماق وحلاوة البصل ونكهة الزيت.'),
 ('Wheat; pine nut (allergen rules vary).','القمح والصنوبر (تختلف قواعد تصنيفه).'), ('Fried-hard onion; weak sumac; soggy bread.','بصل محمر قاسٍ أو سماق ضعيف أو خبز معجن.'), ('Traditionally eaten by hand and shared.','يؤكل تقليديًا باليد ويُتشارك.'), ('Whole on bread per portion, yoghurt aside.','قطعة على الخبز لكل حصة مع الزبادي.'))

# ---------- Jordanian ----------
cu('jordanian', 'Jordanian cuisine', 'المطبخ الأردني',
 ('Shaped by Bedouin hospitality and settled farming. Al-Mansaf, a festive banquet with its social meanings, was inscribed by UNESCO in 2022.',
  'صاغته كرم البادية وزراعة المستقرين. أدرجت اليونسكو المنسف، بوصفه وليمة ذات دلالات اجتماعية، عام 2022.'),
 [(('North','الشمال'), ('Wheat, olive oil, mekmoura','القمح وزيت الزيتون والمكمورة')), (('Centre','الوسط'), ('Urban mixed Levantine table','مائدة شامية مدنية متنوعة')),
  (('South (Karak)','الجنوب (الكرك)'), ('Jameed, mansaf, rashouf','الجميد والمنسف والرشوف')), (('Desert and Aqaba','البادية والعقبة'), ('Zarb pit cooking; sayadieh on the Red Sea','الزرب في حفرة، والصيادية على البحر الأحمر'))],
 ('Jameed (dried fermented yoghurt), samneh baladi, lamb, rice, bulgur, shrak bread, sumac, almonds.','الجميد (لبن مخمر مجفف) والسمن البلدي والضأن والأرز والبرغل وخبز الشراك والسماق واللوز.'),
 ('Dissolving jameed and simmering the sauce with constant stirring; poaching lamb in it; pit roasting.','إذابة الجميد وغلي مرقه مع التحريك المستمر، وطهي اللحم فيه، والشوي في الحفرة.'),
 [(('Festive','المناسبات'), ('Mansaf','المنسف')), (('Everyday','اليومي'), ('Galayet bandora, mujaddara, rashouf','قلاية البندورة والمجدرة والرشوف')), (('Desert','البادية'), ('Zarb, arbood bread','الزرب وخبز العربود'))],
 ('Jameed gives the defining sharp, salty depth; yoghurt alone is a different, milder dish.','الجميد يعطي العمق الحامض المالح المميز، والزبادي وحده يعطي طبقًا أخف ومختلفًا.'),
 ('If jameed is unavailable, use stabilised strained yoghurt with a little kishk and state the change.','عند غياب الجميد استخدم زباديًا مصفى مثبتًا مع قليل من الكشك واذكر التغيير.'),
 ('Lamb shoulder pressed and portioned, jameed sauce as a light foam, crisp shrak tuile.','كتف ضأن مضغوط مقطع حصصًا، وصلصة جميد رغوية خفيفة، ورقاقة شراك مقرمشة.'),
 ('Jameed is very salty: taste before adding salt. Cool large batches of sauce and meat in shallow pans.','الجميد شديد الملوحة فتذوق قبل الملح. برد الكميات الكبيرة في أوانٍ ضحلة.'))
rc('CUI-006', 'Mansaf', 'منسف', 3600, 450, 40, 180,
 [('Lamb shoulder, bone-in pieces','كتف ضأن بالعظم قطع',2000),('Jameed, soaked','جميد منقوع',300),('Water','ماء',2000,'ml'),('Rice','أرز',800),('Ghee','سمن',120),('Shrak bread','خبز شراك',300),('Almonds and pine nuts','لوز وصنوبر',100),('Turmeric and spices','كركم وبهارات',15)],
 [('Soak jameed overnight; blend and strain into the water.','انقع الجميد ليلة واخلطه وصفِّه مع الماء.'),('Blanch lamb and skim.','اسلق اللحم سلقًا أوليًا وأزل الريم.'),('Bring jameed to a simmer stirring; add lamb; cook until tender.','أوصل الجميد للغليان الهادئ مع التحريك وأضف اللحم حتى ينضج ويطرى.'),('Cook rice with ghee and turmeric.','اطهُ الأرز بالسمن والكركم.'),('Layer bread, a ladle of sauce, rice, lamb and toasted nuts.','رتب الخبز ثم مغرفة صلصة ثم الأرز واللحم والمكسرات.')],
 ('Lamb simmered until tender (well above 63°C).','اللحم يطهى حتى الطراوة (أعلى كثيرًا من 63°م).'), ('Tender meat, separate rice, pouring sauce.','لحم طري وأرز منفصل وصلصة سائلة.'), ('Ivory sauce, golden rice.','صلصة عاجية وأرز ذهبي.'), ('Sour, salty, rich.','حامض مالح غني.'),
 ('Milk, wheat, tree nuts.','الحليب والقمح والمكسرات.'), ('Unstirred sauce that splits; salting early.','ترك الصلصة دون تحريك فتنفصل، أو التمليح المبكر.'), ('Serve extra sauce hot at the table.','قدّم صلصة ساخنة إضافية على المائدة.'), ('Shared platter or individual shallow bowl.','صينية مشتركة أو طبق فردي ضحل.'))

# ---------- Gulf ----------
cu('gulf', 'Gulf cuisine', 'المطبخ الخليجي',
 ('Desert herding, pearl-diving coasts and Indian Ocean trade (spices, rice, dried lime) formed the food of Saudi Arabia, the UAE, Kuwait, Qatar, Bahrain and Oman. Arabic coffee and harees are on UNESCO lists. Saudi Arabia alone has strongly different regions.',
  'كوّن رعي الصحراء وسواحل الغوص وتجارة المحيط الهندي (البهارات والأرز واللومي) طعام السعودية والإمارات والكويت وقطر والبحرين وعمان. والقهوة العربية والهريس مدرجان لدى اليونسكو. وللسعودية وحدها أقاليم شديدة التباين.'),
 [(('Saudi Arabia: Najd, Hijaz, Asir, East','السعودية: نجد والحجاز وعسير والشرقية'), ('Jareesh and qursan; saleeg and mabshoor; areekah; hasawi rice','الجريش والقرصان، والسليق، والعريكة، والأرز الحساوي')),
  (('UAE and Qatar','الإمارات وقطر'), ('Harees, machboos, thareed, luqaimat','الهريس والمكبوس والثريد واللقيمات')),
  (('Kuwait and Bahrain','الكويت والبحرين'), ('Mutabbaq samak, muhammar (sweet rice)','المطبق سمك والمحمر')),
  (('Oman','عمان'), ('Shuwa (pit-cooked meat), halwa, coastal and East African links','الشواء العماني في التنور الأرضي والحلوى وصلات شرق أفريقيا'))],
 ('Basmati rice, loomi (dried lime), bezar or baharat mixes, cardamom, saffron, rose water, ghee, dates, camel and lamb, kingfish and hamour.',
  'أرز بسمتي واللومي والبزار أو البهارات والهيل والزعفران وماء الورد والسمن والتمر ولحم الإبل والضأن والكنعد والهامور.'),
 ('One-pot spiced rice over stock, long beating of wheat and meat (harees), underground oven cooking, roasting coffee.','الأرز المتبل في قدر واحد مع المرق، وضرب القمح واللحم طويلًا (الهريس)، والطهي تحت الأرض، وتحميص القهوة.'),
 [(('Rice','الأرز'), ('Machboos, kabsa, mandi, biryani (from South Asian exchange)','المكبوس والكبسة والمندي والبرياني (من التبادل مع جنوب آسيا)')), (('Wheat','القمح'), ('Harees, jareesh, thareed','الهريس والجريش والثريد')), (('Sweets and hospitality','الحلويات والضيافة'), ('Luqaimat, balaleet, dates with gahwa','اللقيمات والبلاليط والتمر مع القهوة'))],
 ('Kabsa, mandi and machboos are related but not identical in method; do not use the names interchangeably. Coffee service has its own etiquette.','الكبسة والمندي والمكبوس متقاربة لكنها ليست متطابقة الطريقة فلا تخلط أسماءها. ولتقديم القهوة آداب خاصة.'),
 ('Loomi can be approximated with lime zest and a squeeze of juice; choose seafood species that are legal and sustainably sourced.','يقارب اللومي ببرش الليم وقليل من عصيره، واختر أنواعًا بحرية مسموحًا بصيدها ومستدامة.'),
 ('Harees as a silky course with browned butter; camel loin cooked precisely; saffron-cardamom milk cake.','هريس ناعم مع زبدة محمرة، وخاصرة إبل بطهي دقيق، وكيك الحليب بالزعفران والهيل.'),
 ('Banquet rice is a classic cooling risk: never leave at room temperature; if leftovers are reheated for hot holding, reheat all parts to 74°C for 15 seconds within 2 hours under the applicable food-safety plan.','أرز الولائم خطر تبريد معروف: لا يترك بحرارة الغرفة، إذا أعيد تسخين الباقي للحفظ الساخن، فيجب أن تصل جميع أجزائه إلى 74°م لمدة 15 ثانية خلال ساعتين وفق خطة سلامة الغذاء المعتمدة.'))
rc('CUI-007', 'Chicken Machboos', 'مكبوس دجاج', 3000, 500, 30, 75,
 [('Chicken quarters','دجاج أرباع',1800),('Basmati rice','أرز بسمتي',750),('Onion','بصل',400),('Tomato','طماطم',300),('Dried lime','لومي',15),('Bezar spice mix','بهارات خليجية',25),('Ghee','سمن',80),('Water or stock','ماء أو مرق',1500,'ml'),('Salt','ملح',20),('Garlic and ginger','ثوم وزنجبيل',40)],
 [('Soften onion in ghee; add aromatics and spices.','ذبّل البصل في السمن وأضف المنكهات والبهارات.'),('Add chicken, tomato, loomi and water; simmer until chicken reaches 74°C.','أضف الدجاج والطماطم واللومي والماء واطهُ حتى يبلغ 74°م.'),('Remove chicken; colour it in the oven.','أخرج الدجاج وحمره في الفرن.'),('Measure liquid; add soaked rice; cover and cook gently.','قس السائل وأضف الأرز المنقوع وغطِّ واطهُ بهدوء.'),('Rest, fluff and top with chicken.','أرِح وفكك وضع الدجاج فوقه.')],
 ('Chicken core ≥74°C.','قلب الدجاج 74°م أو أعلى.'), ('Long separate grains, tender meat.','حبات طويلة منفصلة ولحم طري.'), ('Amber rice, browned chicken.','أرز عنبري ودجاج محمر.'), ('Warm spice, lime bitterness.','بهارات دافئة ومرارة اللومي.'),
 ('Check the spice mix label; ghee contains milk.','تحقق من بطاقة البهارات، والسمن يحتوي على الحليب.'), ('Unmeasured liquid; stirring the rice; lime seeds causing bitterness.','سائل غير مقاس أو تقليب الأرز أو بذور اللومي المرة.'), ('Serve with daqoos (tomato-chilli sauce).','يقدم مع الدقوس.'), ('Rice bed, chicken on top, fried onion and raisins.','طبقة أرز والدجاج فوقها مع بصل وزبيب.'))

# ---------- Moroccan ----------
cu('moroccan', 'Moroccan cuisine', 'المطبخ المغربي',
 ('Amazigh foundations with Arab, Andalusi, Jewish, saharan and Atlantic-Mediterranean influences. Couscous knowledge and practices are inscribed by UNESCO as a shared Maghreb element (Algeria, Mauritania, Morocco, Tunisia; 2020).',
  'أساس أمازيغي مع تأثيرات عربية وأندلسية ويهودية وصحراوية ومتوسطية أطلسية. ومعارف الكسكس وممارساته مدرجة لدى اليونسكو عنصرًا مغاربيًا مشتركًا (الجزائر وموريتانيا والمغرب وتونس، 2020).'),
 [(('Fes','فاس'), ('Refined urban cookery: pastilla, sweet-savoury tagines','طبخ مدني راقٍ: البسطيلة وطواجن الحلو والمالح')), (('Marrakech','مراكش'), ('Tanjia, slow-cooked in the embers of bath furnaces','الطنجية المطهية ببطء في رماد أفران الحمامات')),
  (('Atlantic and north coast','الساحل الأطلسي والشمالي'), ('Sardines, chermoula fish, Spanish links in the north','السردين وسمك الشرمولة وتأثير إسباني في الشمال')), (('Atlas, Souss, south','الأطلس وسوس والجنوب'), ('Barley, argan oil, amlou, dates','الشعير وزيت الأركان وأملو والتمر'))],
 ('Preserved lemon, olives, ras el hanout (varies by seller), saffron, ginger, cumin, paprika, argan and olive oils, smen.','الليمون المصير والزيتون ورأس الحانوت (يختلف حسب العطار) والزعفران والزنجبيل والكمون والفلفل الحلو وزيت الأركان والزيتون والسمن المعتق.'),
 ('Tagine (covered gentle braise), steaming couscous two or three times, warqa pastry, chermoula marinating.','الطاجين (طهي مغطى هادئ)، وتبخير الكسكس مرتين أو ثلاثًا، ورقائق الورقة، وتتبيل الشرمولة.'),
 [(('Starters','المقبلات'), ('Cooked salads: zaalouk, taktouka','السلطات المطبوخة: الزعلوك والتكتوكة')), (('Soups','الشوربات'), ('Harira, bissara','الحريرة والبيصارة')), (('Mains','الرئيسية'), ('Tagines, Friday couscous, mechoui, pastilla','الطواجن وكسكس الجمعة والمشوي والبسطيلة')), (('Sweets and tea','الحلويات والشاي'), ('Chebakia, kaab el ghazal; mint tea','الشباكية وكعب الغزال وأتاي النعناع'))],
 ('Couscous is steamed, not boiled. Instant couscous is a convenience product and should not be presented as hand-steamed.','الكسكس يطهى بالبخار لا بالسلق، والسريع منتج مساعد لا يقدم على أنه مبخر يدويًا.'),
 ('A heavy covered pot replaces a clay tagine; lemon zest with brine only approximates preserved lemon.','قدر ثقيل مغطى يعوض طاجين الفخار، وبرش الليمون مع الملح يقارب المصير ولا يساويه.'),
 ('Deconstructed pastilla with pigeon or chicken in crisp layers; chermoula beurre blanc with sea bass.','بسطيلة مفككة بالحمام أو الدجاج في رقائق، وصلصة زبدة بالشرمولة مع القاروص.'),
 ('Clay needs gradual heating and a diffuser; check that glazes are food-safe and lead-free.','الفخار يحتاج تسخينًا تدريجيًا وموزع حرارة، وتحقق من أن طلاءه آمن وخالٍ من الرصاص.'))
rc('CUI-008', 'Chicken Tagine with Preserved Lemon and Olives', 'طاجين الدجاج بالليمون المصير والزيتون', 2100, 350, 30, 70,
 [('Chicken pieces','قطع دجاج',1600),('Onion, grated','بصل مبشور',500),('Preserved lemon','ليمون مصير',80),('Green olives','زيتون أخضر',180),('Ginger, turmeric, pepper, saffron','زنجبيل وكركم وفلفل وزعفران',15),('Garlic','ثوم',20),('Olive oil','زيت زيتون',80,'ml'),('Coriander and parsley','كزبرة وبقدونس',60),('Water','ماء',300,'ml')],
 [('Marinate chicken with spices, garlic, herbs and oil, chilled.','تبّل الدجاج بالبهارات والثوم والأعشاب والزيت في التبريد.'),('Cook with onion and water, covered, gently.','اطهُه مع البصل والماء مغطى على نار هادئة.'),('At 74°C add olives and lemon rind.','عند 74°م أضف الزيتون وقشر المصير.'),('Reduce sauce until it coats; season last.','قلل الصلصة حتى تكسو واضبط الملح أخيرًا.')],
 ('Chicken core ≥74°C.','قلب الدجاج 74°م أو أعلى.'), ('Meat leaving the bone, thick onion sauce.','لحم يفارق العظم وصلصة بصل كثيفة.'), ('Golden sauce, bright rind.','صلصة ذهبية وقشر زاهٍ.'), ('Citrus, briny, warm spice.','حمضي مملح ببهارات دافئة.'),
 ('None of the major allergens by ingredient; check olives and spice labels.','لا مسببات رئيسية من المكونات، وتحقق من بطاقات الزيتون والبهارات.'), ('Too much water; salting before lemon and olives.','ماء زائد أو تمليح قبل المصير والزيتون.'), ('Serve with bread.','يقدم مع الخبز.'), ('In the tagine or a shallow bowl with sauce spooned over.','في الطاجين أو طبق ضحل مع الصلصة.'))

# ---------- Tunisian ----------
cu('tunisian', 'Tunisian cuisine', 'المطبخ التونسي',
 ('Mediterranean and Saharan, with Amazigh, Punic, Arab, Andalusi, Jewish, Ottoman and Italian layers. Harissa knowledge and practices are on the UNESCO list (2022).',
  'متوسطي وصحراوي بطبقات أمازيغية وقرطاجية وعربية وأندلسية ويهودية وعثمانية وإيطالية. ومعارف الهريسة وممارساتها في قائمة اليونسكو (2022).'),
 [(('North and Tunis','الشمال وتونس العاصمة'), ('Urban stews, tajine tunisien (an egg bake)','مرق المدينة والطاجين التونسي (خليط بيض في الفرن)')), (('Cap Bon','الوطن القبلي'), ('Harissa peppers, citrus','فلفل الهريسة والحمضيات')),
  (('Sfax and Djerba','صفاقس وجربة'), ('Fish couscous, octopus, steamed rice djerbien','كسكس بالحوت والأخطبوط والأرز الجربي')), (('Interior and south','الداخل والجنوب'), ('Barley, dried meat (kaddid), dates','الشعير والقديد والتمر'))],
 ('Harissa, tabil spice mix, caraway, olive oil, capers, tuna, preserved lemon, semolina.','الهريسة والتابل والكروية وزيت الزيتون والكبر والتن والليمون المصير والسميد.'),
 ('Pepper pastes, frying thin pastry around egg (brik), bain-marie steaming, couscous with fish.','معاجين الفلفل، وقلي رقائق البريك حول البيض، والطهي بالبخار، والكسكس بالسمك.'),
 [(('Starters','المقبلات'), ('Salade mechouia, brik, omek houria','السلطة المشوية والبريك وأمك حورية')), (('Soups','الشوربات'), ('Lablabi, chorba frik','اللبلابي وشوربة الفريك')), (('Mains','الرئيسية'), ('Fish couscous, ojja, mloukhia (long-cooked powder)','كسكس الحوت والعجة والملوخية (المطهية طويلًا من المسحوق)')), (('Sweets','الحلويات'), ('Makroudh, bambalouni, assida zgougou','المقروض والبمبالوني وعصيدة الزقوقو'))],
 ('Tunisian mloukhia, tajine and ojja differ completely from dishes with similar names elsewhere. Name them clearly.','الملوخية والطاجين والعجة التونسية مختلفة تمامًا عن سمياتها في بلدان أخرى، فسمها بوضوح.'),
 ('Harissa strength varies greatly: add by taste. Good canned tuna is a normal ingredient here, not a shortcut.','قوة الهريسة متفاوتة فأضفها بالتذوق، والتن المعلب الجيد مكون معتاد وليس اختصارًا.'),
 ('Lablabi as a refined broth with a low-temperature egg (pasteurised for service); brik as a canapé.','اللبلابي مرقًا راقيًا مع بيض مطهو بحرارة منخفضة (مبستر للخدمة)، والبريك كانابيه.'),
 ('Runny egg in brik or lablabi is a risk for vulnerable guests; offer fully cooked or pasteurised egg.','البيض السائل في البريك أو اللبلابي خطر على الفئات الحساسة، فقدم بيضًا مطهيًا تمامًا أو مبسترًا.'))
rc('CUI-009', 'Lablabi', 'لبلابي', 2400, 400, 20, 90,
 [('Dried chickpeas','حمص جاف',500),('Water','ماء',2500,'ml'),('Garlic','ثوم',30),('Harissa','هريسة',60),('Cumin','كمون',10),('Stale bread','خبز بائت',360),('Olive oil','زيت زيتون',90,'ml'),('Canned tuna','تن معلب',240),('Eggs, pasteurised','بيض مبستر',360),('Lemon juice','عصير ليمون',60,'ml'),('Salt and capers','ملح وكبر',40)],
 [('Soak chickpeas overnight.','انقع الحمص ليلة.'),('Simmer until tender; add garlic, cumin and salt.','اطهُه حتى يطرى وأضف الثوم والكمون والملح.'),('For general service, cook eggs fully. Serve soft-cooked eggs only where local rules permit, under an approved procedure with required consumer advisory; do not serve undercooked eggs to highly susceptible populations.','للخدمة العامة، اطهُ البيض تمامًا. لا يقدم البيض نصف المطهو إلا إذا سمحت اللوائح المحلية ووفق إجراء معتمد وتنبيه المستهلك المطلوب؛ ولا يقدم البيض غير مكتمل الطهي للفئات شديدة التأثر.'),('Tear bread into warm bowls; ladle boiling broth and chickpeas.','قطع الخبز في السلطانيات واغرف المرق المغلي والحمص.'),('Top with harissa, tuna, egg, capers, oil and lemon.','أضف الهريسة والتن والبيض والكبر والزيت والليمون.')],
 ('Broth served ≥63°C (hold ≥57°C).','يقدم المرق ساخنًا (يحفظ 57°م أو أعلى).'), ('Soft bread, tender chickpeas, loose broth.','خبز متشرب وحمص طري ومرق خفيف.'), ('Red harissa, yellow yolk, green capers.','أحمر الهريسة وأصفر البيض وأخضر الكبر.'), ('Garlic, cumin, chilli, lemon.','ثوم وكمون وحرارة وليمون.'),
 ('Wheat, fish, egg.','القمح والسمك والبيض.'), ('Fresh soft bread turns to paste; under-seasoned broth.','الخبز الطازج يتعجن، والمرق ناقص التتبيل.'), ('Guests traditionally mix at the table.','يخلطه الضيف على المائدة تقليديًا.'), ('Deep clay bowl.','سلطانية فخار عميقة.'))

QUIZ = [
 (('Which element did UNESCO inscribe for Egypt in December 2025?','ما العنصر الذي أدرجته اليونسكو لمصر في ديسمبر 2025؟'), [('Koshari','الكشري'),('Molokhia','الملوخية'),('Fatta','الفتة')], 0, ('Koshari and its practices.','الكشري وممارساته.')),
 (('The main ingredient of Lebanese tabbouleh is:','المكون الأساسي في التبولة اللبنانية:'), [('Bulgur','البرغل'),('Parsley','البقدونس'),('Tomato','الطماطم')], 1, ('Bulgur is a small part.','البرغل جزء صغير.')),
 (('The defining dairy of Jordanian mansaf is:','منتج الألبان المميز للمنسف الأردني:'), [('Jameed','الجميد'),('Cream','الكريمة'),('Mozzarella','الموتزاريلا')], 0, ('Dried fermented yoghurt.','لبن مخمر مجفف.')),
 (('Traditional couscous is:','الكسكس التقليدي:'), [('Fried','يقلى'),('Boiled like pasta','يسلق كالمكرونة'),('Steamed','يطهى بالبخار')], 2, ('Steamed in stages.','بالبخار على مراحل.')),
 (('The major allergen in tahini is:','مسبب الحساسية الرئيسي في الطحينة:'), [('Sesame','السمسم'),('Soy','الصويا'),('Peanut','الفول السوداني')], 0, ('Tahini is ground sesame.','الطحينة سمسم مطحون.')),
]
CHECKLIST = [('Names the region and occasion of a dish','يذكر إقليم الطبق ومناسبته'), ('Cooks the baseline version before interpreting it','يطهو النسخة المرجعية قبل إعادة تفسيرها'),
             ('Declares allergens, pork, alcohol and animal additives','يعلن مسببات الحساسية والخنزير والكحول والإضافات الحيوانية'), ('States substitutions honestly on the menu','يذكر البدائل بصدق في القائمة'),
             ('Applies cooling and hot-holding limits to every dish','يطبق حدود التبريد والحفظ الساخن على كل طبق')]
REFS = [
 ('Roden, C. (2000). <i>The New Book of Middle Eastern Food</i>. Knopf.', None),
 ('Helou, A. (2018). <i>Feast: Food of the Islamic World</i>. Ecco.', None),
 ('Abdennour, S. <i>Egyptian Cooking: A Practical Guide</i>. American University in Cairo Press.', None),
 ('Kassis, R. (2017). <i>The Palestinian Table</i>. Phaidon.', None),
 ('Wolfert, P. (2011). <i>The Food of Morocco</i>. Ecco.', None),
 ('UNESCO. Koshari, everyday dish and associated practices (inscribed 2025).', 'https://ich.unesco.org/en/RL/koshari-everyday-dish-and-associated-practices-02278'),
 ('UNESCO. Al-Mansaf in Jordan (inscribed 2022).', 'https://ich.unesco.org/en/RL/al-mansaf-in-jordan-a-festive-banquet-and-its-cultural-meanings-01849'),
 ('UNESCO. Lists of Intangible Cultural Heritage (couscous, harissa, al-man’ouche, Arabic coffee, harees, washoku, gastronomic meal of the French, traditional Mexican cuisine, Italian cooking).', 'https://ich.unesco.org/en/lists'),
]

import content_cuisines_world  # noqa: E402,F401  appends the other cuisines

# ---- P10b: objectives/mistakes per cuisine, 4-option balanced quiz (after the world half has been appended) ----
import content_cuisines_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_DISTRACTOR = [('Taameya','الطعمية'),('Rice','الأرز'),('Ghee','السمن'),('Baked','يخبز'),('Lupin','الترمس'),('Tomato','طماطم'),('Reduces the need for freezing','يقلل الحاجة إلى التجميد'),('Is a type of vinegar','نوع من الخل')]
assert len(QUIZ) == len(_DISTRACTOR)
QUIZ[:] = build_quiz(list(QUIZ), _DISTRACTOR, X.EXTRA_QUIZ)
for _i, (_t, _u) in enumerate(REFS):
    if _u == 'https://www.fda.gov/media/164194/download':
        REFS[_i] = (_t.replace('Food Code 2022', 'Food Code 2026'), 'https://www.fda.gov/media/194741/download?attachment')
REFS += X.EXTRA_REFS
