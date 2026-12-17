"""Section 02, professional extension. The original twelve chapters stay unchanged in sauces-emulsions.html."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))
def ref(n): return f'<a href="sauces-emulsions.html#chapter-{n}">'

ch('mothers', 'Mother sauces and their derivatives', 'الصلصات الأم ومشتقاتها',
 P(f'This page adds working tables and recipes to the {ref(2)}original twelve chapters</a>.', f'تضيف هذه الصفحة جداول ووصفات عملية إلى {ref(2)}الفصول الاثني عشر الأصلية</a>.'),
 TABLE([('Mother','الأم'),('Base and thickener','الأساس والمكثف'),('Common derivatives','مشتقات شائعة')], [
  [('Béchamel','بشاميل'),('Milk + white roux','حليب + رو أبيض'),('Mornay, soubise, crème','مورناي وسوبيز وكريم')],
  [('Velouté','فيلوتيه'),('White stock + blond roux','مرق أبيض + رو أشقر'),('Suprême, allemande, vin blanc','سوبريم وألماند وفان بلان')],
  [('Espagnole','إسبانيول'),('Brown stock + brown roux, mirepoix, tomato','مرق بني + رو بني وميربوا وطماطم'),('Demi-glace, chasseur, bordelaise, Robert','ديمي جلاس وشاسور وبوردليز وروبير')],
  [('Tomato','الطماطم'),('Tomato reduced; roux optional','طماطم مختزلة والرو اختياري'),('Provençale, creole, arrabbiata-style','بروفنسال وكريول وأرابياتا')],
  [('Hollandaise','هولنديز'),('Egg yolk + butter emulsion','استحلاب صفار وزبدة'),('Béarnaise, mousseline, maltaise, choron','بيارنيز وموسلين ومالتيز وشورون')]]),
 NOTE('Several classical derivatives use wine or pork. State a halal substitution (stock, grape juice with vinegar, halal beef) where needed.','بعض المشتقات الكلاسيكية تستخدم النبيذ أو الخنزير، فاذكر البديل الحلال (مرق أو عصير عنب مع خل أو لحم بقري حلال).'))

ch('thickeners', 'Roux, slurry, liaison and other thickeners', 'الرو والمحلول النشوي واللييزون والمكثفات',
 TABLE([('Thickener','المكثف'),('Starting dose per 1 L','جرعة البداية للتر'),('Method','الطريقة'),('Note','ملاحظة')], [
  [('White or blond roux','رو أبيض أو أشقر'),('100–120 g total (equal flour and fat) for medium','100–120 جم إجمالًا (دقيق ودهن متساويان) لقوام متوسط'),('Add liquid gradually; simmer at least 20 min','أضف السائل تدريجيًا واغلِ 20 دقيقة على الأقل'),('Darker roux thickens less','الرو الأغمق أقل تكثيفًا')],
  [('Cornstarch slurry','محلول نشا الذرة'),'20–30 g',('Mix cold; add to boiling liquid; boil briefly','يذاب باردًا ويضاف للسائل المغلي ويغلي قليلًا'),('Can thin if held or over-stirred','قد يرتخي بالحفظ أو التقليب الزائد')],
  [('Arrowroot','الأروروت'),'20–25 g',('As slurry, near the end','محلولًا قرب النهاية'),('Glossy; do not prolong boiling','لامع ولا يطال غليه')],
  [('Liaison (yolk and cream)','لييزون (صفار وكريمة)'),('3 yolks + 200 ml cream (house ratio)','3 صفار + 200 مل كريمة (نسبة البيت)'),('Temper, return, do not boil','عدّل الحرارة وأعده دون غليان'),('Reach a safe temperature; pasteurised yolk','بلوغ حرارة آمنة وصفار مبستر')],
  [('Beurre manié','زبدة بالدقيق'),'30–60 g',('Whisk in small pieces, then simmer','تخفق قطعًا صغيرة ثم تغلي'),('Quick correction','تصحيح سريع')],
  [('Xanthan','زانثان'),'1–3 g',('High-shear blend','خلط قوي'),('Easy to overdose','الزيادة سهلة')]]),
 H('Reduction','الاختزال'), P('Reduction concentrates flavour, gelatin, acid and salt. Season after reducing. Reducing 2 L to 0.5 L multiplies the concentration of non-volatile solids about four times.','الاختزال يركز النكهة والجيلاتين والحمض والملح، فتبّل بعده. واختزال لترين إلى نصف لتر يضاعف تركيز المواد غير المتطايرة نحو أربع مرات.'))

ch('emulsions', 'Emulsified sauces: hollandaise, béarnaise, mayonnaise and beurre blanc', 'الصلصات المستحلبة: الهولنديز والبيارنيز والمايونيز وبير بلان',
 TABLE([('Sauce','الصلصة'),('Emulsifier','المستحلِب'),('Temperature behaviour','السلوك الحراري'),('Rescue','الإنقاذ')], [
  [('Hollandaise / béarnaise','هولنديز / بيارنيز'),('Egg yolk','صفار البيض'),('Warm; splits if too hot or cold','دافئة وتنفصل بالحرارة أو البرودة الزائدة'),('Whisk slowly into a spoon of warm water or a fresh yolk','اخفقها ببطء في ملعقة ماء دافئ أو صفار جديد')],
  [('Mayonnaise','مايونيز'),('Egg yolk, mustard','الصفار والخردل'),('Cool, stable','باردة ثابتة'),('Start a new yolk; add the broken sauce gradually','ابدأ بصفار جديد وأضف المنفصلة تدريجيًا')],
  [('Beurre blanc','بير بلان'),('Butter milk solids','مواد الزبدة اللبنية'),('Serve at gentle warmth, never boil. To hold: 57°C or above, or follow a written time control','تقدم دافئة دون غليان. وللحفظ: 57°م أو أعلى، أو وفق ضبط زمني مكتوب'),('Whisk into a little warm cream or reduction','اخفقها في قليل من الكريمة أو الاختزال الدافئ')]]),
 NOTE('Warm egg-butter sauces sit near the danger zone. Use pasteurised yolk, make small batches, hold at 57°C or above (FDA Food Code 2026 §3-501.16(A)(1)) or under a written time control of no more than 4 hours (§3-501.19), as your HACCP plan and local rules allow, and discard leftovers.','صلصات البيض والزبدة الدافئة قريبة من منطقة الخطر. استخدم صفارًا مبسترًا ودفعات صغيرة واحفظها عند 57°م أو أعلى (FDA Food Code 2026 §3-501.16(A)(1)) أو وفق ضبط زمني مكتوب لا يتجاوز 4 ساعات (§3-501.19) بحسب خطة الهاسب واللوائح المحلية، وتخلص من الباقي.'))

ch('gastrique-jus-gravy', 'Gastrique, jus and gravies', 'الجاستريك والجوس والجريفي',
 UL(('<b>Gastrique:</b> sugar (dry or caramel) with vinegar, reduced to a syrup; balances rich meat and fruit sauces. Add vinegar to hot caramel carefully: it spits.','<b>الجاستريك:</b> سكر (جافًا أو كراميل) مع خل يختزل لشراب، يوازن اللحوم الدسمة وصلصات الفاكهة. أضف الخل للكراميل الساخن بحذر لأنه يتطاير.'),
    ('<b>Jus:</b> a light, clear liquid from roasting juices and stock; <b>jus lié</b> is lightly thickened.','<b>الجوس:</b> سائل خفيف صافٍ من عصارة التحمير والمرق، و<b>الجوس ليه</b> مكثف قليلًا.'),
    ('<b>Gravy:</b> pan drippings, roux or starch and stock; strain and degrease.','<b>الجريفي:</b> رواسب المقلاة مع رو أو نشا ومرق، ويصفى ويزال دهنه.')))

ch('modern', 'Modern sauces, foams and gels', 'الصلصات الحديثة والرغاوي والهلام',
 UL(('Purée sauces: cooked vegetable or fruit, blended and passed.','صلصات الهريس: خضار أو فاكهة مطهية تخلط وتصفى.'),('Infused oils: cool quickly and hold chilled; fresh garlic or herbs in oil carry a botulism risk.','الزيوت المنكهة: تبرد سريعًا وتحفظ باردة، والثوم أو الأعشاب الطازجة في الزيت خطر تسمم وشيقي.'),('Foams and fluid gels: doses and safety are in <a href="modernist-cuisine.html">Section 12</a>.','الرغاوي والهلام السائل: الجرعات والسلامة في <a href="modernist-cuisine.html">القسم 12</a>.')))

ch('production', 'Troubleshooting, production and holding', 'المشكلات والإنتاج والحفظ',
 TABLE([('Problem','المشكلة'),('Cause','السبب'),('Correction','التصحيح')], [
  [('Lumps','تكتل'),('Fast addition','إضافة سريعة'),('Whisk, pass through chinois','اخفق وصفِّ')],[('Floury taste','طعم دقيق'),('Under-cooked roux','رو ناقص الطهي'),('Simmer longer','أطل الغلي')],
  [('Thin','خفيفة'),('Low reduction or starch','اختزال أو نشا قليل'),('Reduce or add slurry','اختزل أو أضف محلولًا')],[('Greasy film','طبقة دهنية'),('Excess fat','دهن زائد'),('Skim','اقشط')],
  [('Skin on top','قشرة'),('Exposed cooling','تبريد مكشوف'),('Butter film or contact wrap','طبقة زبدة أو تغليف ملامس')]]),
 P('Production: label each batch and time. Cool eligible starch-based sauces in shallow pans using the approved cooling process. When reheating cooked TCS sauce for hot holding, reheat all parts to 74°C for 15 seconds within 2 hours, then hold at 57°C or above. Avoid repeated cooling and reheating as a kitchen control; do not assume egg-emulsion sauces are suitable for cooling and reheating.','الإنتاج: ضع بطاقة لكل دفعة وسجل الوقت. برّد الصلصات النشوية المناسبة في أوانٍ ضحلة وفق عملية التبريد المعتمدة. عند إعادة تسخين صلصة مطهوة من نوع TCS للحفظ الساخن، أعد تسخين جميع أجزائها إلى 74°م لمدة 15 ثانية خلال ساعتين، ثم احفظها عند 57°م أو أعلى. تجنب تكرار التبريد وإعادة التسخين كضابط تشغيلي، ولا تفترض صلاحية صلصات مستحلب البيض للتبريد وإعادة التسخين.'))

HOLD = ('Hot hold at ≥57°C. For cooked TCS food, cool from 57°C to 21°C within 2 hours, then to ≤5°C within a total of 6 hours from 57°C. Apply the locally adopted code and written food-safety plan.','يحفظ ساخنًا عند 57°م أو أعلى. للأغذية المطهوة الخاضعة للتحكم بالوقت والحرارة، يبرد المنتج من 57°م إلى 21°م خلال ساعتين، ثم إلى 5°م أو أقل خلال مدة إجمالية لا تتجاوز 6 ساعات من 57°م. يطبق الكود المعتمد محليًا وخطة سلامة الغذاء المكتوبة.')
EGG = ('Pasteurised yolk; time limit per HACCP plan; discard leftovers.','صفار مبستر ومدة حسب خطة الهاسب ويتخلص من الباقي.')
def M(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate,ccp=HOLD,store=('Refrigerate at ≤5°C. Use only the documented shelf life approved for the operation; this recipe does not validate a storage duration.','يحفظ مبردًا عند 5°م أو أقل. تستخدم فقط مدة الصلاحية الموثقة والمعتمدة للمنشأة؛ لا تثبت هذه الوصفة مدة تخزين محددة.')):
    return R(code,en,ar,cat,yld,portion,prep,cook,[I(*x) for x in ing],method,temp,tex,app,flav,al,mist,note,plate,unit='ml',store=store,ccp=ccp)
NOSTORE = ('Do not store; discard at the end of the holding time.','لا تخزن ويتخلص منها بانتهاء مدة الحفظ.')
RECIPES = [
 M('SAU-001','Béchamel','بشاميل',('Mother sauce','صلصة أم'),1000,60,10,30,[('Milk','حليب',1100,'ml'),('Butter','زبدة',60),('Flour','دقيق',60),('Onion with clove and bay','بصلة بقرنفل وغار',100),('Salt','ملح',8),('Nutmeg','جوزة طيب',1)],
  [('Infuse milk with onion.','انقع البصلة في الحليب الدافئ.'),('Cook butter and flour without colour.','اطهُ الزبدة والدقيق دون لون.'),('Add milk gradually, whisking.','أضف الحليب تدريجيًا مع الخفق.'),('Simmer 20 minutes; season and pass.','اغلِ 20 دقيقة وتبّل وصفِّ.')],
  ('Simmer; hold ≥57°C.','غلي هادئ وحفظ 57°م أو أعلى.'),('Smooth, coats a spoon.','ناعمة تكسو الملعقة.'),('Ivory.','عاجي.'),('Milky, mild spice.','لبنية بتوابل خفيفة.'),('Milk, wheat.','الحليب والقمح.'),('Scorching; raw flour taste.','التصاق أو طعم دقيق نيء.'),('Cover the surface.','غطِّ السطح.'),('Base for gratins.','أساس للجراتان.')),
 M('SAU-002','Chicken Velouté','فيلوتيه الدجاج',('Mother sauce','صلصة أم'),1000,60,10,40,[('White chicken stock','مرق دجاج أبيض',1200,'ml'),('Butter','زبدة',60),('Flour','دقيق',60),('Salt','ملح',6)],
  [('Cook a blond roux.','اطهُ رو أشقر.'),('Whisk in hot stock gradually.','أضف المرق الساخن تدريجيًا.'),('Simmer and skim 30 minutes.','اغلِ 30 دقيقة مع القشط.'),('Pass and season.','صفِّ وتبّل.')],
  ('Simmer; hold ≥57°C.','غلي هادئ وحفظ 57°م أو أعلى.'),('Velvety.','مخملية.'),('Pale gold, glossy.','ذهبي فاتح لامع.'),('Clean chicken.','طعم دجاج نقي.'),('Wheat, milk; celery in stock.','القمح والحليب والكرفس بالمرق.'),('Salty stock; no skimming.','مرق مالح أو دون قشط.'),('Stock quality decides.','الجودة من المرق.'),('Under poultry.','تحت الدواجن.')),
 M('SAU-003','Espagnole','إسبانيول',('Mother sauce','صلصة أم'),1000,60,20,120,[('Brown stock','مرق بني',1600,'ml'),('Brown roux (equal fat and flour)','رو بني (دهن ودقيق متساويان)',130),('Mirepoix','ميربوا',200),('Tomato paste','معجون طماطم',40),('Sachet of herbs','كيس أعشاب',5),('Salt','ملح',5)],
  [('Caramelise mirepoix and paste.','حمر الميربوا والمعجون.'),('Add roux and stock gradually.','أضف الرو والمرق تدريجيًا.'),('Simmer 90 minutes, skimming.','اغلِ 90 دقيقة مع القشط.'),('Strain and season lightly.','صفِّ وتبّل بخفة.')],
  ('Gentle simmer; hold ≥57°C.','غلي هادئ وحفظ 57°م أو أعلى.'),('Nappé.','قوام ناباج.'),('Deep brown.','بني غامق.'),('Roasted, savoury.','محمصة مالحة.'),('Wheat, celery.','القمح والكرفس.'),('Burnt roux; boiling hard.','رو محروق أو غلي شديد.'),('Basis for demi-glace.','أساس الديمي جلاس.'),('With roast meats.','مع اللحوم المحمرة.')),
 M('SAU-004','Classic Tomato Sauce','صلصة الطماطم الأساسية',('Mother sauce','صلصة أم'),1200,100,15,45,[('Peeled tomatoes','طماطم مقشرة',1600),('Onion','بصل',150),('Garlic','ثوم',10),('Olive oil','زيت زيتون',60,'ml'),('Basil','ريحان',10),('Salt','ملح',10),('Sugar','سكر',5)],
  [('Sweat onion and garlic.','ذبّل البصل والثوم.'),('Add tomatoes; simmer to body.','أضف الطماطم واتركها حتى تتكاثف.'),('Blend or pass.','اخلط أو صفِّ.'),('Finish with basil; season.','أنهِ بالريحان وتبّل.')],
  ('Simmer; hold ≥57°C.','غلي هادئ وحفظ 57°م أو أعلى.'),('Thick, pourable.','كثيفة تنسكب.'),('Bright red.','أحمر زاهٍ.'),('Sweet-acid.','حلوة حامضة.'),('None by ingredient.','لا مسببات من المكونات.'),('Burnt garlic; over-reduction.','ثوم محروق أو اختزال زائد.'),('Taste the tomatoes first.','تذوق الطماطم أولًا.'),('Pasta, vegetables.','مع المكرونة والخضار.')),
 M('SAU-005','Hollandaise','هولنديز',('Emulsion','مستحلب'),500,50,15,10,[('Clarified butter, warm','زبدة مصفاة دافئة',350,'ml'),('Pasteurised egg yolk','صفار مبستر',100,'ml'),('Water','ماء',40,'ml'),('Lemon juice','عصير ليمون',20,'ml'),('Salt','ملح',5)],
  [('Whisk yolk and water over a bain-marie to a ribbon.','اخفق الصفار والماء على حمام مائي حتى الشريط.'),('Remove; add butter in a thin stream.','ارفعها وأضف الزبدة خيطًا رفيعًا.'),('Season with lemon and salt.','تبّل بالليمون والملح.'),('Hold warm in a clean covered vessel; log the time.','احفظها دافئة مغطاة وسجل الوقت.')],
  ('Hold at 57°C or above, or follow a written time control (max 4 h); log the time.','احفظها عند 57°م أو أعلى أو وفق ضبط زمني مكتوب (حتى 4 ساعات) وسجل الوقت.'),('Light, thick, stable.','خفيفة كثيفة ثابتة.'),('Pale yellow.','أصفر فاتح.'),('Buttery, lemony.','زبدية بليمون.'),('Egg, milk.','البيض والحليب.'),('Overheating; butter too fast.','سخونة زائدة أو زبدة سريعة.'),('Never top up an old batch.','لا تضف دفعة جديدة على قديمة.'),('Eggs, asparagus, fish.','مع البيض والهليون والسمك.'),EGG,NOSTORE),
 M('SAU-006','Béarnaise','بيارنيز',('Emulsion','مستحلب'),500,50,20,15,[('Vinegar','خل',80,'ml'),('Shallot','شالوت',40),('Tarragon','طرخون',12),('Crushed pepper','فلفل مجروش',3),('Pasteurised egg yolk','صفار مبستر',100,'ml'),('Clarified butter','زبدة مصفاة',350,'ml'),('Salt','ملح',5)],
  [('Reduce vinegar with shallot, pepper and tarragon stalks.','اختزل الخل مع الشالوت والفلفل وسيقان الطرخون.'),('Strain; whisk with yolk over gentle heat.','صفِّ واخفق مع الصفار على حرارة لطيفة.'),('Add butter slowly.','أضف الزبدة ببطء.'),('Add chopped tarragon; season.','أضف الطرخون المفروم وتبّل.')],
  ('Keep warm; follow time control.','دافئة مع ضبط الوقت.'),('Thick, spoonable.','كثيفة تؤخذ بالملعقة.'),('Yellow with green flecks.','صفراء بنقاط خضراء.'),('Sharp, herbal.','حادة عشبية.'),('Egg, milk.','البيض والحليب.'),('Watery reduction; splitting.','اختزال مائي أو انفصال.'),('Classic with grilled beef.','كلاسيكية مع اللحم المشوي.'),('Sauce boat beside the steak.','في قارب بجانب الستيك.'),EGG,NOSTORE),
 M('SAU-007','Mayonnaise','مايونيز',('Cold emulsion','مستحلب بارد'),600,30,15,0,[('Pasteurised egg yolk','صفار مبستر',60,'ml'),('Mustard','خردل',10),('Neutral oil','زيت محايد',500,'ml'),('Lemon juice','عصير ليمون',30,'ml'),('Salt','ملح',6)],
  [('Whisk yolk, mustard, salt and part of the lemon.','اخفق الصفار والخردل والملح وبعض الليمون.'),('Add oil drop by drop, then in a stream.','أضف الزيت نقطة نقطة ثم خيطًا.'),('Adjust with lemon.','اضبط بالليمون.'),('Chill at once.','برد فورًا.')],
  ('≤5°C.','5°م أو أقل.'),('Thick, glossy.','كثيف لامع.'),('Ivory.','عاجي.'),('Mild, lemony.','خفيف بليمون.'),('Egg, mustard.','البيض والخردل.'),('Oil added too fast.','إضافة الزيت بسرعة.'),('Never use raw shell eggs for service.','لا تستخدم بيضًا نيئًا بقشره للخدمة.'),('Base for cold sauces.','أساس للصلصات الباردة.'),('Pasteurised yolk; keep ≤5°C; date label.','صفار مبستر وحفظ 5°م أو أقل وبطاقة تاريخ.'),('≤5°C. Use only the documented shelf life approved for the operation; this recipe does not validate a two-day duration.','5°م أو أقل. تستخدم فقط مدة الصلاحية الموثقة والمعتمدة للمنشأة؛ لا تثبت هذه الوصفة صلاحية يومين.')),
 M('SAU-008','Beurre Blanc (alcohol-free)','بير بلان دون كحول',('Emulsion','مستحلب'),400,40,10,15,[('Shallot','شالوت',60),('Vinegar','خل',80,'ml'),('Water or light stock','ماء أو مرق خفيف',80,'ml'),('Cold butter, cubes','زبدة باردة مكعبات',350),('Salt','ملح',4)],
  [('Reduce shallot, vinegar and liquid to about 2 spoons.','اختزل الشالوت والخل والسائل إلى نحو ملعقتين.'),('Whisk in butter gradually over low heat.','اخفق الزبدة تدريجيًا على نار خافتة.'),('Season; pass if wanted.','تبّل وصفِّ عند الرغبة.'),('Serve at once, or hold at 57°C or above (or under a written time control); never boil.','قدمها فورًا أو احفظها عند 57°م أو أعلى (أو وفق ضبط زمني مكتوب) دون غليان.')],
  ('Hold at 57°C or above, or follow a written 4-hour time control. Do not hold at lower warm temperatures.','احفظها عند 57°م أو أعلى، أو وفق ضبط زمني مكتوب لا يتجاوز 4 ساعات. لا تحفظها عند درجات دافئة أدنى.'),('Creamy, light.','كريمية خفيفة.'),('Pale.','فاتحة.'),('Tart, buttery.','حامضة زبدية.'),('Milk.','الحليب.'),('Boiling splits it.','الغليان يفصلها.'),('A spoon of cream adds stability.','ملعقة كريمة تزيد الثبات.'),('Under fish.','تحت السمك.'),('Short holding time; discard leftovers.','مدة حفظ قصيرة ويتخلص من الباقي.'),NOSTORE),
 M('SAU-009','Gastrique','جاستريك',('Sweet-sour reduction','اختزال حلو حامض'),250,15,5,20,[('Sugar','سكر',200),('Water','ماء',50,'ml'),('Vinegar','خل',200,'ml')],
  [('Cook sugar and water to amber.','اطهُ السكر والماء حتى العنبري.'),('Off heat, add vinegar carefully.','ارفعه وأضف الخل بحذر.'),('Simmer until syrupy.','اغلِ حتى قوام الشراب.')],
  ('Caramel above 160°C: burn hazard.','الكراميل أعلى من 160°م: خطر حروق.'),('Light syrup.','شراب خفيف.'),('Amber.','عنبري.'),('Sweet and sharp.','حلو حاد.'),('Check vinegar label (sulphites).','تحقق من الخل (كبريتيت).'),('Burnt caramel.','كراميل محروق.'),('Add in drops to sauces.','تضاف للصلصات قطرات.'),('With duck or fruit sauces.','مع البط أو صلصات الفاكهة.'),('Hot sugar: protect hands and face.','السكر الساخن: احم اليدين والوجه.'),('Seal and refrigerate promptly. No shelf life is established by this recipe; use only an operation-approved, validated shelf life.','يحكم الإغلاق ويحفظ مبردًا فورًا. لا تحدد هذه الوصفة مدة صلاحية؛ تستخدم فقط مدة معتمدة ومتحققًا منها للمنشأة.')),
 M('SAU-010','Jus Lié','جوس ليه',('Jus','جوس'),600,60,20,120,[('Roasted veal or beef bones and trim','عظام وقطع لحم محمرة',1500),('Brown stock','مرق بني',2000,'ml'),('Mirepoix','ميربوا',250),('Arrowroot','أروروت',12),('Cold water','ماء بارد',30,'ml')],
  [('Colour trim and mirepoix.','حمر القطع والميربوا.'),('Deglaze; add stock.','فك الرواسب وأضف المرق.'),('Reduce gently, skimming.','اختزل بهدوء مع القشط.'),('Strain; thicken with slurry.','صفِّ وكثف بالمحلول.')],
  ('Gentle simmer; hold ≥57°C.','غلي هادئ وحفظ 57°م أو أعلى.'),('Light body, clean.','قوام خفيف نقي.'),('Glossy dark brown.','بني غامق لامع.'),('Intense meat.','طعم لحم مركز.'),('Celery.','الكرفس.'),('Over-reducing to glue; salt early.','اختزال لزج أو تمليح مبكر.'),('Season at the end.','تبّل في النهاية.'),('Around, not over, crisp items.','حول المقرمش لا فوقه.')),
 M('SAU-011','Pan Gravy','جريفي',('Gravy','جريفي'),900,75,10,25,[('Roasting drippings and fat','رواسب ودهن التحمير',60),('Flour','دقيق',50),('Stock','مرق',1100,'ml'),('Salt and pepper','ملح وفلفل',7)],
  [('Keep measured fat; cook flour in it.','احتفظ بدهن مقاس واطهُ الدقيق فيه.'),('Whisk in stock, scraping.','أضف المرق مع فك الرواسب.'),('Simmer 15 minutes.','اغلِ 15 دقيقة.'),('Strain and season.','صفِّ وتبّل.')],
  ('Boil; hold ≥57°C.','غلي وحفظ 57°م أو أعلى.'),('Pourable, smooth.','تنسكب ناعمة.'),('Brown.','بني.'),('Roasted.','طعم التحمير.'),('Wheat; check stock.','القمح وتحقق من المرق.'),('Burnt drippings.','رواسب محروقة.'),('Drippings only from safely cooked meat.','الرواسب من لحم مطهو بأمان فقط.'),('With roast and mash.','مع المشويات والبطاطس المهروسة.')),
]
import content_sauces_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]

_OLD_QUIZ = [
 (('Béarnaise derives from:','البيارنيز مشتقة من:'),[('Hollandaise family','عائلة الهولنديز'),('Espagnole','إسبانيول'),('Béchamel','بشاميل')],0,('A yolk-butter emulsion with a tarragon reduction.','مستحلب صفار وزبدة باختزال الطرخون.')),
 (('A liaison must not:','اللييزون يجب ألا:'),[('Be tempered','يعدل حرارته'),('Boil','يغلي'),('Contain cream','يحتوي كريمة')],1,('The yolks curdle.','الصفار يتخثر.')),
 (('A gastrique is:','الجاستريك هو:'),[('Caramel or sugar with vinegar','كراميل أو سكر مع خل'),('A butter sauce','صلصة زبدة'),('A roux','رو')],0,('Sweet-sour balance.','توازن حلو حامض.')),
 (('Leftover hollandaise at the end of service:','الهولنديز المتبقية بنهاية الخدمة:'),[('Refrigerate for tomorrow','تبرد للغد'),('Add to a new batch','تضاف لدفعة جديدة'),('Discard','يتخلص منها')],2,('Time-controlled egg sauce.','صلصة بيض محكومة بالوقت.')),
]
_DISTRACTOR = [('Velouté','فيلوتيه'),('Be seasoned','يُتبَّل'),('A cold emulsion','مستحلب بارد'),('Reheat and serve tomorrow','تسخن وتقدم غدًا')]

def _build_quiz():
    base = []
    for (q, opts, ans, why), d in zip(_OLD_QUIZ, _DISTRACTOR):
        base.append((q, opts[ans], [o for i, o in enumerate(opts) if i != ans] + [d], why))
    base += list(X.EXTRA_QUIZ)
    out = []
    for n, (q, correct, others, why) in enumerate(base):
        pos = (n * 3 + 1) % 4           # balanced, non-sequential: 1,0,3,2,1,0,3,2 ...
        out.append((q, others[:pos] + [correct] + others[pos:], pos, why))
    return out

QUIZ = _build_quiz()
assert len(QUIZ) == 12 and all(len(o) == 4 for _, o, _, _ in QUIZ)

CHECKLIST = [('Produces the five mother sauces to standard','ينتج الصلصات الأم الخمس بالمعيار'),('Chooses a thickener and dose','يختار المكثف وجرعته'),('Makes and rescues an emulsion','يصنع مستحلبًا وينقذه'),('Applies time and temperature control to sauces','يطبق ضبط الوقت والحرارة على الصلصات')]
REFS = [('Peterson, J. (2017). <i>Sauces: Classical and Contemporary Sauce Making</i>, 4th ed. Houghton Mifflin Harcourt.',None),('Escoffier, A. (1903). <i>Le Guide Culinaire</i>.',None),
        ('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('U.S. FDA. <i>Food Code 2026</i>.','https://www.fda.gov/media/194741/download?attachment')]
REFS += X.EXTRA_REFS
