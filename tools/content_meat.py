from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('anatomy', 'Meat structure and anatomy', 'تركيب اللحم وتشريحه',
 P('Meat is mainly muscle: water, protein, fat and connective tissue. Fibres are bundled and wrapped in <b>collagen</b>; <b>elastin</b> (silverskin, gristle) does not soften usefully with cooking. Muscles that work hard (shin, neck, shoulder) carry more connective tissue and flavour and suit slow moist cooking; little-used muscles (tenderloin, loin) are tender and suit quick cooking. <b>Marbling</b> is fat inside the muscle.', 'اللحم في معظمه عضلات: ماء وبروتين ودهن ونسيج ضام. الألياف مجمعة ومغلفة بـ<b>الكولاجين</b>، أما <b>الإيلاستين</b> (الغشاء الفضي والغضاريف) فلا يلين بالطهي بصورة مفيدة. العضلات كثيرة العمل (الموزة والرقبة والكتف) أغنى بالنسيج الضام والنكهة وتناسب الطهي الرطب البطيء، وقليلة العمل (الفيليه والبيت الكلاوي) طرية وتناسب الطهي السريع. <b>التعريق Marbling</b> هو الدهن داخل العضلة.'),
 NOTE('<b>Always cut across the grain</b> when slicing cooked meat: shorter fibres chew more easily.', '<b>قطّع دائمًا عكس اتجاه الألياف</b> عند تشريح اللحم المطهو، فالألياف القصيرة أسهل مضغًا.'))

ch('cuts', 'Primary and secondary cuts', 'القطعيات الرئيسية والفرعية',
 P('Primal names and boundaries differ between Egyptian, US, British and French butchery. Specify with a photo and the supplier’s code, not a name alone.', 'تختلف أسماء القطعيات وحدودها بين الجزارة المصرية والأمريكية والبريطانية والفرنسية. حدد بالصورة وكود المورد لا بالاسم وحده.'),
 TABLE([('Beef / veal area','منطقة البقري / العجل'),('Sub-cuts','القطعيات الفرعية'),('Best methods','أنسب الطرق')], [
  [('Chuck (shoulder)','الكتف'),('Chuck eye, flat iron, blade','عرق الكتف وفلات آيرون'),('Braise, stew; flat iron grill','الطهي البطيء واليخني، والفلات آيرون للشوي')],
  [('Rib','الضلوع'),('Ribeye, rib roast','الريب آي والضلوع'),('Roast, grill','تحمير وشوي')],
  [('Loin','بيت الكلاوي'),('Striploin, tenderloin, T-bone','ستريب لوين وفيليه وتي بون'),('Sear, grill, roast','تشويح وشوي وتحمير')],
  [('Round (hind leg)','الفخذ'),('Topside, silverside, knuckle','وش الفخدة والسمانة'),('Roast slowly, thin slices, mince','تحمير بطيء وشرائح رفيعة وفرم')],
  [('Brisket, shin, short plate','الصدر والموزة والريش'),('Brisket, shank, short ribs','البريسكت والموزة والشورت ريبس'),('Braise, smoke','طهي بطيء وتدخين')]]),
 TABLE([('Lamb / mutton','الضأن'),('Methods','الطرق')], [
  [('Shoulder, neck','الكتف والرقبة'),('Slow roast, stew','تحمير بطيء ويخني')],[('Rack, loin','الريش وبيت الكلاوي'),('Roast, grill','تحمير وشوي')],[('Leg','الفخذ'),('Roast; boneless grill','تحمير، ومخلي للشوي')],[('Shank','الموزة'),('Braise','التسبيك')]]),
 P('Lamb is from a young sheep; mutton is from an older one, with firmer texture and stronger flavour that suits longer cooking.', 'الحمل صغير السن، ولحم الغنم الكبير Mutton أشد قوامًا وأقوى نكهة ويناسب الطهي الأطول.'))

ch('poultry-game', 'Poultry and game', 'الدواجن والطرائد',
 TABLE([('Bird or meat','النوع'),('Character','الخصائص'),('Handling note','ملاحظة')], [
  [('Chicken','دجاج'),('Lean breast, darker legs','صدر قليل الدهن وأوراك أغمق'),('Legs benefit from a higher final temperature for texture','الأوراك تتحسن بحرارة نهائية أعلى')],
  [('Duck','بط'),('Thick skin fat, red breast','جلد دهني وصدر أحمر'),('Score skin, render slowly','شرّط الجلد وذوّب الدهن ببطء')],
  [('Turkey','ديك رومي'),('Large, lean','كبير وقليل الدهن'),('Cook parts separately; allow long chilled thawing','اطهُ الأجزاء منفصلة وذوّبه بالتبريد وقتًا كافيًا')],
  [('Quail','سمان'),('Small, delicate','صغير ورقيق'),('Fast high heat; watch small bones','حرارة عالية سريعة وانتبه للعظام')],
  [('Game (venison, rabbit)','الطرائد (الغزال والأرنب)'),('Very lean, pronounced flavour','قليلة الدهن وقوية النكهة'),('Legal, approved and traceable source only','من مصدر قانوني معتمد قابل للتتبع فقط')]]),
 H('Pork and halal labelling','لحم الخنزير ووسم الحلال'),
 NOTE('<b>NOT HALAL — pork.</b> Pork appears in many international cuisines and is described here for professional knowledge only. It is not permissible in halal kitchens. Label it clearly, segregate storage, equipment and fryer oil, and never serve it unannounced.', '<b>غير حلال — لحم الخنزير.</b> يظهر في مطابخ عالمية كثيرة ويُذكر هنا للمعرفة المهنية فقط، ولا يجوز في المطابخ الحلال. يُعلّم بوضوح ويُفصل تخزينه وأدواته وزيت قليه، ولا يقدم دون إعلان.'),
 TABLE([('Pork product (not halal)','منتج خنزير (غير حلال)'),('Halal alternative','البديل الحلال')], [
  [('Bacon','البيكون'),('Beef or turkey rashers, halal certified','شرائح بقري أو رومي معتمدة')],[('Pork belly','بطن الخنزير'),('Beef short rib or lamb breast','ريش بقري أو صدر ضأن')],[('Lard','دهن الخنزير'),('Tallow, ghee or vegetable shortening','دهن بقري أو سمن أو سمن نباتي')],[('Pork gelatin','جيلاتين الخنزير'),('Certified halal bovine or fish gelatin, or agar','جيلاتين بقري أو سمكي حلال أو أجار')]]),
 P('Wild boar is also not halal. For other game and slaughtered animals, halal status depends on the species and method of slaughter; require certification.', 'الخنزير البري غير حلال أيضًا. وتتوقف حلّية سائر الحيوانات على النوع وطريقة الذبح؛ فاطلب الشهادة.'))

ch('butchery', 'Butchery and portioning', 'الجزارة وتقطيع الحصص',
 OL(('Chill meat at 5°C or below and take out only what you can cut in about 30 minutes.','احفظ اللحم عند 5°م أو أقل وأخرج ما يمكن تقطيعه خلال نحو 30 دقيقة.'),('Use a sharp knife, stable board and cut-resistant glove where required.','استخدم سكينًا حادة ولوحًا ثابتًا وقفازًا مقاومًا للقطع.'),('Follow natural seams; remove silverskin with the blade angled upward.','اتبع الفواصل الطبيعية وأزل الغشاء الفضي بإمالة النصل لأعلى.'),('Portion by weight; group by thickness.','قسّم بالوزن واجمع القطع حسب السمك.'),('Weigh portions, usable trim, bone and fat; record the yield.','زن الحصص والقصاصات والعظم والدهن وسجل العائد.'),('Label and return to the cold room.','ضع الملصق وأعده للتبريد.')))

ch('preparation', 'Aging, marinating, brining and tenderising', 'التعتيق والتتبيل والنقع الملحي والتطرية',
 TABLE([('Technique','التقنية'),('What happens','ما يحدث'),('Professional control','الضبط المهني')], [
  [('Wet aging','التعتيق الرطب'),('Enzymes tenderise in vacuum pack','الإنزيمات تطري داخل التفريغ'),('0–4°C; supplier dates and validated shelf life','0–4°م مع تواريخ المورد وصلاحية متحقق منها')],
  [('Dry aging','التعتيق الجاف'),('Enzymes plus moisture loss concentrate flavour','الإنزيمات وفقد الرطوبة تركز النكهة'),('Dedicated chamber with controlled temperature, humidity and airflow; validated plan. Not in a kitchen fridge','غرفة مخصصة بحرارة ورطوبة وتهوية مضبوطة وخطة متحقق منها، وليس في ثلاجة المطبخ')],
  [('Marinade','التتبيلة'),('Flavours mainly the surface; acid softens the surface','تنكه السطح أساسًا والحمض يلين السطح'),('Always at ≤5°C; discard used marinade or boil before use','دائمًا عند 5°م أو أقل، وتتلف المستعملة أو تغلى')],
  [('Brine','المحلول الملحي'),('Salt improves water holding and seasoning','الملح يحسن الاحتفاظ بالماء والتتبيل'),('About 5% salt by water weight; poultry pieces 1–4 h at ≤5°C','نحو 5% ملح من وزن الماء، وقطع الدواجن 1–4 ساعات عند 5°م أو أقل')],
  [('Dry brine','التمليح الجاف'),('Salt draws moisture that is reabsorbed','الملح يسحب رطوبة تُمتص ثانية'),('About 1–1.5% of meat weight','نحو 1–1.5% من وزن اللحم')],
  [('Mechanical / enzyme','ميكانيكي / إنزيمي'),('Cuts fibres or digests protein','يقطع الألياف أو يهضم البروتين'),('Pierced meat is treated as non-intact: cook as minced','اللحم المثقوب يعامل كغير سليم ويطهى كالمفروم')]]),
 P('Curing with nitrite salts is a separate, regulated process; do not improvise it.', 'التقديد بأملاح النتريت عملية منفصلة خاضعة للتنظيم فلا ترتجلها.'))

ch('science', 'Denaturation, collagen and Maillard reaction', 'تغير البروتين والكولاجين وتفاعل ميلارد',
 UL(('<b>Protein denaturation:</b> myosin begins to set around 50°C; actin denatures around 65–70°C and squeezes out much more juice.','<b>دنترة البروتين:</b> يبدأ الميوسين في التماسك نحو 50°م، ويتغير الأكتين نحو 65–70°م فيعصر عصارة أكثر بكثير.'),('<b>Collagen conversion:</b> slowly becomes gelatin, much faster above about 70°C; tough cuts need hours.','<b>تحول الكولاجين:</b> يتحول ببطء إلى جيلاتين وأسرع كثيرًا فوق نحو 70°م، والقطعيات القاسية تحتاج ساعات.'),('<b>Maillard reaction:</b> amino acids and sugars form brown colour and aroma, rapidly on dry surfaces above about 140°C.','<b>تفاعل ميلارد:</b> تكوّن الأحماض الأمينية والسكريات اللون البني والرائحة بسرعة على الأسطح الجافة فوق نحو 140°م.')),
 NOTE('Searing builds flavour; it does not “seal in” juices.', 'التشويح يبني النكهة ولا «يحبس» العصارة.'))

ch('methods', 'Cooking methods', 'طرق الطهي',
 TABLE([('Method','الطريقة'),('How to execute','التنفيذ'),('Check','الفحص')], [
  [('Roasting','التحمير بالفرن'),('Dry surface, season, rack; 200–220°C to colour or 120–160°C for even cooking','سطح جاف وتتبيل وشبكة؛ 200–220°م للتلوين أو 120–160°م لنضج متساوٍ'),('Probe thickest point','قياس أسمك نقطة')],
  [('Grilling','الشوي'),('Clean hot bars, light oil on food, two heat zones','شبكة نظيفة ساخنة وزيت خفيف ومنطقتا حرارة'),('Colour and core','اللون والقلب')],
  [('Pan-searing','التشويح'),('Heavy pan, dry meat, do not crowd, baste','مقلاة ثقيلة ولحم جاف دون ازدحام مع السقي'),('Deep even crust','قشرة متساوية')],
  [('Braising','التسبيك'),('Sear, add liquid to one third to half, cover, 150–160°C oven','تشويح ثم سائل للثلث أو النصف وتغطية بفرن 150–160°م'),('Fork tender','تطرى بالشوكة')],
  [('Stewing','اليخني'),('Even pieces fully covered, gentle simmer','قطع متساوية مغمورة على نار هادئة'),('Tender, sauce balanced','طراوة وصلصة متوازنة')],
  [('Sous vide','السو فيد'),('Vacuum, precise bath, then sear; validated time–temperature and chill plan','تفريغ وحمام دقيق ثم تشويح، بزمن وحرارة وخطة تبريد متحقق منها'),('Requires HACCP (anaerobic hazards)','يتطلب خطة هاسب (مخاطر لا هوائية)')]]))

ch('doneness', 'Doneness, carryover and resting', 'درجات النضج والحرارة المتبقية والراحة',
 TABLE([('Whole beef / lamb steak preference','تفضيل شرائح البقري والضأن السليمة'),('Typical final core','حرارة القلب النهائية المعتادة')], [
  [('Rare','نادر'),'50–52°C'],[('Medium-rare','متوسط مائل للنيء'),'55–57°C'],[('Medium','متوسط'),'60–63°C'],[('Medium-well','متوسط مائل للنضج'),'65–68°C'],[('Well done','تام النضج'),'70°C +']]),
 NOTE('These are <b>culinary</b> preferences, not safety limits. FDA cooking references: intact meat 63°C for 15 s, minced 68°C for 17 s, poultry 74°C. USDA consumer advice: whole cuts 63°C plus 3 minutes rest, minced 71°C, poultry 74°C. Undercooked service needs legal permission, intact cuts and a consumer advisory. Never serve minced or injected meat pink without a validated process.', 'هذه تفضيلات <b>طهوية</b> وليست حدود سلامة. مرجع FDA: اللحم السليم 63°م لمدة 15 ثانية، والمفروم 68°م لمدة 17 ثانية، والدواجن 74°م. ونصيحة USDA للمستهلك: القطع الكاملة 63°م مع راحة 3 دقائق، والمفروم 71°م، والدواجن 74°م. تقديم غير تام النضج يحتاج سماح القانون وقطعًا سليمة وتنبيهًا للمستهلك. لا تقدم المفروم أو المحقون ورديًا دون عملية متحقق منها.'),
 P('<b>Carryover:</b> the core keeps rising after removal, about 2–3°C for a steak and 5°C or more for a large roast, depending on size and oven heat. <b>Rest</b> small cuts about 5 minutes and roasts 15–30 minutes, then carve.', '<b>الحرارة المتبقية:</b> ترتفع حرارة القلب بعد الإخراج بنحو 2–3°م للشريحة و5°م أو أكثر للقطع الكبيرة حسب الحجم وحرارة الفرن. <b>أرِح</b> القطع الصغيرة نحو 5 دقائق والكبيرة 15–30 دقيقة ثم شرّح.'))

ch('safety-yield', 'Safety, storage, yield and costing', 'السلامة والتخزين والعائد والتكلفة',
 UL(('Receive chilled meat at 5°C or below; reject slime, off odour or damaged packs.','استلم المبرد عند 5°م أو أقل وارفض اللزج أو كريه الرائحة أو تالف العبوة.'),('Store raw meat below ready-to-eat food; poultry lowest.','خزن النيئ أسفل الجاهز والدواجن في الأسفل.'),('Thaw in the refrigerator, never on the bench.','ذوّب في الثلاجة لا على الطاولة.'),('Fresh raw meat in the refrigerator (USDA consumer guidance): minced and poultry 1–2 days, steaks and roasts 3–5 days. In a professional kitchen follow your date-marking plan and never exceed a validated date (see the table below).','النيئ الطازج في الثلاجة (إرشاد USDA للمستهلك): المفروم والدواجن يوم إلى يومين والشرائح والقطع 3–5 أيام. وفي المطبخ المهني اتبع خطة تعليم التواريخ ولا تتجاوز تاريخًا متحققًا منه (انظر الجدول أدناه).'),('Cool cooked meat: cut large joints, FDA Food Code 2026 §3-501.14 benchmark: 57°C to 21°C within 2 h, then to ≤5°C within a total of 6 h from 57°C.','برّد المطهو بتقسيم القطع الكبيرة: وفق FDA Food Code 2026 البند 3-501.14: من 57°م إلى 21°م خلال ساعتين، ثم إلى 5°م أو أقل خلال مدة إجمالية لا تتجاوز 6 ساعات من 57°م.')),
 P('<b>Cooking yield % = cooked weight ÷ raw trimmed weight × 100.</b> Braises often lose 30–45% and roasts 15–30%; test your own. Portion cost = raw trimmed cost per kg ÷ cooking yield × cooked portion (kg). Example: 400 per kg ÷ 0.65 × 0.180 = 110.77.', '<b>عائد الطهي % = الوزن المطهو ÷ الوزن النيئ المشذب × 100.</b> يفقد الطهي البطيء غالبًا 30–45% والتحمير 15–30%، فاختبر معداتك. تكلفة الحصة = تكلفة كجم النيئ المشذب ÷ عائد الطهي × وزن الحصة المطهوة (كجم). مثال: 400 ÷ 0.65 × 0.180 = 110.77.'))

ch('troubleshooting', 'Quality standards and troubleshooting', 'معايير الجودة ومعالجة العيوب',
 P('Judge colour, crust, juiciness, tenderness, seasoning and slicing against a reference photo and a probe record.', 'قيّم اللون والقشرة والعصارة والطراوة والتتبيل والتشريح مقابل صورة مرجعية وسجل المسبار.'),
 TABLE([('Problem','المشكلة'),('Cause','السبب'),('Prevention','الوقاية')], [
  [('Dry','جاف'),('Overcooked; no rest','إفراط في الطهي أو دون راحة'),('Probe early; allow carryover','قس مبكرًا واحسب الحرارة المتبقية')],
  [('Pale, steamed','باهت ومسلوق'),('Wet surface, crowded pan','سطح مبلل ومقلاة مزدحمة'),('Dry meat; batches','جفف وقسم على دفعات')],
  [('Tough braise','طهي بطيء قاسٍ'),('Not cooked long enough','مدة غير كافية'),('Continue gently','أكمل بهدوء')],
  [('Raw at bone','نيء عند العظم'),('Very hot oven, frozen core','فرن شديد أو قلب مجمد'),('Thaw fully; moderate heat','ذوّب تمامًا واعتدل في الحرارة')],
  [('Burnt marinade','تتبيلة محترقة'),('Sugar on high heat','سكر على حرارة عالية'),('Wipe off; glaze late','امسحها وادهن متأخرًا')]]))

CCP_P = ('CCP: probe the thickest part and record the cooking process. Cool under the approved two-stage limits. When reheating cooked TCS food for hot holding, reheat all parts to 74°C for 15 seconds within 2 hours; follow the applicable local code and HACCP plan.','نقطة تحكم: قس أسمك جزء وسجل عملية الطهي. برّد وفق حدود التبريد المعتمدة على مرحلتين. عند إعادة تسخين غذاء مطهو من نوع TCS للحفظ الساخن، أعد تسخين جميع أجزائه إلى 74°م لمدة 15 ثانية خلال ساعتين، مع اتباع القانون المحلي وخطة الهاسب.')
MSTORE = ('Cool rapidly and date-mark: USDA consumer guidance 3–4 days; FDA Food Code allows up to 7 days at ≤5°C for ready-to-eat TCS food (Day 1 = preparation); follow your HACCP plan.','برّد سريعًا وعلّم التاريخ: إرشاد USDA للمستهلك 3–4 أيام؛ ويسمح قانون FDA حتى 7 أيام عند 5°م أو أقل للغذاء الجاهز TCS (اليوم الأول = التحضير)؛ واتبع خطة الهاسب.')
RECIPES = [
 R('MPG-001','Brined Roast Chicken','دجاج محمر منقوع ملحيًا',('Roast','تحمير'),2400,300,30,75,
  [I('Whole chickens (2 × 1.4 kg)','دجاج كامل (2 × 1.4 كجم)',2800),I('Water for brine','ماء للمحلول',3000,'ml'),I('Salt for brine','ملح للمحلول',150),I('Butter, softened','زبدة طرية',100),I('Garlic','ثوم',20),I('Fresh thyme','زعتر',8),I('Lemon','ليمون',150)],
  [('Dissolve salt, chill the brine to 5°C, submerge chickens 2–4 hours refrigerated.','أذب الملح وبرّد المحلول إلى 5°م وانقع الدجاج 2–4 ساعات في الثلاجة.'),('Drain, discard brine, dry well. Do not rinse.','صفِّ وأتلف المحلول وجفف جيدًا دون شطف.'),('Spread herb-garlic butter under the skin; put lemon in the cavity; truss.','ادهن زبدة الأعشاب تحت الجلد وضع الليمون بالداخل واربط.'),('Roast on a rack at 200°C until 74°C at the thigh and breast, about 60–75 minutes.','حمّر على شبكة عند 200°م حتى 74°م في الفخذ والصدر نحو 60–75 دقيقة.'),('Rest 15 minutes; quarter.','أرِح 15 دقيقة ثم قسّم أرباعًا.')],
  ('Oven 200°C; core 74°C','الفرن 200°م؛ القلب 74°م'),('Juicy, tender','طري كثير العصارة'),('Golden crisp skin','جلد ذهبي مقرمش'),('Lemon, herb, garlic','ليمون وأعشاب وثوم'),('Milk','الحليب'),('Stuffing raw cavity; skipping drying.','حشو التجويف وإهمال التجفيف.'),('8 portions of a quarter bird; bone-in weight. The brine strength (5%, 150 g salt in 3 L) and the 2–4 h time are culinary practice and were not checked against an official source: test a small batch for saltiness before menu use. The 74°C core limit is the FDA Food Code §3-401.11(A)(3) figure.','8 حصص ربع دجاجة بوزن العظم. تركيز المحلول (5%، أي 150 جم ملح في 3 لتر) ومدة 2–4 ساعات ممارسة طهوية لم تُراجع على مصدر رسمي: جرّب دفعة صغيرة لدرجة الملوحة قبل اعتمادها في القائمة. وحد القلب 74°م هو رقم قانون FDA البند 3-401.11(A)(3).'),('One quarter with pan juices and seasonal vegetables.','ربع مع عصارة التحمير وخضار موسمية.'),unit='g',ccp=CCP_P,store=MSTORE),
 R('MPG-002','Seared Beef Tenderloin with Pan Jus','فيليه بقري مشوح مع صلصة الجو',('Pan-sear','تشويح'),1600,200,20,30,
  [I('Trimmed tenderloin, 8 portions','فيليه مشذب 8 حصص',1600),I('Neutral oil','زيت محايد',30,'ml'),I('Butter','زبدة',60),I('Shallot','شالوت',80),I('Brown stock (STK-003)','مرق بني',800,'ml'),I('Salt','ملح',18),I('Black pepper','فلفل أسود',4),I('Thyme','زعتر',4)],
  [('Dry and season the steaks.','جفف الشرائح وتبّلها.'),('Sear in hot oil on all sides; add butter and thyme and baste.','شوّح بزيت ساخن من كل الجوانب ثم أضف الزبدة والزعتر واسقِ.'),('Finish in a 180°C oven to the ordered core temperature; rest 5 minutes.','أكمل بفرن 180°م حتى حرارة القلب المطلوبة وأرِح 5 دقائق.'),('Sweat shallot in the pan, add stock, reduce to about 250 ml, strain.','شوّح الشالوت في المقلاة وأضف المرق واختزله إلى نحو 250 مل وصفِّ.')],
  ('Sear high; oven 180°C; core per doneness and law','تشويح عالٍ وفرن 180°م وحرارة القلب حسب الطلب والقانون'),('Tender','طري'),('Deep brown crust','قشرة بنية غامقة'),('Roasted beef, savoury jus','بقري محمر وجو عميق'),('Milk, celery (stock)','الحليب والكرفس'),('Cold core; reducing salted stock.','قلب بارد أو اختزال مرق مملح.'),('Yield is raw portion weight; cooked weight is lower.','العائد هنا وزن نيئ والمطهو أقل.'),('Sliced or whole with 30 ml jus.','مشرحًا أو كاملًا مع 30 مل جو.'),unit='g',ccp=CCP_P,store=MSTORE),
 R('MPG-003','Braised Beef Short Ribs','ريش بقري مطهوة ببطء',('Braise','التسبيك'),1800,180,40,240,
  [I('Bone-in short ribs','ريش بالعظم',3500),I('Onion','بصل',400),I('Carrot','جزر',200),I('Celery','كرفس',200),I('Tomato paste','معجون طماطم',80),I('Brown stock','مرق بني',2000,'ml'),I('Pomegranate molasses','دبس رمان',60,'ml'),I('Salt','ملح',30),I('Oil','زيت',60,'ml')],
  [('Season and sear the ribs in batches.','تبّل الريش وشوّحها على دفعات.'),('Brown vegetables and paste; deglaze with some stock and molasses.','حمّر الخضار والمعجون وذوّب بجزء من المرق والدبس.'),('Return meat, add stock, cover.','أعد اللحم وأضف المرق وغطِّ.'),('Braise at 155°C for 3–4 hours until tender.','اطهُ بفرن 155°م من 3 إلى 4 ساعات حتى الطراوة.'),('Lift meat, strain, degrease and reduce the sauce.','ارفع اللحم وصفِّ الصلصة وأزل الدهن واختزلها.')],
  ('Oven 155°C, covered','فرن 155°م مغطى'),('Yields to a fork','يتفتت بالشوكة'),('Glossy dark','داكن لامع'),('Rich, sweet-sour','غني حلو حامض'),('Celery','الكرفس'),('Boiling instead of gentle braising.','الغليان بدل الطهي الهادئ.'),('Better reheated the next day after safe cooling. Test your yield.','تتحسن بإعادة التسخين في اليوم التالي بعد تبريد آمن. اختبر عائدك.'),('About 180 g meat with 60 ml sauce on purée.','نحو 180 جم لحم مع 60 مل صلصة على هريس.'),unit='g',ccp=CCP_P,store=MSTORE),
 R('MPG-004','Egyptian-style Grilled Kofta','كفتة مشوية على الطريقة المصرية',('Grill','شوي'),1200,150,30,15,
  [I('Beef mince (about 20% fat)','لحم بقري مفروم (دهن نحو 20%)',800),I('Lamb mince','لحم ضأن مفروم',400),I('Onion, grated and squeezed','بصل مبشور ومعصور',150),I('Parsley','بقدونس',60),I('Salt','ملح',20),I('Black pepper','فلفل أسود',4),I('Seven-spice','سبع بهارات',6)],
  [('Keep meat at ≤5°C; mix all until tacky without warming.','احفظ اللحم عند 5°م أو أقل واعجن حتى التماسك دون تسخينه.'),('Rest 30 minutes chilled.','أرِح 30 دقيقة مبردًا.'),('Form on flat skewers with even thickness.','شكّل على أسياخ مسطحة بسمك متساوٍ.'),('Grill over medium-high heat, turning, to 71°C (above the FDA 68°C/17 s reference).','اشوِ على حرارة متوسطة عالية مع التقليب حتى 71°م (أعلى من مرجع FDA 68°م/17ث).')],
  ('Core 71°C','القلب 71°م'),('Juicy, cohesive','متماسكة كثيرة العصارة'),('Even char marks','تحمير متساوٍ'),('Onion, parsley, spice','بصل وبقدونس وبهارات'),('Check spice blend label','راجع ملصق خلطة البهارات'),('Wet onion; warm mix; pink centre.','بصل غير معصور أو عجينة دافئة أو وسط وردي.'),('Cooked yield is lower than raw; record it.','العائد المطهو أقل من النيئ فسجله.'),('150 g raw per portion with tahini (sesame) served separately and declared.','150 جم نيء للحصة مع طحينة (سمسم) منفصلة ومعلنة.'),unit='g',ccp=CCP_P,store=MSTORE),
 R('MPG-005','Crisp-skin Duck Breast with Orange','صدر بط مقرمش بالبرتقال',('Pan-roast','تشويح وفرن'),1440,180,20,30,
  [I('Duck breasts (8)','صدور بط (8)',1600),I('Orange juice','عصير برتقال',300,'ml'),I('Brown chicken stock','مرق دجاج بني',300,'ml'),I('Honey','عسل',40),I('Red wine vinegar (check halal specification)','خل (تحقق من مواصفة الحلال)',20,'ml'),I('Salt','ملح',20),I('Butter','زبدة',30)],
  [('Score skin without cutting meat; salt.','شرّط الجلد دون قطع اللحم وملّح.'),('Start skin-side down in a cold pan; render over medium-low until crisp, 12–15 minutes.','ابدأ والجلد لأسفل في مقلاة باردة وذوّب الدهن على نار هادئة 12–15 دقيقة.'),('Turn, finish in the oven to the required core; rest 8 minutes.','اقلب وأكمل بالفرن حتى حرارة القلب المطلوبة وأرِح 8 دقائق.'),('Reduce juice, stock, honey and vinegar to a light syrup; mount with butter.','اختزل العصير والمرق والعسل والخل وأضف الزبدة.')],
  ('Oven 180°C; core 74°C (poultry reference)','فرن 180°م؛ القلب 74°م (مرجع الدواجن)'),('Crisp skin, tender','جلد مقرمش ولحم طري'),('Mahogany, glossy sauce','بني محمر وصلصة لامعة'),('Rich, citrus','غني حمضي'),('Milk, celery','الحليب والكرفس'),('High heat at start; rubbery skin.','حرارة عالية في البداية وجلد مطاطي.'),('Pink duck is served in many kitchens; do so only where law and a validated process allow.','يقدم البط ورديًا في مطابخ كثيرة، ولا يجوز إلا حيث يسمح القانون وعملية متحقق منها.'),('Sliced across, 30 ml sauce.','شرائح عرضية مع 30 مل صلصة.'),unit='g',ccp=CCP_P,store=MSTORE),
]
import content_meat_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]

_OLD_QUIZ = [
 (('Which cut suits braising best?','أي قطعية أنسب للطهي البطيء؟'),[('Tenderloin','الفيليه'),('Shin','الموزة'),('Ribeye','الريب آي')],1,('Rich in collagen.','غنية بالكولاجين.')),
 (('Searing mainly:','التشويح أساسًا:'),[('Seals juices','يحبس العصارة'),('Builds colour and flavour','يبني اللون والنكهة'),('Makes meat safe inside','يجعل الداخل آمنًا')],1,('Maillard reaction.','تفاعل ميلارد.')),
 (('FDA reference for minced meat?','مرجع FDA للحم المفروم؟'),[('55°C','55°م'),('63°C / 15 s','63°م / 15ث'),('68°C / 17 s','68°م / 17ث')],2,('USDA consumer advice is 71°C.','ونصيحة USDA للمستهلك 71°م.')),
 (('Carryover cooking is:','الحرارة المتبقية هي:'),[('Core rising after removal','ارتفاع حرارة القلب بعد الإخراج'),('Reheating leftovers','إعادة تسخين البواقي'),('Searing twice','التشويح مرتين')],0,('Remove slightly early.','أخرج قبل الهدف بقليل.')),
 (('Used raw marinade should be:','التتبيلة النيئة المستعملة:'),[('Served as sauce','تقدم صلصة'),('Discarded or boiled','تتلف أو تغلى'),('Reused tomorrow','تستخدم غدًا')],1,('It carries raw-meat bacteria.','تحمل بكتيريا اللحم النيئ.')),
]
_DISTRACTOR = [('Striploin','السترلوين'),('Tenderises the centre','يطري المركز'),('74°C / 1 s','74°م / ثانية'),('Resting in the fridge','الراحة في الثلاجة'),('Brushed on cooked meat unboiled','تدهن على المطهو دون غلي')]
_PATTERN = [1, 3, 0, 2, 2, 0, 3, 1, 3, 1, 2, 0, 0, 2]

def _build_quiz():
    base = []
    for (q, opts, ans, why), d in zip(_OLD_QUIZ, _DISTRACTOR):
        base.append((q, opts[ans], [o for i, o in enumerate(opts) if i != ans] + [d], why))
    base += list(X.EXTRA_QUIZ)
    out = []
    for n, (q, correct, others, why) in enumerate(base):
        pos = _PATTERN[n]
        out.append((q, others[:pos] + [correct] + others[pos:], pos, why))
    return out

QUIZ = _build_quiz()
assert len(QUIZ) == 14 and all(len(o) == 4 for _, o, _, _ in QUIZ)

CHECKLIST = [('Identifies cuts and matches them to methods','يميز القطعيات ويختار طريقتها'),('Performs a butcher test and records yield','ينفذ اختبار جزارة ويسجل العائد'),('Probes and records correctly','يقيس بالمسبار ويسجل'),('Produces an even sear and rests the meat','ينتج تشويحًا متساويًا ويريح اللحم'),('Segregates non-halal items and labels them','يفصل غير الحلال ويعلمه')]
REFS = [('U.S. FDA. <i>Food Code 2026</i>, §§3-401.11, 3-501.14, 3-502.12.','https://www.fda.gov/media/194741/download?attachment'),('USDA FSIS. <i>Safe Minimum Internal Temperature Chart</i>.','https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/safe-temperature-chart'),('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1')]
REFS += X.EXTRA_REFS
