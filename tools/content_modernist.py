from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('principles', 'Principles of modernist cuisine and safe practice', 'مبادئ المطبخ الحديث والعمل الآمن',
 P('Modernist cooking applies food science and measured control to texture, temperature and form. It serves flavour; a technique that does not improve the dish is decoration. No method here is safe or suitable for every ingredient.', 'يطبق المطبخ الحديث علم الغذاء والقياس الدقيق للتحكم في القوام والحرارة والشكل، وغايته النكهة؛ فالتقنية التي لا تحسن الطبق مجرد زخرفة. ولا توجد طريقة هنا آمنة أو مناسبة لكل مكون.'),
 UL(('Weigh powders on a 0.01 g or 0.1 g scale.','زن المساحيق بميزان 0.01 أو 0.1 جم.'),('Buy food-grade products with specification; follow the permitted-use rules of your country.','اشترِ منتجات بدرجة غذائية ومواصفة، والتزم قواعد الاستخدام المسموح في بلدك.'),('Dose as % of the total liquid weight: 0.5% of 1000 g = 5 g.','الجرعة نسبة من وزن السائل: 0.5% من 1000 جم = 5 جم.'),('Check ingredient source for halal status (for example gelatin or some emulsifiers).','تحقق من مصدر المكون من حيث الحلال (مثل الجيلاتين وبعض المستحلبات).')))

ch('hydrocolloids', 'Hydrocolloids: dosage, hydration and behaviour', 'الغرويات المائية: الجرعة والترطيب والسلوك',
 TABLE([('Agent','المادة'),('Typical dose','الجرعة المعتادة'),('Hydration','الترطيب'),('Behaviour and limits','السلوك والحدود')], [
  [('Agar-agar','أجار أجار'),'0.3–1.5%',('Boil','بالغليان'),('Sets about 35–45°C, melts about 85°C+; firm, brittle; high acid weakens','يتماسك نحو 35–45°م ويذوب فوق 85°م، صلب هش، والحمض الشديد يضعفه')],
  [('Gellan (low or high acyl)','جيلان'),'0.1–1%',('Heat, about 85–95°C; sensitive to ions','تسخين 85–95°م ويتأثر بالأيونات'),('Low acyl firm and brittle; high acyl elastic','منخفض الأسيل صلب وعالي الأسيل مطاطي')],
  [('Xanthan','زانثان'),'0.05–0.5%',('Cold or hot with high shear','بارد أو ساخن مع خلط قوي'),('Thickens and suspends; slimy if overdosed','يكثف ويعلق ويصبح لزجًا بالزيادة')],
  [('Sodium alginate','ألجينات الصوديوم'),'0.4–1%',('Disperse with shear; rest to de-aerate; soft water','خلط قوي وراحة لطرد الهواء وماء يسر'),('Gels with calcium; struggles in very acidic or calcium-rich liquid','يتهلم بالكالسيوم ويتعثر في السوائل الحامضة جدًا أو الغنية بالكالسيوم')],
  [('Soy or sunflower lecithin','ليسيثين الصويا أو عباد الشمس'),'0.3–1%',('Disperse and blend','تذويب وخلط'),('Light airs, emulsions; soy is an allergen','رغاوي خفيفة ومستحلبات، والصويا مسبب حساسية')]]),
 NOTE('Doses are starting ranges; the product specification and a test batch decide.', 'الجرعات نطاقات بداية، والحكم لمواصفة المنتج ودفعة الاختبار.'))

ch('spherification', 'Spherification and reverse spherification', 'التكوير المباشر والعكسي',
 TABLE([('','' ),('Direct','المباشر'),('Reverse','العكسي')], [
  [('In the flavoured liquid','في السائل المنكه'),('Sodium alginate','ألجينات الصوديوم'),('Calcium salt (often calcium lactate gluconate, about 2%)','ملح كالسيوم (غالبًا لاكتات جلوكونات الكالسيوم نحو 2%)')],
  [('In the bath','في الحمام'),('Calcium salt, about 0.5–1% calcium chloride or 1–2% lactate','ملح كالسيوم: 0.5–1% كلوريد أو 1–2% لاكتات'),('Alginate, about 0.5%','ألجينات نحو 0.5%')],
  [('Gelling','التهلم'),('Continues inward: serve at once','يستمر للداخل: يقدم فورًا'),('Stops after rinsing: holds longer; suits dairy and alcohol-free calcium-rich liquids','يتوقف بعد الشطف: يحتمل الحفظ ويناسب الألبان والسوائل الغنية بالكالسيوم')]]),
 P('Calcium chloride tastes bitter; rinse in clean water. Acidity below about pH 3.6 may need sodium citrate to raise pH before alginate works.', 'كلوريد الكالسيوم مر فاشطف بماء نظيف. والحموضة دون نحو pH 3.6 قد تحتاج سترات الصوديوم قبل عمل الألجينات.'))

ch('foams-gels', 'Foams, espumas, emulsions and fluid gels', 'الرغاوي والإسبوما والمستحلبات والهلام السائل',
 UL(('<b>Espuma:</b> a base with fat, protein, starch or gelatin charged in a siphon with N₂O. Fill to the maker’s limit, strain finely, use rated equipment and never open under pressure.','<b>الإسبوما:</b> أساس فيه دهن أو بروتين أو نشا أو جيلاتين يشحن بالسيفون بغاز N₂O. التزم حد التعبئة وصفِّ جيدًا واستخدم معدات معتمدة ولا تفتحه تحت الضغط.'),('<b>Air:</b> lecithin liquid blended at the surface; fragile, serve immediately.','<b>الهواء Air:</b> سائل بالليسيثين يخفق على السطح، هش ويقدم فورًا.'),('<b>Fluid gel:</b> set an agar or gellan gel, then blend to a smooth, pourable sauce that holds on the plate.','<b>الهلام السائل:</b> يتماسك الأجار أو الجيلان ثم يخلط لصلصة ناعمة تثبت في الطبق.')))

ch('temperature-vacuum', 'Dehydration, vacuum, sous vide and precision temperature', 'التجفيف والتفريغ والسو فيد والتحكم الدقيق',
 UL(('<b>Dehydration</b> removes water at controlled low heat; not a kill step for raw animal food. Store airtight.','<b>التجفيف</b> يزيل الماء بحرارة منخفضة مضبوطة، وليس خطوة قتل للأغذية الحيوانية النيئة، ويحفظ محكمًا.'),('<b>Vacuum compression and infusion</b> change texture of fruit and vegetables.','<b>الضغط والتشريب بالتفريغ</b> يغيران قوام الفاكهة والخضار.'),('<b>Sous vide</b> requires validated time–temperature, probe checks, rapid ice-bath chilling and HACCP: vacuum favours <i>Clostridium botulinum</i> and <i>Listeria</i> control failures.','<b>السو فيد</b> يتطلب زمنًا وحرارة متحققًا منها وفحصًا وتبريدًا سريعًا بالثلج وخطة هاسب، فالتفريغ يزيد خطر <i>Clostridium botulinum</i> وفشل ضبط <i>Listeria</i>.'),('<b>Liquid nitrogen</b> causes cold burns and displaces oxygen: trained staff, ventilation, eye and hand protection, no sealed vessels, and nothing served while still boiling off.','<b>النيتروجين السائل</b> يسبب حروق تجمد ويزيح الأكسجين: مدربون وتهوية وحماية للعين واليد، ولا أوعية مغلقة، ولا يقدم طعام ما زال يتبخر منه.')))

ch('troubleshooting', 'Texture modification and scientific troubleshooting', 'تعديل القوام ومعالجة المشكلات علميًا',
 TABLE([('Problem','المشكلة'),('Likely cause','السبب المرجح'),('Test','التجربة')], [
  [('Gel does not set','لا يتماسك'),('Not fully hydrated; under-dosed; acid','ترطيب ناقص أو جرعة أو حمض'),('Boil; weigh; add acid after','اغلِ وزن وأضف الحمض لاحقًا')],[('Lumps of powder','تكتل المسحوق'),('Added too fast','إضافة سريعة'),('Premix with sugar; high shear','اخلطه بالسكر أولًا وبقوة')],[('Spheres tail or break','كرات بذيل أو تتفتت'),('Wrong viscosity or height','لزوجة أو ارتفاع غير مناسب'),('Adjust thickness; drop close to bath','اضبط اللزوجة وأسقط قريبًا')],[('Foam collapses','رغوة تنهار'),('Too little stabiliser or warm','مثبت قليل أو دفء'),('Change one variable and record','غير عاملًا واحدًا وسجل')]]))

def M(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate):
    return R(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate,unit='g',
             ccp=('Food-grade additives weighed; chill perishables to ≤5°C.','مضافات غذائية موزونة وتبريد القابل للتلف إلى 5°م أو أقل.'),
             store=('Refrigerate at ≤5°C; this recipe does not establish a validated shelf life. Follow the operation's approved date-marking plan.','يحفظ مبردًا عند 5°م أو أقل؛ لا تحدد هذه الوصفة مدة صلاحية متحققًا منها. اتبع خطة التأريخ المعتمدة للمنشأة.'))
RECIPES = [
 M('MOD-001','Mango Fluid Gel','هلام المانجو السائل',('Fluid gel','هلام سائل'),480,30,20,5,[I('Mango purée (pasteurised)','هريس مانجو مبستر',400),I('Water','ماء',100,'ml'),I('Sugar','سكر',20),I('Agar-agar','أجار أجار',3.5),I('Lime juice','عصير ليم',10,'ml')],
  [('Disperse agar with sugar into water; boil 2 minutes.','انثر الأجار مع السكر في الماء واغلِ دقيقتين.'),('Whisk in warmed purée.','اخفق الهريس الدافئ.'),('Chill until fully set.','برد حتى التماسك التام.'),('Blend with lime until smooth; pass; remove air.','اخلط مع الليم حتى النعومة وصفِّ وأخرج الهواء.')],('Boil, then ≤5°C','غليان ثم 5°م أو أقل'),('Smooth, holds a dot','ناعم يثبت نقطة'),('Glossy orange','برتقالي لامع'),('Bright mango','مانجو منعش'),('None intended; check labels','لا يوجد مقصود؛ راجع الملصقات'),('Blending before set.','الخلط قبل التماسك.'),('About 0.66% agar.','أجار نحو 0.66%.'),('30 g dots.','30 جم نقاط.')),
 M('MOD-002','Reverse Yoghurt Spheres','كرات الزبادي بالتكوير العكسي',('Spherification','تكوير'),300,30,30,0,[I('Yoghurt','زبادي',300),I('Calcium lactate gluconate','لاكتات جلوكونات الكالسيوم',6),I('Water for bath','ماء الحمام',1000,'ml'),I('Sodium alginate for bath','ألجينات للحمام',5)],
  [('Blend alginate into water; chill 8 h to hydrate and de-aerate.','اخلط الألجينات بالماء وبرد 8 ساعات.'),('Mix calcium into yoghurt; rest.','اخلط الكالسيوم بالزبادي وأرِح.'),('Spoon yoghurt into bath without touching, 2–3 minutes.','أسقط الزبادي بالملعقة دون تلامس 2–3 دقائق.'),('Lift, rinse in clean water, hold in oil or yoghurt liquid chilled.','ارفع واشطف واحفظ مبردة في زيت أو سائل.')],('Cold, ≤5°C','بارد 5°م أو أقل'),('Thin skin, liquid centre','غشاء رقيق وقلب سائل'),('White, smooth','أبيض أملس'),('Tangy','حامض لطيف'),('Milk','الحليب'),('Spheres touching; air bubbles.','تلاصق الكرات وفقاعات الهواء.'),('Bath ingredients are not all consumed; yield is about 10 spheres.','مكونات الحمام لا تؤكل كلها والعائد نحو 10 كرات.'),('One sphere per spoon.','كرة في ملعقة.')),
 M('MOD-003','Parmesan Espuma','إسبوما البارميزان',('Espuma','إسبوما'),500,40,20,10,[I('Cream','كريمة',350,'ml'),I('Milk','حليب',100,'ml'),I('Hard cheese (check rennet)','جبن صلب (تحقق من المنفحة)',120),I('Salt','ملح',2)],
  [('Warm cream and milk; melt in cheese without boiling.','دفئ الكريمة والحليب وأذب الجبن دون غليان.'),('Blend; pass through fine chinois.','اخلط وصفِّ بمصفاة دقيقة.'),('Fill the siphon only to the maker’s fill line (never past it); charge per maker.','عبّئ السيفون حتى خط التعبئة الذي حددته الشركة فقط (لا تتجاوزه) واشحنه حسب الشركة.'),('Hold warm (≥57°C) or chilled; shake and dispense.','احفظ دافئًا 57°م أو أعلى أو مبردًا ورج واستخدم.')],('Do not boil; hold ≥57°C','دون غليان وحفظ 57°م أو أعلى'),('Light, creamy','خفيف كريمي'),('Ivory','عاجي'),('Savoury cheese','جبني عميق'),('Milk','الحليب'),('Unstrained base blocks the siphon.','أساس غير مصفى يسد السيفون.'),('Never exceed the siphon fill line or heat above its rating.','لا تتجاوز خط التعبئة أو حرارة الجهاز.'),('40 g on a warm dish.','40 جم على طبق دافئ.')),
]
import content_modernist_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('0.5% xanthan in 400 g liquid equals:','0.5% زانثان في 400 جم سائل تساوي:'),[('0.2 g','0.2 جم'),('2 g','2 جم'),('20 g','20 جم')],1,('400 × 0.005.','400 × 0.005.')),
 (('In reverse spherification the bath contains:','في التكوير العكسي يحتوي الحمام على:'),[('Calcium','الكالسيوم'),('Alginate','الألجينات'),('Gelatin','الجيلاتين')],1,('Calcium is in the food.','الكالسيوم في الطعام.')),
 (('Agar needs:','الأجار يحتاج:'),[('Boiling to hydrate','الغليان للترطيب'),('Cold water only','ماء باردًا فقط'),('Freezing','التجميد')],0,('Then it sets on cooling.','ثم يتماسك بالتبريد.')),
 (('Liquid nitrogen in a sealed container:','النيتروجين السائل في وعاء مغلق:'),[('Is recommended','موصى به'),('Is dangerous and must not be done','خطر وممنوع'),('Keeps food safe','يحفظ الطعام')],1,('Pressure can burst it.','الضغط يفجره.')),
]
_DISTRACTOR = [('0.002 g','0.002 جم'),('Salt','الملح'),('Sugar only','السكر فقط'),('Is harmless in kitchens','غير ضار في المطابخ')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Calculates and weighs doses accurately','يحسب ويزن الجرعات بدقة'),('Produces a stable fluid gel','ينتج هلامًا سائلًا ثابتًا'),('Uses a siphon safely','يستخدم السيفون بأمان'),('States limits and allergens','يذكر الحدود ومسببات الحساسية')]
REFS = [('Myhrvold, N., Young, C., &amp; Bilet, M. (2011). <i>Modernist Cuisine: The Art and Science of Cooking</i>. The Cooking Lab.',None),('FAO/WHO Codex. <i>General Standard for Food Additives</i> (GSFA Online).','https://www.fao.org/gsfaonline/index.html'),('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('U.S. FDA. <i>Food Code 2026</i>, §§3-502.11, 3-502.12.','https://www.fda.gov/media/194741/download?attachment')]
REFS += X.EXTRA_REFS
