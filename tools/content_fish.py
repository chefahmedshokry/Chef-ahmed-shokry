from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('classification', 'Classification of fish and seafood', 'تصنيف الأسماك والمأكولات البحرية',
 TABLE([('Group','المجموعة'),('Features','السمات'),('Examples','أمثلة')], [
  [('Round white fish','أسماك مستديرة بيضاء'),('Two fillets; lean','فيليهان وقليلة الدهن'),('Sea bass, sea bream, grouper, cod','القاروص والدنيس والوقار والقد')],
  [('Flat white fish','أسماك مفلطحة'),('Four fillets; both eyes on one side','أربعة فيليهات والعينان في جانب'),('Sole, turbot, plaice','موسى والتربوت والبلايس')],
  [('Oily fish','أسماك دهنية'),('Fat through the flesh; rich; spoils faster','دهن موزع في اللحم وأسرع تلفًا'),('Salmon, mackerel, sardine, tuna','السلمون والماكريل والسردين والتونة')],
  [('Freshwater','مياه عذبة'),('Flavour depends on water quality','النكهة حسب جودة الماء'),('Nile tilapia, catfish, trout','البلطي والقرموط والسلمون المرقط')],
  [('Crustaceans','القشريات'),('Jointed shell','صدفة مفصلية'),('Shrimp, lobster, crab','الجمبري والاستاكوزا والكابوريا')],
  [('Bivalve molluscs','الرخويات ذات المصراعين'),('Filter feeders; higher risk raw','تتغذى بالترشيح وخطرها أعلى نيئة'),('Mussels, clams, oysters','بلح البحر والجندوفلي والمحار')],
  [('Cephalopods','رأسقدميات'),('Muscular; no outer shell','عضلية دون صدفة خارجية'),('Squid, cuttlefish, octopus','السبيط والسيبيا والأخطبوط')]]),
 P('Local names vary; record the scientific name on the specification for traceability. Religious rulings on some seafood differ between schools; follow your operation’s halal policy.', 'تختلف الأسماء المحلية، فسجل الاسم العلمي في المواصفة للتتبع. وتختلف الأحكام الفقهية في بعض المأكولات البحرية بين المذاهب، فاتبع سياسة الحلال بالمنشأة.'))

ch('freshness', 'Identification and freshness assessment', 'التعرف وتقييم الطزاجة',
 TABLE([('Check','الفحص'),('Accept','اقبل'),('Reject','ارفض')], [
  [('Smell','الرائحة'),('Clean, sea or cucumber-like','نظيفة كرائحة البحر'),('Sour, ammonia, strong “fishy”','حامضة أو أمونيا أو زفارة شديدة')],
  [('Eyes','العينان'),('Bright, full','لامعة ممتلئة'),('Cloudy, sunken','عكرة غائرة')],
  [('Gills','الخياشيم'),('Red to pink, moist','حمراء وردية رطبة'),('Brown, grey, slimy','بنية أو رمادية لزجة')],
  [('Flesh','اللحم'),('Firm, springs back','متماسك يرتد'),('Soft, gaping','طري متشقق')],
  [('Skin and scales','الجلد والقشور'),('Shiny, scales tight','لامع وقشور ملتصقة'),('Dull, loose','باهت وقشور متساقطة')],
  [('Live bivalves','المحار الحي'),('Closed or closing when tapped','مغلقة أو تنغلق عند الطرق'),('Broken or stays open','مكسورة أو تظل مفتوحة')],
  [('Shrimp','الجمبري'),('Firm, shells intact','متماسك وقشرته سليمة'),('Black spotting with softness, ammonia','اسوداد مع ليونة أو رائحة أمونيا')]]),
 NOTE('Appearance cannot detect histamine, many toxins or parasites reliably. Approved suppliers and temperature history matter as much as the look.', 'الشكل لا يكشف الهيستامين وكثيرًا من السموم أو الطفيليات بصورة موثوقة. المورد المعتمد وسجل الحرارة لا يقلان أهمية عن المظهر.'))

ch('storage', 'Receiving and storage', 'الاستلام والتخزين',
 OL(('Fresh fish arrives in ice, 5°C or below; aim near 0°C.','يصل السمك الطازج على ثلج عند 5°م أو أقل ويفضل قرب 0°م.'),('Store on drained ice in a perforated pan; renew ice; keep flesh out of meltwater.','خزنه على ثلج في وعاء مثقب وجدد الثلج ولا تغمر اللحم في ماء الذوبان.'),('Use whole fish and fillets ideally the same day, normally within 1–2 days.','استخدم السمك والفيليه في اليوم نفسه ويفضل خلال يوم إلى يومين.'),('Keep live bivalves cold, damp and breathing, not sealed or in fresh water; retain supplier tags (FDA: 90 days).','احفظ المحار الحي باردًا رطبًا يتنفس دون إحكام أو ماء عذب، واحتفظ ببطاقات المورد (FDA: 90 يومًا).'),('Frozen: −18°C or below; thaw in the refrigerator. Open vacuum-packed frozen fish before thawing.','المجمد عند −18°م أو أقل ويذوب في الثلاجة. افتح المفرغ قبل الإذابة.')))

ch('filleting', 'Filleting, skinning, pin bones and portioning', 'التخلية وإزالة الجلد والأشواك وتقسيم الحصص',
 H('Round fish','السمك المستدير'),
 OL(('Scale in a bag or under controlled spray; gut; rinse cold; dry.','أزل القشور داخل كيس أو برذاذ محكوم ونظف الأحشاء واشطف باردًا وجفف.'),('Cut behind the head and pectoral fin to the backbone.','اقطع خلف الرأس والزعنفة حتى العمود.'),('Slice along the back from head to tail, riding the bones with a flexible knife.','اقطع على طول الظهر من الرأس للذيل ملامسًا العظم بسكين مرنة.'),('Release over the ribs; repeat on the other side.','افصل فوق الضلوع وكرر على الجانب الآخر.'),('Trim ribs; pull pin bones towards the head end with tweezers.','شذب الضلوع واسحب الأشواك باتجاه الرأس بالملقط.'),('To skin, grip the tail, angle the blade slightly down and pull the skin while sawing.','لإزالة الجلد أمسك الذيل وأمل النصل قليلًا لأسفل واسحب الجلد مع حركة نشر.')),
 P('<b>Flat fish:</b> cut down the lateral line and lift two fillets from each side. Portion for even thickness: fold thin tails under. Return fish to ice between steps.', '<b>السمك المفلطح:</b> اقطع على الخط الجانبي وارفع فيليهين من كل جانب. وزع لسمك متساوٍ واطوِ الأطراف الرفيعة، وأعد السمك للثلج بين المراحل.'))

ch('methods', 'Cooking methods', 'طرق الطهي',
 TABLE([('Method','الطريقة'),('Execution','التنفيذ'),('Suits','يناسب')], [
  [('Poaching','السلق الهادئ'),('Court-bouillon at 70–85°C','كور بويون عند 70–85°م'),('Salmon, white fish','السلمون والأبيض')],
  [('Steaming','البخار'),('Even thickness, covered, short','سمك متساوٍ ومغطى ووقت قصير'),('Sole, sea bass','موسى والقاروص')],
  [('Grilling','الشوي'),('Very clean oiled hot grill; turn once','شواية نظيفة ساخنة مدهونة وقلب مرة'),('Whole fish, firm and oily fish','السمك الكامل والمتماسك والدهني')],
  [('Pan-frying','القلي بالمقلاة'),('Dry skin, hot pan, press briefly, finish gently','جلد جاف ومقلاة ساخنة وضغط قصير ثم إنهاء بهدوء'),('Fillets','الفيليه')],
  [('Deep-frying','القلي العميق'),('170–180°C; small batches; drain','170–180°م على دفعات صغيرة مع التصفية'),('Squid, white fish, shrimp','السبيط والأبيض والجمبري')],
  [('Baking','الخبز بالفرن'),('180–200°C, often with sauce or parcel','180–200°م غالبًا بصلصة أو في ورق'),('Whole fish, sayadeya','السمك الكامل والصيادية')],
  [('Sous vide','السو فيد'),('Validated time–temperature only; fish at low temperatures needs parasite control and HACCP','بزمن وحرارة متحقق منها فقط، والحرارة المنخفضة تتطلب ضبط الطفيليات والهاسب'),('Salmon, octopus','السلمون والأخطبوط')]]),
 P('<b>Doneness:</b> flesh turns opaque and flakes. FDA cooking reference 63°C for 15 s. As a rule of thumb, the traditional “10 minutes per 2.5 cm of thickness” guide (about 8–10 minutes in moderate-high dry heat) helps plan the pass; it is not a regulatory limit, so always confirm with a probe.', '<b>النضج:</b> يصبح اللحم معتمًا وينفصل طبقات. مرجع FDA هو 63°م لمدة 15 ثانية. وقاعدة تقريبية تقليدية «10 دقائق لكل 2.5 سم سمك» (نحو 8–10 دقائق بحرارة جافة متوسطة عالية) تساعد في تخطيط الخدمة؛ وهي ليست حدًا تنظيميًا فأكّد دائمًا بالمسبار.'))

ch('safety', 'Seafood safety and raw preparations', 'سلامة المأكولات البحرية والتحضيرات النيئة',
 TABLE([('Hazard','الخطر'),('Where','أين'),('Control','الضابط')], [
  [('Histamine (scombrotoxin)','الهيستامين'),('Tuna, mackerel, sardine and related species','التونة والماكريل والسردين وأشباهها'),('Ice from catch onward; cooking and freezing do not destroy it','التثليج منذ الصيد؛ الطهي والتجميد لا يزيلانه')],
  [('Parasites','الطفيليات'),('Wild fish served raw or lightly cured','السمك البري النيئ أو المملح خفيفًا'),('FDA freezing: −20°C for 7 days, or listed −35°C options','تجميد FDA: −20°م لمدة 7 أيام أو خيارات −35°م')],
  [('<i>Vibrio</i>, norovirus','<i>Vibrio</i> والنوروفيروس'),('Raw bivalves','المحار النيئ'),('Approved harvest source; cook; advise high-risk guests','مصدر حصاد معتمد والطهي وتنبيه الفئات الحساسة')],
  [('Marine biotoxins, ciguatera','السموم البحرية وسيجواتيرا'),('Shellfish, some reef fish','المحار وبعض أسماك الشعاب'),('Source control; cooking does not remove them','ضبط المصدر؛ الطهي لا يزيلها')]]),
 NOTE('Lemon juice or a ceviche marinade changes texture but does <b>not</b> make raw fish safe. Egyptian fesikh and similar salted fish carry a serious botulism risk when poorly processed: use only licensed, approved producers.', 'عصير الليمون أو تتبيلة السيفيتشي تغير القوام لكنها <b>لا</b> تجعل السمك النيئ آمنًا. والفسيخ وما شابهه يحمل خطر تسمم بوتيوليني شديدًا عند سوء التصنيع، فلا تستخدم إلا منتجًا مرخصًا معتمدًا.'))

ch('allergens', 'Allergens and cross-contamination', 'مسببات الحساسية والتلوث المتبادل',
 UL(('Fish, crustaceans and molluscs are separate allergen groups in some laws; declare each.','الأسماك والقشريات والرخويات مجموعات حساسية منفصلة في بعض القوانين، فأعلن كلًا منها.'),('Do not fry chips or other food in oil used for seafood if serving allergic guests.','لا تقلِ البطاطس وغيرها في زيت المأكولات البحرية عند خدمة ضيف حساس.'),('Watch hidden sources: fumet, fish sauce, shrimp paste, dressings.','انتبه للمصادر الخفية: الفوميه وصلصة السمك ومعجون الجمبري والتتبيلات.'),('Use separate boards and knives; clean and sanitize between species and before ready-to-eat work.','استخدم ألواحًا وسكاكين منفصلة ونظف وطهر بين الأنواع وقبل العمل على الجاهز.')))

ch('yield', 'Yield, cost control and quality troubleshooting', 'العائد وضبط التكلفة ومعالجة العيوب',
 TABLE([('Product','المنتج'),('Typical edible yield from whole','العائد الصالح المعتاد من الكامل')], [
  [('Round fish, skinless fillet','سمك مستدير فيليه دون جلد'),'35–50%'],[('Flat fish fillet','فيليه سمك مفلطح'),'35–45%'],[('Salmon fillet','فيليه سلمون'),'55–65%'],[('Shrimp, head-on to peeled','جمبري برأس إلى مقشر'),'45–60%'],[('Squid, cleaned','سبيط منظف'),'60–75%']]),
 P('Ranges vary with species, size and skill: test yours. EP cost = price per kg ÷ yield. Example: 240 ÷ 0.42 = 571.43 per kg of fillet, before crediting bones used for fumet.', 'تتغير النطاقات حسب النوع والحجم والمهارة فاختبر. تكلفة الصالح = سعر الكيلو ÷ العائد. مثال: 240 ÷ 0.42 = 571.43 لكيلو الفيليه قبل خصم العظام المستخدمة للفوميه.'),
 TABLE([('Problem','المشكلة'),('Cause','السبب'),('Prevention','الوقاية')], [
  [('Sticks and breaks','يلتصق ويتفتت'),('Cool pan, moved too soon','مقلاة غير ساخنة أو تحريك مبكر'),('Heat, dry, wait for release','سخّن وجفف وانتظر الانفصال')],[('Dry','جاف'),('Overcooked','إفراط في الطهي'),('Remove at temperature; serve at once','ارفع عند الحرارة وقدم فورًا')],[('White protein on salmon','بروتين أبيض على السلمون'),('Heat too high','حرارة عالية'),('Lower heat','خفض الحرارة')],[('Rubbery squid','سبيط مطاطي'),('Between quick and slow cooking','بين الطهي السريع والبطيء'),('Seconds to 2 minutes, or braise long','ثوانٍ إلى دقيقتين أو طهي طويل')],[('Curled fillet','فيليه ملتوٍ'),('Skin contracts','انكماش الجلد'),('Score lightly; press at start','شرط خفيف وضغط في البداية')]]))

CCP_F = ('CCP: core 63°C for 15 s or your legal limit; record. Chill raw fish on ice.','نقطة حرجة: القلب 63°م لمدة 15 ثانية أو الحد القانوني مع التسجيل، وتثليج السمك النيئ.')
FSTORE = ('Best served promptly. If retained, cool rapidly and refrigerate at ≤5°C under the operation-approved date-marking plan; this recipe does not establish a shelf life.','يفضل تقديمه سريعًا. إذا احتفظ به، يبرد سريعًا ويحفظ عند 5°م أو أقل وفق خطة التأريخ المعتمدة للمنشأة؛ ولا تحدد هذه الوصفة مدة صلاحية.')
RECIPES = [
 R('FSH-001','Crisp-skin Sea Bass with Lemon Butter','قاروص بجلد مقرمش مع زبدة الليمون',('Pan-fry','قلي بالمقلاة'),1280,160,20,12,
  [I('Sea bass fillets, skin on (8)','فيليه قاروص بالجلد (8)',1280),I('Oil','زيت',40,'ml'),I('Butter, cold','زبدة باردة',120),I('Lemon juice','عصير ليمون',60,'ml'),I('Water','ماء',30,'ml'),I('Parsley','بقدونس',15),I('Salt','ملح',12)],
  [('Dry skin well, score lightly, salt just before cooking.','جفف الجلد وشرطه خفيفًا وملّحه قبل الطهي مباشرة.'),('Lay skin down in hot oil; press 20 seconds; cook mostly on the skin.','ضع الجلد لأسفل في زيت ساخن واضغط 20 ثانية واطهُ معظم الوقت على الجلد.'),('Turn and finish briefly to 63°C.','اقلب وأكمل لحظات حتى 63°م.'),('Reduce water and lemon slightly; whisk in cold butter off the heat; add parsley.','سخن الماء والليمون ثم اخفق الزبدة الباردة بعيدًا عن النار وأضف البقدونس.')],
  ('Medium-high pan; core 63°C','مقلاة متوسطة عالية؛ القلب 63°م'),('Moist flakes, crisp skin','لحم رطب وجلد مقرمش'),('Golden skin, glossy sauce','جلد ذهبي وصلصة لامعة'),('Clean, lemony','نظيف ليموني'),('Fish, milk','السمك والحليب'),('Wet skin; overheating the butter sauce.','جلد مبلل أو تسخين الصلصة بشدة.'),('Weights are raw.','الأوزان نيئة.'),('Skin side up with 25 ml sauce.','الجلد لأعلى مع 25 مل صلصة.'),unit='g',ccp=CCP_F,store=FSTORE),
 R('FSH-002','Gently Poached Salmon','سلمون مسلوق برفق',('Poach','سلق هادئ'),1280,160,20,15,
  [I('Salmon portions (8)','حصص سلمون (8)',1280),I('Water','ماء',2000,'ml'),I('Onion','بصل',150),I('Carrot','جزر',100),I('Celery','كرفس',100),I('Lemon juice','عصير ليمون',80,'ml'),I('Salt','ملح',24),I('Dill and parsley stems','سيقان شبت وبقدونس',30),I('Peppercorns','فلفل حب',4)],
  [('Simmer liquid with vegetables 20 minutes; add lemon and herbs.','اطهُ السائل مع الخضار 20 دقيقة ثم أضف الليمون والأعشاب.'),('Cool to about 80°C.','اتركه حتى نحو 80°م.'),('Submerge salmon; hold 70–85°C until 63°C core, about 8–12 minutes.','اغمر السلمون واحفظ 70–85°م حتى قلب 63°م نحو 8–12 دقيقة.'),('Lift, drain, remove skin.','ارفعه وصفِّ وأزل الجلد.')],
  ('Liquid 70–85°C; core 63°C','السائل 70–85°م؛ القلب 63°م'),('Silky, moist','حريري رطب'),('Even coral','مرجاني متجانس'),('Delicate, herbal','رقيق عشبي'),('Fish, celery','السمك والكرفس'),('Boiling the liquid.','غليان السائل.'),('For cold service chill rapidly and keep at ≤5°C.','للتقديم باردًا برده سريعًا واحفظه عند 5°م أو أقل.'),('With dill yoghurt (milk) or herb oil.','مع زبادي بالشبت (حليب) أو زيت أعشاب.'),unit='g',ccp=CCP_F,store=FSTORE),
 R('FSH-003','Egyptian Sayadeya','صيادية السمك',('Bake','فرن'),3200,400,40,60,
  [I('Firm white fish pieces','قطع سمك أبيض متماسك',1600),I('Rice','أرز',800,'g','Rinsed','مغسول'),I('Onion','بصل',600,'g','Sliced','شرائح'),I('Fish fumet or water','فوميه أو ماء',1200,'ml'),I('Tomato paste','معجون طماطم',40),I('Oil','زيت',120,'ml'),I('Cumin','كمون',10),I('Ground coriander','كزبرة مطحونة',6),I('Salt','ملح',24),I('Lemon juice','عصير ليمون',60,'ml')],
  [('Marinate fish with lemon, cumin and half the salt 20 minutes chilled.','تبّل السمك بالليمون والكمون ونصف الملح 20 دقيقة مبردًا.'),('Brown onions deeply in oil; reserve some for garnish.','حمّر البصل جيدًا واحتفظ ببعضه للزينة.'),('Add paste, coriander, fumet and remaining salt; bring to the boil.','أضف المعجون والكزبرة والفوميه وباقي الملح حتى الغليان.'),('Add rice; cover and cook gently 15 minutes.','أضف الأرز وغطه واطهُ بهدوء 15 دقيقة.'),('Sear fish; set on the rice; bake covered at 180°C until fish reaches 63°C and rice is tender.','شوح السمك وضعه فوق الأرز واخبزه مغطى عند 180°م حتى 63°م وينضج الأرز.')],
  ('Oven 180°C; core 63°C','فرن 180°م؛ القلب 63°م'),('Separate tender grains','حبات منفصلة طرية'),('Deep golden brown rice','أرز بني ذهبي'),('Sweet onion, cumin, sea','حلاوة البصل والكمون ونكهة البحر'),('Fish; celery if fumet','السمك، والكرفس عند استخدام الفوميه'),('Burnt onion; overbaked fish.','بصل محترق وسمك مفرط.'),('Rice absorption varies; adjust liquid by test. Cooked rice must not sit warm.','تشرب الأرز يختلف فاضبط السائل بالتجربة ولا تترك الأرز دافئًا.'),('Rice, fish, fried onion, tahini served separately (sesame).','أرز وسمك وبصل محمر وطحينة منفصلة (سمسم).'),unit='g',ccp=CCP_F,store=FSTORE),
 R('FSH-004','Fried Calamari','كاليماري مقلي',('Deep-fry','قلي عميق'),800,100,25,10,
  [I('Cleaned squid rings','حلقات سبيط منظفة',800),I('Flour','دقيق',150),I('Cornstarch','نشا',75),I('Paprika','بابريكا',6),I('Salt','ملح',10),I('Lemon','ليمون',200)],
  [('Dry squid thoroughly.','جفف السبيط جيدًا.'),('Toss in seasoned flour-starch just before frying; shake off.','غلفه بخليط الدقيق والنشا قبل القلي مباشرة وانفض الزائد.'),('Fry small batches at 180°C for 60–90 seconds.','اقلِ على دفعات عند 180°م لمدة 60–90 ثانية.'),('Drain, salt, serve at once.','صفِّ وملّح وقدم فورًا.')],
  ('Oil 180°C','الزيت 180°م'),('Tender, crisp','طري مقرمش'),('Light gold','ذهبي فاتح'),('Sea sweetness, lemon','حلاوة البحر والليمون'),('Molluscs, gluten','الرخويات والجلوتين'),('Overfilling the fryer; holding under cover.','ملء المقلاة أو الحفظ تحت غطاء.'),('Fryer spitting: dry well, use a basket, keep water away.','تطاير الزيت: جفف جيدًا واستخدم السلة وأبعد الماء.'),('100 g raw portion with lemon.','حصة 100 جم نيء مع ليمون.'),unit='g',ccp=('Cook until opaque throughout, with the core at 63°C for 15 s (FDA Food Code §3-401.11(A)(1)); check oil temperature and record it.','اطهُ حتى تمام العتمة مع بلوغ القلب 63°م لمدة 15 ثانية (قانون FDA البند 3-401.11(A)(1))؛ وافحص حرارة الزيت وسجّلها.'),store=FSTORE),
 R('FSH-005','Steamed Mussels with Herbs (alcohol-free)','بلح البحر بالأعشاب دون كحول',('Steam','بخار'),2000,500,25,10,
  [I('Live mussels in shell','بلح بحر حي بصدفه',2000),I('Onion or shallot','بصل أو شالوت',120),I('Garlic','ثوم',15),I('Butter','زبدة',50),I('Fish fumet','فوميه السمك',200,'ml'),I('Lemon juice','عصير ليمون',40,'ml'),I('Parsley','بقدونس',30)],
  [('Discard broken or open mussels that do not close; scrub and debeard just before cooking.','أتلف المكسور أو المفتوح الذي لا ينغلق، ونظف وانزع اللحية قبل الطهي مباشرة.'),('Sweat onion and garlic in butter.','شوح البصل والثوم في الزبدة.'),('Add fumet and lemon; bring to a strong boil.','أضف الفوميه والليمون حتى غليان قوي.'),('Add mussels, cover, steam 3–5 minutes until open and fully cooked.','أضف البلح وغطه 3–5 دقائق حتى ينفتح وينضج تمامًا.'),('Discard any that stay closed; add parsley.','أتلف ما بقي مغلقًا وأضف البقدونس.')],
  ('Full boil with steam','غليان كامل ببخار'),('Plump, tender','ممتلئ طري'),('Open shells, bright herbs','أصداف مفتوحة وأعشاب زاهية'),('Briny, fresh','مالح منعش'),('Molluscs, fish, milk','الرخويات والسمك والحليب'),('Overloading the pot; overcooking.','تكديس القدر والإفراط.'),('Mussels are salty: taste before adding salt.','البلح مالح فتذوق قبل الملح.'),('500 g in shell per main portion.','500 جم بالصدف للحصة الرئيسية.'),unit='g',ccp=('Approved live source with tag; cook immediately.','مصدر حي معتمد ببطاقة؛ يطهى فورًا.'),store=('Do not hold; serve immediately.','لا يحفظ؛ يقدم فورًا.')),
]
import content_fish_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]

_OLD_QUIZ = [
 (('A flat fish yields how many fillets?','كم فيليه يعطي السمك المفلطح؟'),[('2','2'),('4','4'),('6','6')],1,('Two per side.','اثنان لكل جانب.')),
 (('Can cooking destroy histamine?','هل يقضي الطهي على الهيستامين؟'),[('Yes','نعم'),('No','لا'),('Only frying','القلي فقط')],1,('Control temperature from catch.','التحكم بالتبريد منذ الصيد.')),
 (('A live mussel that stays open when tapped should be:','بلح بحر مفتوح لا ينغلق عند الطرق:'),[('Cooked first','يطهى أولًا'),('Discarded','يتلف'),('Frozen','يجمد')],1,('It is likely dead.','غالبًا ميت.')),
 (('Lemon juice on raw fish:','الليمون على السمك النيئ:'),[('Kills all parasites','يقتل كل الطفيليات'),('Does not make it safe','لا يجعله آمنًا'),('Replaces freezing','يغني عن التجميد')],1,('Only texture changes.','يغير القوام فقط.')),
 (('Fresh gills should be:','الخياشيم الطازجة:'),[('Brown and slimy','بنية لزجة'),('Red to pink and moist','حمراء وردية رطبة'),('Grey','رمادية')],1,('One sign among several.','علامة ضمن عدة علامات.')),
]
_DISTRACTOR = [('8','8'),('Only baking','الخبز فقط'),('Rinsed and served','يشطف ويقدم'),('Cooks it safely','يطهوه بأمان'),('Dry and white','جافة بيضاء')]
_PATTERN = [3, 0, 2, 1, 1, 3, 0, 2, 3, 0, 2, 1, 1, 0]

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

CHECKLIST = [('Assesses freshness and rejects correctly','يقيم الطزاجة ويرفض الصحيح'),('Fillets, skins and pin-bones with good yield','يخلي وينزع الجلد والأشواك بعائد جيد'),('Ices and labels seafood','يثلج البحريات ويعلمها'),('Cooks fish to target without breaking it','يطهو السمك للهدف دون تفتيت'),('Prevents allergen cross-contact','يمنع انتقال مسببات الحساسية')]
REFS = [('U.S. FDA. <i>Fish and Fishery Products Hazards and Controls Guidance</i>.','https://www.fda.gov/food/seafood-guidance-documents-regulatory-information/fish-and-fishery-products-hazards-and-controls'),('U.S. FDA. <i>Food Code 2026</i>, §§3-401.11, 3-402.11.','https://www.fda.gov/media/194741/download?attachment'),('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1')]
REFS += X.EXTRA_REFS
