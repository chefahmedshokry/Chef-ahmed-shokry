from lib import t, P, H, UL, OL, NOTE, TABLE

CHAPTERS = []
def ch(slug, en, ar, *blocks):
    CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('definitions', 'Definitions and classification', 'التعريفات والتصنيف',
 P('A <b>stock</b> is a flavoured liquid made by simmering bones or shells with vegetables and aromatics in water. It is a foundation, so it is normally left unsalted. A <b>broth</b> is made mainly from meat, poultry or vegetables, is seasoned, and can be served as it is. Usage differs between kitchens and countries, so define the terms in your recipe file.',
   '<b>المرق الأساسي Stock</b> سائل منكّه ينتج من طهي العظام أو القشور مع الخضراوات والعطريات في الماء على نار هادئة. وهو أساس لتحضيرات أخرى لذلك يُترك غالبًا دون ملح. أما <b>المرقة Broth</b> فتُحضّر أساسًا من اللحم أو الدواجن أو الخضراوات، وتُتبّل ويمكن تقديمها كما هي. يختلف الاستخدام بين المطابخ والبلدان، فحدد المصطلحات في ملف الوصفات.'),
 TABLE([('Term','المصطلح'),('Meaning','المعنى'),('Typical use','الاستخدام')], [
  [('White stock','مرق أبيض'),('Bones not roasted; pale and clean','عظام غير محمرة؛ فاتح ونقي'),('Velouté, soups, poaching','الفيلوتيه والشوربات والسلق')],
  [('Brown stock','مرق بني'),('Bones and vegetables browned first','تُحمّر العظام والخضراوات أولًا'),('Brown sauces, jus, braising','الصلصات البنية والجو والطهي البطيء')],
  [('Fumet','فوميه'),('Short-cooked, aromatic fish stock','مرق سمك عطري قصير الطهي'),('Fish sauces and poaching','صلصات السمك وسلقه')],
  [('Court-bouillon','كور بويون'),('Acidulated aromatic poaching liquid, no bones required','سائل سلق عطري محمّض دون عظام'),('Fish and shellfish','الأسماك والمأكولات البحرية')],
  [('Remouillage','ريمويّاج (استخلاص ثانٍ)'),('Second, weaker extraction of used bones','استخلاص ثانٍ أخف من العظام المستخدمة'),('Starting liquid for the next stock','سائل بداية للمرق التالي')],
  [('Glace','جلاس'),('Stock reduced to a syrupy concentrate','مرق مختزل إلى مركّز كثيف'),('Finishing sauces','إنهاء الصلصات')],
  [('Consommé','كونسوميه'),('Stock or broth fortified and clarified','مرق مدعّم النكهة ومروّق'),('Clear soup','شوربة صافية')],
 ]),
 NOTE('<b>Practical application:</b> Before production, write on the prep sheet which liquid is required, for which dishes, how many litres, and by when. “Make stock” is not a production instruction.',
      '<b>التطبيق العملي:</b> قبل الإنتاج اكتب في ورقة التحضير نوع السائل المطلوب والأطباق التي سيخدمها وعدد اللترات والموعد. عبارة «اعمل مرق» ليست تعليمة إنتاج.'))

ch('ingredients', 'Ingredient functionality', 'وظائف المكونات',
 TABLE([('Ingredient','المكوّن'),('What it contributes','ما يقدمه'),('Control point','نقطة التحكم')], [
  [('Bones with joints, feet, wing tips','عظام المفاصل والأرجل وأطراف الأجنحة'),('Collagen, which becomes gelatin and gives body','الكولاجين الذي يتحول إلى جيلاتين ويمنح القوام'),('Fresh smell; kept at 5°C or below; no spoiled trim','رائحة طازجة؛ تحفظ عند 5°م أو أقل؛ دون قصاصات تالفة')],
  [('Meat and trim','اللحم والقصاصات'),('Savoury taste and aroma, little body','الطعم والرائحة المالحة العميقة وقوام محدود'),('Trim excess fat and bloody parts','أزل الدهن الزائد والأجزاء الدموية')],
  [('Cold water','الماء البارد'),('Extraction medium; gradual heating lets proteins gather as scum','وسط الاستخلاص؛ التسخين التدريجي يساعد البروتينات على التجمع كرغوة'),('About 2 parts water to 1 part bones by weight as a start','نحو جزأين ماء لكل جزء عظام بالوزن كنقطة بداية')],
  [('Mirepoix','الميربوا'),('Sweetness and aroma. Common ratio: 50% onion, 25% carrot, 25% celery','الحلاوة والرائحة. النسبة الشائعة: 50% بصل، 25% جزر، 25% كرفس'),('About 10% of bone weight; cut size matches cooking time','نحو 10% من وزن العظام؛ حجم القطع يناسب مدة الطهي')],
  [('White mirepoix','ميربوا أبيض'),('Onion, leek, celery, parsnip or mushroom; no carrot colour','بصل وكراث وكرفس وجزر أبيض أو فطر دون لون الجزر'),('For very pale stocks','للمرق فاتح اللون جدًا')],
  [('Sachet / bouquet garni','كيس الأعشاب / الباقة العطرية'),('Parsley stems, thyme, bay, peppercorns','سيقان البقدونس والزعتر والغار وحبوب الفلفل'),('Add for the final 45–60 min of long stocks','تضاف في آخر 45–60 دقيقة للمرق طويل الطهي')],
  [('Tomato product','منتج طماطم'),('Colour, acidity and savoury depth in brown stock','لون وحموضة وعمق في المرق البني'),('Brown gently; burnt paste is bitter','يُحمّر بهدوء؛ المعجون المحترق مر')],
  [('Salt','الملح'),('Normally omitted','لا يضاف غالبًا'),('Reduction would concentrate it','الاختزال يركّزه')],
 ]),
 P('<b>Halal and alcohol note:</b> Classical fumet and shellfish stock often use white wine, and some consommés are finished with fortified wine. These are not halal. The recipes here are written without alcohol; lemon juice supplies the acidity. Use bones from halal-slaughtered animals where the operation serves halal food, and keep them specified and traceable.',
   '<b>ملاحظة الحلال والكحول:</b> تستخدم الوصفات الكلاسيكية لفوميه السمك ومرق القشريات النبيذ الأبيض غالبًا، ويُنهى بعض الكونسوميه بنبيذ مدعّم، وهذه ليست حلالًا. الوصفات هنا مكتوبة دون كحول، ويوفر عصير الليمون الحموضة. استخدم عظام حيوانات مذبوحة وفق الشريعة حيث تقدم المنشأة طعامًا حلالًا، مع توثيق المواصفة وإمكانية التتبع.'))

ch('science', 'Scientific principles: extraction, gelatin and clarity', 'المبادئ العلمية: الاستخلاص والجيلاتين والصفاء',
 H('Collagen to gelatin','من الكولاجين إلى الجيلاتين'),
 P('Connective tissue and bone contain collagen. In hot water it slowly unwinds and dissolves as gelatin. Younger animals have collagen that dissolves more readily, which is one reason veal bones give a full body. Time, temperature, surface area and the bone mix all affect the result. A good meat stock usually gels softly when chilled.',
   'تحتوي الأنسجة الضامة والعظام على الكولاجين، وفي الماء الساخن ينفك ببطء ويذوب على هيئة جيلاتين. كولاجين الحيوانات الصغيرة يذوب بسهولة أكبر، وهذا أحد أسباب غنى قوام مرق عظام العجل الصغير. تؤثر المدة والحرارة ومساحة السطح ونوع العظام في النتيجة. المرق اللحمي الجيد يتماسك عادةً برفق عند تبريده.'),
 H('Why a gentle simmer','لماذا الغليان الهادئ؟'),
 P('Aim for a few small bubbles breaking at the surface, about 85–95°C. A rolling boil breaks up coagulated protein and fat into tiny particles that stay suspended, so the stock turns cloudy and greasy. Cooking too cool for long periods is a safety risk and extracts slowly.',
   'المطلوب فقاعات صغيرة قليلة على السطح، بحرارة تقارب 85–95°م. الغليان العنيف يفتت البروتين المتخثر والدهن إلى جزيئات دقيقة تبقى معلقة فيتعكر المرق ويصبح دهنيًا. أما الطهي عند حرارة منخفضة جدًا لمدد طويلة فيمثل خطرًا على السلامة ويبطئ الاستخلاص.'),
 H('Why different times','لماذا تختلف الأوقات؟'),
 TABLE([('Stock','المرق'),('Usual simmering window','مدة الغليان المعتادة'),('Reason','السبب')], [
  [('Veal, beef','عجل، بقري'),'6–8 h',('Dense bones and collagen','عظام كثيفة وكولاجين')],
  [('Chicken','دجاج'),'3–4 h',('Smaller, thinner bones','عظام أصغر وأرق')],
  [('Fish','سمك'),'20–30 min',('Delicate aroma; long cooking can turn it chalky or bitter','رائحة رقيقة؛ الطهي الطويل قد يجعله طباشيريًا أو مرًا')],
  [('Vegetable','خضراوات'),'30–45 min',('Aroma fades and flavours turn stewed','تخبو الروائح وتصبح النكهة «مسلوقة»')],
  [('Shellfish','قشريات'),'30–45 min',('Flavour extracts quickly','النكهة تُستخلص سريعًا')],
 ]),
 P('These windows are professional starting points, not rules. Pot shape, heat source, bone size and pressure equipment change them. Taste and record.',
   'هذه المدد نقاط بداية مهنية وليست قواعد ثابتة، فشكل القدر ومصدر الحرارة وحجم العظام ومعدات الضغط تغيّرها. تذوق وسجّل.'))

ch('equipment', 'Equipment, mise en place and bone preparation', 'المعدات والتحضير المسبق وتجهيز العظام',
 H('Equipment','المعدات'),
 UL(('Tall, narrow stockpot with a tap for large volumes: less evaporation and easier draining.','قدر مرق طويل وضيق بصنبور للكميات الكبيرة: تبخر أقل وتصريف أسهل.'),
    ('Perforated basket or rack to keep bones off the base.','سلة مثقبة أو شبكة لإبعاد العظام عن القاع.'),
    ('Heavy roasting trays, ladle, skimmer, fine chinois and muslin.','صواني تحمير ثقيلة ومغرفة ومصفاة رغوة ومصفاة مخروطية دقيقة وقماش شاش.'),
    ('Calibrated probe, timer, scale and measuring jug.','مسبار معاير ومؤقت وميزان ومكيال.'),
    ('Blast chiller, or ice bath and cooling paddle; shallow covered containers; labels.','مبرد صدمي، أو حمام ثلج ومجداف تبريد، وأوعية ضحلة مغطاة، وملصقات.')),
 H('Mise en place','التحضير المسبق'),
 OL(('Check delivery date, smell and temperature of bones; reject doubtful product.','افحص تاريخ استلام العظام ورائحتها وحرارتها وارفض المشكوك فيه.'),
    ('Saw or chop large bones to about 8–10 cm using trained staff and approved equipment.','قطّع العظام الكبيرة إلى نحو 8–10 سم بواسطة عاملين مدربين ومعدات معتمدة.'),
    ('Wash and cut vegetables on boards separate from raw meat.','اغسل الخضراوات وقطعها على ألواح منفصلة عن اللحم النيئ.'),
    ('Tie the sachet; prepare cooling equipment and labels before cooking starts.','اربط كيس الأعشاب وجهّز أدوات التبريد والملصقات قبل بدء الطهي.')),
 H('Preparing bones: rinse or blanch','تجهيز العظام: الشطف أو السلق الخاطف'),
 P('For a clean white stock, cover the bones with cold water, bring to the boil, drain and rinse away the scum, then restart with fresh cold water. Some chefs skip this and skim carefully instead to keep more flavour; choose one method and standardise it. Do not rinse raw poultry under a running tap: splashing spreads bacteria. Blanching avoids that risk.',
   'للحصول على مرق أبيض نقي، غطِّ العظام بماء بارد وارفعها حتى الغليان ثم صفِّها واشطف الرغوة وابدأ من جديد بماء بارد. يفضّل بعض الطهاة تخطي ذلك والاكتفاء بإزالة الرغوة بعناية للحفاظ على النكهة؛ اختر طريقة ووحّدها. لا تشطف الدواجن النيئة تحت الصنبور لأن الرذاذ ينشر البكتيريا، والسلق الخاطف يتجنب هذا الخطر.'),
 H('Roasting for brown stock','التحمير للمرق البني'),
 OL(('Spread dry bones in one layer; roast at 210–220°C until deep golden brown, typically 40–60 minutes, turning once.','افرد العظام جافة في طبقة واحدة وحمّرها عند 210–220°م حتى لون بني ذهبي غامق، عادة 40–60 دقيقة مع تقليبها مرة.'),
    ('Roast or pan-brown the mirepoix separately; add tomato paste late and cook until brick red.','حمّر الميربوا منفصلًا، وأضف معجون الطماطم متأخرًا حتى يصبح بلون أحمر قرميدي.'),
    ('Pour off fat, then deglaze the tray with water and add the dissolved fond to the pot. Never add blackened residue.','اسكب الدهن ثم ذوّب الرواسب (Deglaze) بالماء وأضفها إلى القدر. لا تضف الرواسب المحترقة.')))

ch('method', 'Master method, skimming, straining and degreasing', 'الطريقة الرئيسية: الكشط والتصفية وإزالة الدهن',
 OL(('Load bones into the pot and cover with cold water by about 5 cm.','ضع العظام في القدر وغطِّها بالماء البارد بارتفاع نحو 5 سم فوقها.'),
    ('Heat gradually to a simmer. Skim the grey foam, especially in the first 30–45 minutes.','سخّن تدريجيًا حتى الغليان الهادئ، واكشط الرغوة الرمادية خصوصًا في أول 30–45 دقيقة.'),
    ('Keep bones submerged; add hot water only if needed. Do not stir.','أبقِ العظام مغمورة وأضف ماءً ساخنًا عند الحاجة فقط. لا تقلّب.'),
    ('Add mirepoix and sachet at the planned time so they finish with the stock.','أضف الميربوا وكيس الأعشاب في التوقيت المخطط لينتهي طهيهما مع المرق.'),
    ('Taste, then ladle or drain gently through a chinois lined with muslin. Do not press the solids.','تذوق، ثم اغرف أو صرّف برفق عبر مصفاة مخروطية مبطنة بالشاش دون ضغط المكونات.'),
    ('Degrease: skim hot with a ladle, or chill and lift off the solid fat.','أزل الدهن بالمغرفة وهو ساخن، أو برّد وارفع طبقة الدهن المتجمدة.'),
    ('Cool immediately by the approved two-stage procedure, label and store.','برّد فورًا بإجراء التبريد المعتمد على مرحلتين، ثم ضع الملصق وخزّن.')),
 NOTE('<b>Chef tips:</b> Start the chill-down plan before the stock is ready. Draw from the tap instead of lifting a heavy hot pot. Keep a tasting spoon record at the same dilution and salt level so batches can be compared fairly.',
      '<b>نصائح الشيف:</b> ابدأ خطة التبريد قبل انتهاء المرق. صرّف من الصنبور بدل رفع قدر ثقيل ساخن. قيّم كل دفعة بعينة بالتخفيف ومستوى الملح نفسيهما حتى تكون المقارنة عادلة.'))

ch('safety', 'Cooling, storage, reheating and HACCP', 'التبريد والتخزين وإعادة التسخين والهاسب',
 P('Stock is a moist, protein-containing, low-acid food that supports bacterial growth. Simmering does not destroy all spores; <i>Clostridium perfringens</i> and <i>Bacillus cereus</i> can grow if cooling is slow. Law differs by country: the two published examples below are <b>not</b> universal limits.',
   'المرق غذاء رطب منخفض الحموضة يحتوي على البروتين ويساعد على نمو البكتيريا. الغليان الهادئ لا يقضي على جميع الجراثيم المتبوغة، ويمكن أن تنمو <i>Clostridium perfringens</i> و<i>Bacillus cereus</i> إذا كان التبريد بطيئًا. يختلف القانون من دولة لأخرى، والمثالان المنشوران أدناه <b>ليسا</b> حدودًا عالمية.'),
 TABLE([('Stage','المرحلة'),('US FDA Food Code 2026','قانون الغذاء الأمريكي FDA 2026'),('Dubai Municipality Food Code 2013','دليل الأغذية لبلدية دبي 2013')], [
  [('Cooling, first stage','التبريد: المرحلة الأولى'),('57°C to 21°C within 2 h','من 57°م إلى 21°م خلال ساعتين'),('60°C to 20°C or less within 2 h','من 60°م إلى 20°م أو أقل خلال ساعتين')],
  [('Cooling, total','التبريد: الإجمالي'),('To 5°C or less within 6 h total','إلى 5°م أو أقل خلال 6 ساعات إجمالًا'),('Then to 5°C or less within a further 4 h','ثم إلى 5°م أو أقل خلال 4 ساعات أخرى')],
  [('Reheating for hot holding','إعادة التسخين للحفظ الساخن'),('At least 74°C for 15 s, within 2 h','74°م على الأقل لمدة 15 ثانية خلال ساعتين'),('Above 75°C, within 1 h','أعلى من 75°م خلال ساعة')],
  [('Hot holding','الحفظ الساخن'),('57°C or above','57°م أو أعلى'),('At least 60°C','60°م على الأقل')],
 ]),
 P('The Dubai figures come from the 2013 edition. Confirm the current edition with the authority. In Egypt, follow National Food Safety Authority requirements and your approved HACCP plan.',
   'أرقام دبي من إصدار 2013، فتأكد من الإصدار الساري لدى الجهة المختصة. وفي مصر اتبع متطلبات الهيئة القومية لسلامة الغذاء وخطة الهاسب المعتمدة.'),
 H('Rapid cooling method','طريقة التبريد السريع'),
 OL(('Strain into shallow pans, or stand the closed tap-drained pot in an ice bath and stir with a clean cooling paddle.','صفِّ في أوانٍ ضحلة، أو ضع القدر بعد تصفيته في حمام ثلج وقلّب بمجداف تبريد نظيف.'),
    ('Move to the blast chiller. Cover once cold, or cover loosely during chilling while protected from contamination.','انقل إلى المبرد الصدمي. غطِّ بإحكام بعد البرودة، أو بغطاء غير محكم أثناء التبريد مع الحماية من التلوث.'),
    ('Record time and temperature at start, at the first limit and at the final limit.','سجّل الوقت والحرارة عند البداية وعند الحد الأول وعند الحد النهائي.'),
    ('Corrective action: if a limit is missed, follow the HACCP plan (normally discard) and record the cause.','الإجراء التصحيحي: إذا تجاوزت الحد فاتبع خطة الهاسب (الإتلاف عادة) وسجّل السبب.')),
 H('Shelf life','مدة الصلاحية'),
 P('Cool stocks rapidly, label each batch and keep at ≤5°C or frozen at ≤−18°C. This recipe does not establish a shelf life. Use only the operation's documented, validated shelf life and applicable local requirements. FDA Food Code 2026 date-marking limits apply only to the foods and conditions within §3-501.17; they are not a universal stock shelf life.',
   'التوصية المطبخية المتحفظة: حتى 3 أيام عند 5°م أو أقل (مرق السمك والقشريات: يوم إلى يومين)، ومجمدًا عند −18°م حتى 3 أشهر حفاظًا على الجودة. هذه توصية وليست إذنًا قانونيًا؛ خذ الأقصر من صلاحيتك المتحقق منها والقواعد المحلية. وللمرجعية، يحدد قانون FDA للأغذية الجاهزة المؤرخة المحفوظة عند 5°م حدًا أقصى 7 أيام ضمن نطاقه، وهو سقف وليس هدف جودة.'),
 H('Allergens','مسببات الحساسية'),
 P('Fish and crustacean stocks are major allergens. Celery is a declarable allergen in the EU and UK. Egg whites used in consommé must be declared even though the raft is removed. Keep separate, labelled equipment or a validated cleaning step, and never substitute a fish stock into another dish without telling service.',
   'مرق الأسماك والقشريات من مسببات الحساسية الرئيسية. والكرفس مسبب حساسية واجب الإعلان في الاتحاد الأوروبي والمملكة المتحدة. ويجب الإعلان عن بياض البيض المستخدم في الكونسوميه حتى مع إزالة طبقة الترويق. استخدم أدوات منفصلة معلّمة أو خطوة تنظيف متحققًا منها، ولا تستبدل بمرق السمك في طبق آخر دون إبلاغ فريق الخدمة.'))

ch('yield', 'Yield, reduction, production and costing', 'العائد والاختزال والإنتاج والتكلفة',
 P('<b>Yield % = usable litres ÷ starting water litres × 100.</b> Example: 7 L strained from 10 L water is 70%. Bones retain water and the pot evaporates, so record both.',
   '<b>نسبة العائد % = اللترات الصالحة ÷ لترات ماء البداية × 100.</b> مثال: 7 لترات مصفاة من 10 لترات ماء = 70%. العظام تحتفظ بجزء من الماء والقدر يتبخر منه، فسجّل الأمرين.'),
 P('<b>Reduction factor = starting volume ÷ final volume.</b> Reducing 4 L to 1 L is a factor of 4; anything non-volatile, including salt, is about four times as concentrated.',
   '<b>معامل الاختزال = الحجم الأول ÷ الحجم النهائي.</b> اختزال 4 لترات إلى لتر يعني معامل 4، فتتركز المواد غير المتطايرة ومنها الملح نحو أربعة أضعاف.'),
 H('Costing considerations','اعتبارات التكلفة'),
 P('Worked example with illustrative prices: bones 5 kg at 40 per kg = 200; vegetables and aromatics = 45; energy and labour are recorded separately if your costing policy includes them. Ingredient cost 245 ÷ 8 L yield = <b>30.63 per litre</b>. A 100 ml portion of sauce base costs 3.06. Each recipe below has price fields that calculate this with your own prices.',
   'مثال محسوب بأسعار افتراضية: 5 كجم عظام × 40 للكيلو = 200، وخضراوات وأعشاب = 45، وتسجل الطاقة والعمالة منفصلة إذا كانت سياسة التكلفة تشملهما. تكلفة الخامات 245 ÷ عائد 8 لترات = <b>30.63 للتر</b>، وحصة 100 مل كأساس صلصة تكلف 3.06. وفي كل وصفة أدناه خانات أسعار تحسب ذلك بأسعارك.'),
 H('Production planning','تخطيط الإنتاج'),
 UL(('Forecast litres from portions: portions × millilitres per portion, plus reduction loss and an agreed safety margin.','توقع اللترات من الحصص: عدد الحصص × مليلتر الحصة، مع فاقد الاختزال وهامش أمان متفق عليه.'),
    ('Schedule long stocks when a chef is present and the cooling equipment will be free.','جدول المرق طويل الطهي في وقت يتواجد فيه شيف وتكون أدوات التبريد متاحة.'),
    ('Freeze in labelled portions sized to one production use.','جمّد في عبوات معلّمة بحجم استخدام إنتاجي واحد.')))

ch('quality', 'Quality standards, sensory evaluation and troubleshooting', 'معايير الجودة والتقييم الحسي ومعالجة العيوب',
 TABLE([('Attribute','الصفة'),('Standard','المعيار'),('How to check','طريقة الفحص')], [
  [('Aroma','الرائحة'),('Clean, typical of the main ingredient','نظيفة ومعبرة عن المكوّن الرئيسي'),('Smell hot from a spoon or cup','شم وهو ساخن من ملعقة أو كوب')],
  [('Appearance','المظهر'),('Clear or lightly translucent; correct colour; no fat pools','صافٍ أو شبه شفاف؛ لون صحيح؛ دون برك دهن'),('White cup against a white background','كوب أبيض على خلفية بيضاء')],
  [('Flavour','النكهة'),('Full, no sour, burnt or bitter note','ممتلئة دون حموضة أو احتراق أو مرارة'),('Season a 50 ml sample with a fixed pinch of salt','تبّل عينة 50 مل بكمية ملح ثابتة')],
  [('Body','القوام'),('Light cling on the lips; meat stocks gel softly when cold','التصاق خفيف بالشفاه؛ المرق اللحمي يتماسك برفق باردًا'),('Chill 30 ml in a cup','برّد 30 مل في كوب')],
 ]),
 TABLE([('Problem','المشكلة'),('Likely cause','السبب المرجح'),('Correction now','التصحيح الآن'),('Prevention','الوقاية')], [
  [('Cloudy','عكر'),('Boiling, stirring, poor skimming','غليان أو تقليب أو كشط ضعيف'),('Strain cold; clarify if a clear result is needed','صفِّ باردًا وروّق عند الحاجة'),('Cold start, gentle simmer','بداية باردة وغليان هادئ')],
  [('Weak flavour','نكهة ضعيفة'),('Too much water or too short','ماء زائد أو مدة قصيرة'),('Reduce after straining','اختزل بعد التصفية'),('Weigh bones and water','زن العظام والماء')],
  [('No body','بلا قوام'),('Few collagen-rich parts','قلة الأجزاء الغنية بالكولاجين'),('Reduce gently','اختزل بهدوء'),('Add feet or joints','أضف الأرجل أو المفاصل')],
  [('Bitter','مر'),('Burnt bones or paste; overcooked vegetables','عظام أو معجون محترق أو خضراوات مفرطة الطهي'),('Usually cannot be fixed; do not reduce','غالبًا لا يصلح؛ لا تختزله'),('Control roasting; time the mirepoix','اضبط التحمير وتوقيت الميربوا')],
  [('Greasy','دهني'),('Fat not removed','لم يُزل الدهن'),('Chill and lift fat','برّد وارفع الدهن'),('Trim and skim','شذّب واكشط')],
  [('Sour smell','رائحة حامضة'),('Spoilage or slow cooling','فساد أو تبريد بطيء'),('<b>Discard. Do not reboil.</b>','<b>أتلفه ولا تُعد غليه.</b>'),('Rapid cooling and date labels','تبريد سريع وملصقات تاريخ')],
 ]),
 H('Production and service applications','تطبيقات الإنتاج والخدمة'),
 P('White stock: velouté, risotto and pilaf, soups. Brown stock: jus, braises, demi-glace. Fumet: fish velouté and poaching. Vegetable stock: vegan soups and grains. Shellfish stock: bisque and seafood sauces. Consommé: banquet first course, poured over garnish at the table.',
   'المرق الأبيض: الفيلوتيه والريزوتو والبيلاف والشوربات. البني: الجو والطهي البطيء والديمي جلاس. الفوميه: فيلوتيه السمك والسلق. مرق الخضراوات: الشوربات النباتية والحبوب. مرق القشريات: البيسك وصلصات المأكولات البحرية. الكونسوميه: طبق أول في الولائم يُصب فوق الزينة أمام الضيف.'))

ch('consomme', 'Consommé clarification', 'ترويق الكونسوميه',
 P('A clarification mixture of lean minced meat (or fish, or vegetables), egg white, finely chopped mirepoix and an acid ingredient is mixed well, rested cold and whisked into <b>cold</b> stock. As the temperature rises, the proteins coagulate, trap suspended particles and float as a <b>raft</b>. The meat also restores flavour.',
   'يُخلط مزيج الترويق من لحم مفروم قليل الدهن (أو سمك أو خضراوات) وبياض بيض وميربوا ناعم ومكوّن حمضي، ويُترك باردًا ثم يُخفق في مرق <b>بارد</b>. ومع ارتفاع الحرارة تتخثر البروتينات وتحتجز الجزيئات المعلقة وتطفو على هيئة <b>طوف Raft</b>. ويعيد اللحم النكهة أيضًا.'),
 OL(('Stir gently and continuously while heating so nothing catches, until about 45–50°C.','قلّب برفق وباستمرار أثناء التسخين حتى لا يلتصق شيء، إلى نحو 45–50°م.'),
    ('Stop stirring. Let the raft form, then make a small vent with a ladle.','توقف عن التقليب ودع الطوف يتكون، ثم افتح فيه فتحة صغيرة بالمغرفة.'),
    ('Simmer very gently and baste the raft through the vent.','اطهُ على غليان هادئ جدًا واسقِ الطوف من الفتحة.'),
    ('Drain from the tap or ladle through the vent into muslin. Do not break the raft.','صرّف من الصنبور أو اغرف من الفتحة عبر الشاش دون تكسير الطوف.'),
    ('Blot surface fat with kitchen paper, then season.','امتص دهن السطح بورق المطبخ ثم تبّل.')),
 NOTE('<b>Broken raft rescue:</b> strain, chill the liquid rapidly to cold, whisk in fresh cold egg white and repeat gently. The quality standard is a clear liquid through which the pattern on the bowl is sharply visible.',
      '<b>إنقاذ الطوف المكسور:</b> صفِّ السائل وبرّده سريعًا، ثم اخفق فيه بياض بيض باردًا جديدًا وأعد العملية برفق. معيار الجودة سائل صافٍ يظهر نقش الوعاء من خلاله بوضوح.'))

# ---------------- recipes ----------------
def I(en, ar, qty, unit, pen='', par=''):
    return dict(en=en, ar=ar, qty=qty, unit=unit, pen=pen, par=par)

WATER = lambda q: I('Cold water','ماء بارد',q,'ml','Potable','صالح للشرب')
MIRE = lambda o,c,s,size='2–3 cm': [I('Onion','بصل',o,'g',size,'قطع '+size), I('Carrot','جزر',c,'g',size,'قطع '+size), I('Celery','كرفس',s,'g',size,'قطع '+size)]
SACHET = [I('Parsley stems','سيقان بقدونس',30,'g','Washed','مغسولة'), I('Fresh thyme','زعتر طازج',5,'g','Tied','مربوط'), I('Bay leaf','ورق غار',1,'g','Whole','صحيح'), I('Black peppercorns','فلفل أسود حب',5,'g','Lightly cracked','مجروش خفيفًا')]

EQ_STOCK = ('Stockpot, skimmer, ladle, chinois, muslin, probe, scale, cooling containers','قدر مرق ومصفاة رغوة ومغرفة ومصفاة مخروطية وشاش ومسبار وميزان وأوعية تبريد')
MISE = ('Weigh everything, tie the sachet, set up chinois, ice bath or blast chiller and labels.','زن جميع المكونات واربط كيس الأعشاب وجهّز المصفاة وحمام الثلج أو المبرد الصدمي والملصقات.')
CCP = ('CCP: cool by the two-stage limits of your HACCP plan; record. Reheat to the approved temperature before hot holding.','نقطة تحكم حرجة: برّد وفق حدي المرحلتين في خطة الهاسب وسجّل. أعد التسخين للحرارة المعتمدة قبل الحفظ الساخن.')
STORE = ('Cool rapidly; label; up to 3 days at ≤5°C or 3 months at −18°C (kitchen recommendation; local rules prevail).','برّد المرق سريعًا، وضع بطاقة الدفعة، واحفظه عند 5°م أو أقل أو مجمدًا عند −18°م أو أقل. لا تحدد هذه الوصفة مدة صلاحية. تستخدم فقط مدة صلاحية موثقة ومتحققًا منها للمنشأة مع الالتزام بالمتطلبات المحلية.')
PLATE = ('Base preparation; not plated on its own.','تحضير أساسي لا يقدم منفردًا.')

RECIPES = [
dict(code='STK-001', en='White Chicken Stock', ar='مرق دجاج أبيض', cat=('White stock','مرق أبيض'), yld=8000, portion=1000, prep=30, cook=240,
 ing=[I('Chicken carcasses, necks and feet','هياكل ورقاب وأرجل دجاج',5000,'g','Trimmed; blanched and drained','مشذبة ومسلوقة سلقًا خاطفًا ومصفاة'), WATER(10000)]+MIRE(500,250,250)+[I('Leek','كراث',200,'g','Split, washed','مشقوق ومغسول')]+SACHET,
 method=[('Blanch bones: cover with cold water, boil, drain, rinse the pot and bones.','اسلق العظام سلقًا خاطفًا: غطِّها بماء بارد حتى الغليان ثم صفِّها واشطف القدر والعظام.'),('Add the measured cold water and bring slowly to a simmer (85–95°C); skim.','أضف الماء البارد المقاس وسخّن ببطء حتى الغليان الهادئ (85–95°م) واكشط.'),('Simmer 3 hours.','اترك على غليان هادئ 3 ساعات.'),('Add vegetables and sachet; simmer 45–60 minutes.','أضف الخضراوات وكيس الأعشاب واطهُ 45–60 دقيقة.'),('Strain without pressing, degrease and cool at once.','صفِّ دون ضغط وأزل الدهن وبرّد فورًا.')],
 temp=('Simmer 85–95°C','غليان هادئ 85–95°م'), tex=('Light body; soft gel when cold','قوام خفيف؛ هلام طري باردًا'), app=('Pale gold, clear','ذهبي فاتح صافٍ'), flav=('Clean chicken, gentle vegetable sweetness','دجاج نقي وحلاوة خضراوات لطيفة'),
 allergens=('Celery','الكرفس'), mistakes=('Boiling hard; adding vegetables at the start of a long cook.','الغليان العنيف وإضافة الخضراوات منذ بداية الطهي الطويل.'),
 notes=('Feet add gelatin. For brown chicken stock, roast the raw carcasses at 210–220°C and follow the brown method without blanching.','الأرجل تزيد الجيلاتين. ولمرق الدجاج البني حمّر الهياكل النيئة عند 210–220°م واتبع طريقة المرق البني دون سلق.')),
dict(code='STK-002', en='White Veal Stock', ar='مرق عجل أبيض', cat=('White stock','مرق أبيض'), yld=7500, portion=1000, prep=40, cook=420,
 ing=[I('Veal bones, joints included','عظام عجل صغير مع المفاصل',5000,'g','8–10 cm; blanched','8–10 سم ومسلوقة سلقًا خاطفًا'), WATER(10000)]+MIRE(500,250,250,'4 cm')+SACHET,
 method=[('Blanch, drain and rinse the bones.','اسلق العظام سلقًا خاطفًا وصفِّها واشطفها.'),('Cover with the measured cold water; heat slowly to a simmer; skim.','غطِّها بالماء البارد المقاس وسخّن ببطء حتى الغليان الهادئ واكشط.'),('Simmer 5–6 hours, keeping bones covered.','اطهُ على غليان هادئ 5–6 ساعات مع بقاء العظام مغمورة.'),('Add mirepoix and sachet for the final 60–90 minutes.','أضف الميربوا وكيس الأعشاب في آخر 60–90 دقيقة.'),('Strain, degrease and cool at once.','صفِّ وأزل الدهن وبرّد فورًا.')],
 temp=('Simmer 85–95°C','غليان هادئ 85–95°م'), tex=('Rich body; gels well','قوام غني ويتماسك جيدًا'), app=('Ivory, clear','عاجي صافٍ'), flav=('Neutral, rounded','محايدة ومتوازنة'),
 allergens=('Celery','الكرفس'), mistakes=('Too little water cover; skipping early skimming.','عدم تغطية العظام بالماء وإهمال الكشط المبكر.'), notes=('A neutral base that lets sauce flavours lead. Bones may be used again for remouillage.','أساس محايد يترك نكهة الصلصة تقود. يمكن استخدام العظام ثانية للاستخلاص الثاني.')),
dict(code='STK-003', en='Brown Beef or Veal Stock', ar='مرق بني بقري أو عجل', cat=('Brown stock','مرق بني'), yld=7000, portion=1000, prep=45, cook=540,
 ing=[I('Beef or veal bones','عظام بقري أو عجل',5000,'g','8–10 cm, dry','8–10 سم وجافة'), WATER(11000)]+MIRE(500,250,250,'4 cm')+[I('Tomato paste','معجون طماطم',200,'g','',''), I('Neutral oil','زيت محايد',50,'ml','For mirepoix','للميربوا')]+SACHET,
 method=[('Roast bones at 220°C for 45–60 minutes, turning once, until deep brown.','حمّر العظام عند 220°م لمدة 45–60 دقيقة مع التقليب مرة حتى لون بني غامق.'),('Transfer to the pot; add cold water; heat slowly to a simmer and skim.','انقلها إلى القدر وأضف الماء البارد وسخّن ببطء حتى الغليان الهادئ واكشط.'),('Deglaze the tray with some measured water and add to the pot.','ذوّب رواسب الصينية بجزء من الماء المقاس وأضفها للقدر.'),('Simmer 6–7 hours.','اطهُ على غليان هادئ 6–7 ساعات.'),('Brown mirepoix in oil; add tomato paste and cook to brick red; add with sachet for the final 2 hours.','حمّر الميربوا بالزيت، وأضف المعجون حتى الأحمر القرميدي، ثم أضفهما مع كيس الأعشاب في آخر ساعتين.'),('Strain, degrease and cool at once.','صفِّ وأزل الدهن وبرّد فورًا.')],
 temp=('Oven 220°C; simmer 85–95°C','الفرن 220°م؛ غليان هادئ 85–95°م'), tex=('Full body','قوام ممتلئ'), app=('Deep amber-brown, not black','بني كهرماني غامق وليس أسود'), flav=('Roasted, savoury, no bitterness','محمرة وعميقة دون مرارة'),
 allergens=('Celery','الكرفس'), mistakes=('Scorched tray residue or tomato paste.','احتراق رواسب الصينية أو معجون الطماطم.'), notes=('For veal jus, use veal bones only and include browned trim near the end.','لصلصة جو العجل استخدم عظام العجل فقط وأضف قصاصات محمرة قرب النهاية.')),
dict(code='STK-004', en='Fish Fumet', ar='فوميه السمك', cat=('Fish stock','مرق سمك'), yld=4000, portion=500, prep=30, cook=35,
 ing=[I('Bones and heads of lean white fish','عظام ورؤوس سمك أبيض قليل الدهن',2500,'g','Gills and blood removed; soaked briefly in iced water, drained','دون خياشيم أو دم؛ منقوعة قليلًا في ماء مثلج ثم مصفاة'), WATER(4500), I('Onion','بصل',200,'g','Thin slices','شرائح رفيعة'), I('Leek, white part','الجزء الأبيض من الكراث',150,'g','Thin slices','شرائح رفيعة'), I('Fennel','شمر',100,'g','Thin slices','شرائح رفيعة'), I('Celery','كرفس',100,'g','Thin slices','شرائح رفيعة'), I('Mushroom trim','قصاصات فطر',100,'g','Clean','نظيفة'), I('Butter','زبدة',30,'g','',''), I('Lemon juice','عصير ليمون',30,'ml','Strained','مصفى'), I('Parsley stems','سيقان بقدونس',20,'g','',''), I('White peppercorns','فلفل أبيض حب',3,'g','Cracked','مجروش')],
 method=[('Sweat vegetables in butter without colour, about 5 minutes.','شوّح الخضراوات في الزبدة دون تلوين نحو 5 دقائق.'),('Add bones, cover and sweat 2–3 minutes until just opaque.','أضف العظام وغطِّ القدر 2–3 دقائق حتى يبدأ لونها في التعتيم.'),('Add cold water, lemon juice and aromatics; bring to a simmer; skim.','أضف الماء البارد والليمون والعطريات وارفع للغليان الهادئ واكشط.'),('Simmer 20–25 minutes only.','اطهُ على غليان هادئ 20–25 دقيقة فقط.'),('Rest 10 minutes, ladle through muslin, cool immediately.','اترك 10 دقائق ثم اغرف عبر الشاش وبرّد فورًا.')],
 temp=('Simmer 85–95°C','غليان هادئ 85–95°م'), tex=('Light, slightly gelatinous','خفيف وهلامي قليلًا'), app=('Nearly colourless','شبه عديم اللون'), flav=('Fresh sea aroma, delicate','رائحة بحر طازجة ورقيقة'),
 allergens=('Fish, milk, celery','السمك والحليب والكرفس'), mistakes=('Using oily fish; boiling; cooking for hours.','استخدام سمك دهني أو الغليان أو الطهي لساعات.'), notes=('Make close to use. Store 1–2 days at ≤5°C. Replace butter with oil for a dairy-free version.','حضّره قريبًا من وقت الاستخدام ويحفظ يومًا إلى يومين عند 5°م أو أقل لا ثلاثة. استبدل الزيت بالزبدة لنسخة خالية من الألبان.'), store=('Cool rapidly; 1–2 days at ≤5°C or frozen up to 3 months.','برّد سريعًا؛ يوم إلى يومين عند 5°م أو أقل أو مجمدًا حتى 3 أشهر.')),
dict(code='STK-005', en='Vegetable Stock', ar='مرق خضراوات', cat=('Vegetable stock','مرق خضراوات'), yld=4000, portion=500, prep=25, cook=50,
 ing=[WATER(5000)]+MIRE(600,400,300,'1–2 cm')+[I('Leek','كراث',400,'g','Sliced','شرائح'), I('Fennel','شمر',200,'g','Sliced','شرائح'), I('Mushrooms','فطر',200,'g','Sliced','شرائح'), I('Tomato','طماطم',200,'g','Chopped','مقطعة'), I('Garlic','ثوم',20,'g','Crushed','مهروس'), I('Olive or neutral oil','زيت زيتون أو محايد',30,'ml','','')]+SACHET,
 method=[('Sweat vegetables in oil 8 minutes without colour.','شوّح الخضراوات في الزيت 8 دقائق دون تلوين.'),('Add cold water and sachet; bring to a simmer.','أضف الماء البارد وكيس الأعشاب وارفع للغليان الهادئ.'),('Simmer 30–40 minutes.','اطهُ على غليان هادئ 30–40 دقيقة.'),('Infuse off heat 10 minutes, strain and cool.','اتركه ينقع بعيدًا عن النار 10 دقائق ثم صفِّ وبرّد.')],
 temp=('Simmer 85–95°C','غليان هادئ 85–95°م'), tex=('Light; no gelatin','خفيف دون جيلاتين'), app=('Light amber','كهرماني فاتح'), flav=('Sweet, herbal, savoury','حلوة وعشبية ومتوازنة'),
 allergens=('Celery','الكرفس'), mistakes=('Cabbage family or starchy potato; long cooking.','استخدام الكرنبيات أو البطاطس النشوية أو الإطالة في الطهي.'), notes=('Suitable for vegan menus. Dried mushroom or kombu add depth; validate iodine-sensitive or allergen requirements first.','مناسب للقوائم النباتية الصرفة. الفطر المجفف أو عشب الكومبو يزيدان العمق؛ راجع متطلبات الحساسية واليود أولًا.')),
dict(code='STK-006', en='Shellfish Stock', ar='مرق القشريات', cat=('Shellfish stock','مرق مأكولات بحرية'), yld=3000, portion=500, prep=30, cook=60,
 ing=[I('Shrimp, lobster or crab shells','قشور جمبري أو استاكوزا أو كابوريا',2000,'g','Fresh; crushed; no sand or gills','طازجة ومكسرة دون رمل أو خياشيم'), WATER(4000), I('Olive or neutral oil','زيت زيتون أو محايد',60,'ml','','')]+MIRE(300,150,150,'1–2 cm')+[I('Fennel','شمر',100,'g','Diced','مكعبات'), I('Tomato paste','معجون طماطم',80,'g','',''), I('Fresh tomato','طماطم طازجة',300,'g','Chopped','مقطعة')]+SACHET,
 method=[('Sear shells in hot oil, or roast at 200°C for 15 minutes, until red and fragrant.','حمّر القشور في زيت ساخن أو بالفرن 200°م لمدة 15 دقيقة حتى تحمر وتفوح رائحتها.'),('Add mirepoix and fennel; cook 5 minutes; add paste and cook 2 minutes.','أضف الميربوا والشمر 5 دقائق ثم المعجون دقيقتين.'),('Add tomato, cold water and sachet; simmer and skim.','أضف الطماطم والماء البارد وكيس الأعشاب واطهُ مع الكشط.'),('Simmer 35–45 minutes.','اطهُ على غليان هادئ 35–45 دقيقة.'),('Strain through a fine chinois; cool immediately.','صفِّ بمصفاة دقيقة وبرّد فورًا.')],
 temp=('Simmer 85–95°C','غليان هادئ 85–95°م'), tex=('Light to medium','خفيف إلى متوسط'), app=('Orange-red','برتقالي محمر'), flav=('Sweet shellfish, roasted notes','حلاوة القشريات ونغمات محمرة'),
 allergens=('Crustaceans, celery','القشريات والكرفس'), mistakes=('Burning shells; using stale shells with ammonia smell.','حرق القشور أو استخدام قشور قديمة برائحة الأمونيا.'), notes=('This is the base for bisque. Keep equipment segregated or validated-clean.','هو أساس البيسك. افصل الأدوات أو تحقق من تنظيفها.'), store=('Cool rapidly; 1–2 days at ≤5°C or frozen up to 3 months.','برّد سريعًا؛ يوم إلى يومين عند 5°م أو أقل أو مجمدًا حتى 3 أشهر.')),
dict(code='STK-007', en='Chicken Broth (to serve)', ar='مرقة دجاج للتقديم', cat=('Broth','مرقة'), yld=4000, portion=200, prep=30, cook=150,
 ing=[I('Whole chicken, or legs and thighs','دجاج كامل أو أوراك',2500,'g','Cleaned and trimmed','منظف ومشذب'), WATER(5500)]+MIRE(300,200,150,'3 cm')+SACHET+[I('Fine salt','ملح ناعم',30,'g','Add gradually to taste','يضاف تدريجيًا حسب التذوق')],
 method=[('Cover chicken with cold water; heat slowly; skim.','غطِّ الدجاج بالماء البارد وسخّن ببطء واكشط.'),('Simmer 45 minutes; add vegetables and sachet.','اطهُ 45 دقيقة ثم أضف الخضراوات وكيس الأعشاب.'),('Remove chicken when fully cooked (verify core temperature to local standard); cool meat rapidly for another use.','ارفع الدجاج عند تمام نضجه (تحقق من حرارة القلب وفق المعيار المحلي) وبرّد اللحم سريعًا لاستخدام آخر.'),('Return bones; simmer to 2½ hours total.','أعد العظام وأكمل الطهي حتى ساعتين ونصف إجمالًا.'),('Strain, degrease, season; serve hot or cool at once.','صفِّ وأزل الدهن وتبّل؛ قدّم ساخنًا أو برّد فورًا.')],
 temp=('Simmer 85–95°C; chicken core per local code (FDA: 74°C)','غليان 85–95°م؛ قلب الدجاج وفق القانون المحلي (FDA: 74°م)'), tex=('Light, silky','خفيف حريري'), app=('Golden, clear','ذهبي صافٍ'), flav=('Seasoned, full chicken','متبلة وغنية بطعم الدجاج'),
 allergens=('Celery','الكرفس'), mistakes=('Leaving cooked meat in the pot for hours; salting heavily early.','ترك اللحم الناضج في القدر ساعات أو الإفراط في الملح مبكرًا.'), notes=('Yields 20 portions of 200 ml. Plate with a separately cooked garnish to keep the liquid clear.','تعطي 20 حصة × 200 مل. قدّمها مع زينة مطهوة منفصلة للحفاظ على الصفاء.'), plate=('Warm cup; 200 ml with a small garnish and fresh herbs.','كوب دافئ؛ 200 مل مع زينة صغيرة وأعشاب طازجة.')),
dict(code='STK-008', en='Classic Beef Consommé', ar='كونسوميه بقري كلاسيكي', cat=('Consommé','كونسوميه'), yld=3000, portion=150, prep=45, cook=105,
 ing=[I('Cold degreased beef or brown stock','مرق بقري أو بني بارد منزوع الدهن',4000,'ml','Below 5°C','أقل من 5°م'), I('Lean beef, minced','لحم بقري مفروم قليل الدهن',750,'g','Kept at ≤5°C','يحفظ عند 5°م أو أقل'), I('Pasteurised egg white','بياض بيض مبستر',200,'g','',''), I('Onion','بصل',100,'g','Fine dice; half may be charred','مكعبات دقيقة ويمكن تحمير نصفه'), I('Carrot','جزر',75,'g','Fine dice','مكعبات دقيقة'), I('Celery','كرفس',75,'g','Fine dice','مكعبات دقيقة'), I('Leek','كراث',50,'g','Fine slices','شرائح دقيقة'), I('Tomato','طماطم',150,'g','Crushed','مهروسة'), I('Parsley stems','سيقان بقدونس',15,'g','Chopped','مفرومة'), I('Black peppercorns','فلفل أسود حب',3,'g','Cracked','مجروش'), I('Fine salt','ملح ناعم',20,'g','Adjust at the end','يضبط في النهاية')],
 method=[('Mix meat, egg white, vegetables and aromatics; rest covered at ≤5°C for 30 minutes.','اخلط اللحم وبياض البيض والخضراوات والعطريات واتركه مغطى 30 دقيقة عند 5°م أو أقل.'),('Whisk into cold stock in the pot.','اخفق المزيج في المرق البارد داخل القدر.'),('Heat, stirring gently, to 45–50°C; then stop.','سخّن مع التقليب برفق حتى 45–50°م ثم توقف.'),('Let the raft form; make a vent; simmer very gently 60–75 minutes, basting.','دع الطوف يتكون وافتح فيه فتحة واطهُ بهدوء شديد 60–75 دقيقة مع السقي.'),('Drain through muslin, blot fat, season.','صرّف عبر الشاش وامتص الدهن وتبّل.')],
 temp=('Very gentle simmer, about 85–95°C','غليان هادئ جدًا نحو 85–95°م'), tex=('Light yet full','خفيف وممتلئ'), app=('Brilliant amber, completely clear','كهرماني لامع تام الصفاء'), flav=('Concentrated beef','طعم بقري مركّز'),
 allergens=('Egg, celery','البيض والكرفس'), mistakes=('Warm stock at the start; stirring after the raft forms; boiling.','البدء بمرق دافئ أو التقليب بعد تكون الطوف أو الغليان.'), notes=('20 portions of 150 ml. Discard the used raft; do not repurpose it for service without a validated procedure.','20 حصة × 150 مل. تخلص من الطوف المستخدم ولا تعد استخدامه للتقديم دون إجراء متحقق منه.'), plate=('Arrange garnish in a warm bowl; pour 150 ml consommé at the table, above 60°C or your hot-holding limit.','رتب الزينة في وعاء دافئ وصب 150 مل عند المائدة بحرارة أعلى من 60°م أو حد الحفظ الساخن لديك.')),
]

import content_stocks_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('Why start a stock with cold water?','لماذا يبدأ المرق بماء بارد؟'), [('To shorten cooking','لتقصير الطهي'),('To allow gradual extraction and let proteins gather as skimmable scum','لاستخلاص تدريجي وتجمع البروتينات كرغوة تُكشط'),('To add salt','لإضافة الملح')], 1, ('Gradual heating supports a clearer result.','التسخين التدريجي يساعد على صفاء أفضل.')),
 (('A chilled chicken stock does not gel at all. The best prevention next time?','مرق دجاج لا يتماسك إطلاقًا عند التبريد. ما أفضل وقاية لاحقًا؟'), [('Add collagen-rich feet or joints and check the water ratio','إضافة أرجل أو مفاصل غنية بالكولاجين ومراجعة نسبة الماء'),('Boil harder','زيادة شدة الغليان'),('Add more carrot','زيادة الجزر')], 0, ('Body comes mainly from gelatin and concentration.','القوام يأتي أساسًا من الجيلاتين والتركيز.')),
 (('Usual simmering time for fish fumet?','مدة الطهي المعتادة لفوميه السمك؟'), [('4 hours','4 ساعات'),('20–30 minutes','20–30 دقيقة'),('8 hours','8 ساعات')], 1, ('Long cooking damages its delicate flavour.','الطهي الطويل يفسد نكهته الرقيقة.')),
 (('Under the FDA Food Code, the first cooling stage is:','وفق قانون FDA، المرحلة الأولى للتبريد هي:'), [('57°C to 21°C within 2 hours','من 57°م إلى 21°م خلال ساعتين'),('57°C to 5°C within 8 hours','من 57°م إلى 5°م خلال 8 ساعات'),('Any time if reboiled','أي مدة إذا أعيد الغلي')], 0, ('Your local code and HACCP plan govern your kitchen.','قانونك المحلي وخطة الهاسب هما المرجع في مطبخك.')),
 (('When do you stop stirring a consommé?','متى تتوقف عن تقليب الكونسوميه؟'), [('Never','لا تتوقف'),('As the raft begins to set, about 45–50°C','عند بدء تماسك الطوف نحو 45–50°م'),('After boiling 10 minutes','بعد 10 دقائق من الغليان')], 1, ('Stirring later breaks the raft.','التقليب بعد ذلك يكسر الطوف.')),
 (('4 L reduced to 1 L. What happens to salt concentration?','اختزل 4 لترات إلى لتر. ماذا يحدث لتركيز الملح؟'), [('Unchanged','لا يتغير'),('About four times higher','يزيد نحو أربعة أضعاف'),('Halved','ينخفض للنصف')], 1, ('Water leaves; salt stays.','الماء يتبخر والملح يبقى.')),
 (('A stored stock smells sour. You should:','مرق مخزن رائحته حامضة. ماذا تفعل؟'), [('Reboil and use','تعيد غليه وتستخدمه'),('Add lemon','تضيف ليمونًا'),('Discard and investigate cooling and dating','تتلفه وتراجع التبريد والتأريخ')], 2, ('Reboiling does not make spoiled or toxin-affected food safe.','إعادة الغلي لا تجعل الغذاء الفاسد أو المحتوي على سموم آمنًا.')),
 (('7 L strained from 10 L starting water is a yield of:','تصفية 7 لترات من 10 لترات ماء تعني عائدًا قدره:'), [('30%','30%'),('70%','70%'),('143%','143%')], 1, ('7 ÷ 10 × 100.','7 ÷ 10 × 100.')),
]

_DISTRACTOR = [('To add colour','لإضافة لون'),('Reduce the simmering time','تقصير زمن الغلي'),('10 minutes','10 دقائق'),('57°C to 40°C within 1 hour','من 57°م إلى 40°م خلال ساعة'),('When it boils vigorously','عندما يغلي بشدة'),('Slightly lower','أقل قليلًا'),('Leave it, it is fine','اتركه فهو سليم'),('7%','7%')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Bones checked for smell, temperature and source','فحص العظام من حيث الرائحة والحرارة والمصدر'),('Weights and water measured against the recipe','قياس الأوزان والماء وفق الوصفة'),('Gentle simmer maintained and skimmed','الحفاظ على الغليان الهادئ مع الكشط'),('Strained without pressing and degreased','التصفية دون ضغط وإزالة الدهن'),('Two-stage cooling recorded','تسجيل التبريد على مرحلتين'),('Label shows name, date, time, use-by and allergens','الملصق يتضمن الاسم والتاريخ والوقت والصلاحية ومسببات الحساسية'),('Yield, cost per litre and sensory result recorded','تسجيل العائد وتكلفة اللتر والنتيجة الحسية')]

REFS = [
 ('U.S. Food and Drug Administration. <i>Food Code 2026</i>, §§3-403.11, 3-501.14, 3-501.16, 3-501.17.','https://www.fda.gov/media/194741/download?attachment'),
 ('Dubai Municipality. <i>Food Code</i> (2013 edition), sections 3.2.10, 3.2.11, 3.2.13.','https://dmpmedia.dm.gov.ae/uploads/2024/10/Food-Code-2013-English.pdf'),
 ('FAO/WHO Codex Alimentarius. <i>General Principles of Food Hygiene</i>, CXC 1-1969.','https://openknowledge.fao.org/handle/20.500.14283/cc6125en'),
 ('World Health Organization. <i>Five Keys to Safer Food Manual</i>.','https://www.who.int/publications/i/item/9789241594639'),
 ('McGee, H. (2004). <i>On Food and Cooking: The Science and Lore of the Kitchen</i>. Scribner.', None),
 ('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1'),
 ('Gisslen, W. <i>Professional Cooking</i>, 10th ed. Wiley.', None),
]
REFS += X.EXTRA_REFS
