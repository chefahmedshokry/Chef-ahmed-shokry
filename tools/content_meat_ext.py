"""Phase P2 expansion of Section 05 (Meat, Poultry & Game). Adds to existing chapters; nothing is removed
except the unsourced shelf-life figures, which are replaced by sourced ones (see PR).
Sources checked: FDA Food Code 2026 (§§3-401.11, 3-501.13 to 3-501.19, 3-502.11/.12, 3-603.11) and
USDA FoodSafety.gov Cold Food Storage Chart (refrigerator at 4°C/40°F or below)."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from content_safety_ext import objectives, mistakes, advice

OBJ, EXT = {}, {}

OBJ['anatomy'] = objectives(
    ('Describe muscle, collagen, elastin and fat and how each responds to heat.', 'وصف العضلة والكولاجين والإيلاستين والدهن واستجابة كل منها للحرارة.'),
    ('Match muscle use to the cooking method.', 'مطابقة عمل العضلة بطريقة الطهي.'),
    ('Slice cooked meat correctly and explain colour changes.', 'تشريح اللحم المطهو بصورة صحيحة وتفسير تغيرات اللون.'))
EXT['anatomy'] = (
    H('Terminology', 'المصطلحات') +
    TABLE([('English', 'الإنجليزية'), ('Arabic', 'العربية'), ('Meaning', 'المعنى')], [
        [('Marbling', 'Marbling'), ('التعريق',), ('Intramuscular fat that melts and adds juiciness and flavour', 'دهن بين الألياف يذوب فيضيف عصارة ونكهة')],
        [('Silverskin', 'Silverskin'), ('الغشاء الفضي',), ('Elastin-rich membrane; remove before cooking', 'غشاء غني بالإيلاستين يُزال قبل الطهي')],
        [('Myoglobin', 'Myoglobin'), ('الميوغلوبين',), ('Muscle pigment that carries oxygen and gives meat its colour', 'صبغة العضلة الناقلة للأكسجين وتعطي اللحم لونه')],
        [('Grain', 'Grain'), ('اتجاه الألياف',), ('Direction of the muscle fibres', 'اتجاه ألياف العضلة')],
    ]) +
    P('Fresh meat is purple-red inside a vacuum pack, turns bright red when exposed to oxygen and gradually browns as the pigment oxidises. Brown alone does not prove spoilage; smell, slime and the date decide.',
      'اللحم الطازج أحمر مائل للبنفسجي داخل التفريغ، ويصير أحمر زاهيًا عند ملامسة الأكسجين، ثم يتحول تدريجيًا إلى البني بأكسدة الصبغة. البني وحده لا يثبت الفساد؛ الرائحة واللزوجة والتاريخ هي الحاكم.') +
    mistakes(('Slicing with the grain, which gives stringy slices.', 'التشريح مع اتجاه الألياف فتصبح الشرائح ليفية.'),
             ('Cooking a collagen-rich cut quickly and calling it tough.', 'طهي قطعية غنية بالكولاجين سريعًا ثم وصفها بالقاسية.')) +
    advice('teach each new commis to find the grain on a cooked piece before slicing it; it is the single most visible skill on the plate.',
           'درّب كل كوميه جديد على إيجاد اتجاه الألياف في القطعة المطهوة قبل تشريحها؛ فهي أوضح مهارة في الطبق.'))

OBJ['cuts'] = objectives(
    ('Name primal and secondary cuts and place them on the animal.', 'تسمية القطعيات الرئيسية والفرعية وتحديد موضعها في الذبيحة.'),
    ('Choose a cooking method suited to each cut.', 'اختيار طريقة طهي مناسبة لكل قطعية.'))
EXT['cuts'] = (
    H('Practical application: match cut to method', 'تطبيق عملي: مطابقة القطعية بالطريقة') +
    TABLE([('Muscle use', 'عمل العضلة'), ('Examples', 'أمثلة'), ('Suitable method', 'الطريقة المناسبة')], [
        [('Hard-working, high collagen', 'كثيرة العمل غنية بالكولاجين'), ('Shin, neck, shoulder, brisket', 'الموزة والرقبة والكتف والصدر'), ('Braise, stew, slow roast', 'طهي مغطى بالمرق أو يخني أو تحمير بطيء')],
        [('Little-used, tender', 'قليلة العمل طرية'), ('Tenderloin, striploin, ribeye', 'الفيليه والسترلوين والريب آي'), ('Grill, pan-sear, quick roast', 'شوي أو تشويح أو تحمير سريع')],
        [('Trim and bones', 'القصاصات والعظام'), ('Trim, bones, fat', 'القصاصات والعظام والدهن'), ('Stock, mince (cook through), rendering', 'مرق وفرم (يطهى تمامًا) وتذويب الدهن')],
    ]) +
    mistakes(('Buying prime cuts for a braise: you pay for tenderness the method does not use.', 'شراء قطعيات فاخرة للطهي المغطى: تدفع ثمن طراوة لا تستفيد منها الطريقة.')) +
    advice('write the cut, the method and the target yield on every recipe card, so purchasing and the kitchen agree.',
           'اكتب القطعية والطريقة والعائد المستهدف على كل بطاقة وصفة ليتفق الشراء والمطبخ.'))

OBJ['poultry-game'] = objectives(
    ('Handle poultry safely and cook it to the FDA reference.', 'تداول الدواجن بأمان وطهيها وفق مرجع FDA.'),
    ('Apply species-specific techniques to chicken, duck, turkey, quail and game.', 'تطبيق تقنيات خاصة بكل نوع: الدجاج والبط والديك الرومي والسمان والطرائد.'),
    ('Label and segregate non-halal items.', 'وسم غير الحلال وفصله.'))
EXT['poultry-game'] = (
    H('Poultry food safety', 'سلامة الدواجن') +
    UL(('Cook to 74°C instantaneous (FDA Food Code §3-401.11(A)(3)); stuffed items also 74°C.', 'اطهُ حتى 74°م لحظيًا (قانون FDA البند 3-401.11(A)(3))؛ وكذلك الأغذية المحشوة.'),
       ('Raw poultry is the usual <i>Salmonella</i> and <i>Campylobacter</i> source: store it lowest, use dedicated equipment, do not wash it, and clean and sanitize everything it touched.', 'الدواجن النيئة مصدر معتاد لـ<i>Salmonella</i> و<i>Campylobacter</i>: خزّنها في الأسفل واستخدم أدوات مخصصة ولا تغسلها ونظّف وطهّر كل ما لامسته.'),
       ('Probe the thickest part of the thigh and the breast, not touching bone.', 'قِس أسمك جزء من الفخذ والصدر دون لمس العظم.'),
       ('Game must come from a legal, approved, traceable supplier.', 'الطرائد من مورد قانوني معتمد قابل للتتبع فقط.')) +
    mistakes(('Judging poultry done by juice colour alone.', 'الحكم على نضج الدواجن بلون العصارة وحدها.'),
             ('Stuffing a bird loosely and cooking the stuffing by time only.', 'حشو الطائر ثم الحكم على الحشوة بالوقت دون قياس.'),
             ('Using the same tongs for raw and cooked pieces.', 'استخدام الملقط نفسه للقطع النيئة والمطهوة.')) +
    advice('portion and cook legs and breasts as separate items when the kitchen needs both texture and safety; the thigh tolerates a higher final temperature.',
           'اطهُ الأوراك والصدور كصنفين منفصلين حين يلزم النسيج والسلامة معًا؛ فالفخذ يتحمل حرارة نهائية أعلى.'))

OBJ['butchery'] = objectives(
    ('Break down and portion meat safely, in a controlled temperature.', 'تقطيع اللحم وتقسيمه بأمان وفي حرارة مضبوطة.'),
    ('Calculate and record the butcher yield.', 'حساب عائد الجزارة وتسجيله.'))
EXT['butchery'] = (
    H('Practical application: butcher test', 'تطبيق عملي: اختبار الجزارة') +
    TABLE([('Item', 'البند'), ('Example weight (kg)', 'وزن مثال (كجم)'), ('% of purchase', 'النسبة من الشراء')], [
        [('Purchase weight (as-purchased)', 'وزن الشراء'), '10.0', '100%'],
        [('Usable trimmed meat', 'اللحم الصالح المشذب'), '7.2', '72%'],
        [('Bone', 'العظم'), '1.8', '18%'],
        [('Fat and silverskin', 'الدهن والغشاء الفضي'), '0.8', '8%'],
        [('Loss (moisture, handling)', 'الفاقد (رطوبة وتداول)'), '0.2', '2%'],
    ]) +
    P('The figures are an illustration of the method, not norms; weigh your own deliveries. Cost per usable kg = purchase cost ÷ usable weight (for example 10 kg at 300 = 3,000; 3,000 ÷ 7.2 = 416.67 per usable kg).',
      'الأرقام توضيح للطريقة وليست معايير؛ زن توريداتك أنت. تكلفة الكيلو الصالح = تكلفة الشراء ÷ الوزن الصالح (مثلًا 10 كجم بسعر 300 = 3,000؛ 3,000 ÷ 7.2 = 416.67 للكيلو الصالح).') +
    mistakes(('Leaving a whole primal on the bench for an hour.', 'ترك قطعية كاملة على الطاولة ساعة.'),
             ('Cutting raw poultry and red meat on the same board without cleaning between.', 'تقطيع الدواجن واللحم الأحمر النيئ على اللوح نفسه دون تنظيف بينهما.')) +
    advice('keep a sharp-knife and board routine: sharpen at set times, and change gloves and boards when species change.',
           'اعتمد روتينًا للسكاكين الحادة والألواح: سنّ في مواعيد ثابتة وبدّل القفازات والألواح عند تغيير النوع.'))

OBJ['preparation'] = objectives(
    ('Compare wet aging, dry aging, marinating, brining and tenderising.', 'المقارنة بين التعتيق الرطب والجاف والتتبيل والنقع الملحي والتطرية.'),
    ('Apply food safety controls to each preparation technique.', 'تطبيق ضوابط السلامة على كل تقنية تحضير.'))
EXT['preparation'] = (
    NOTE('<b>Note on figures:</b> brine strength, brining times and dry-brine percentages in the table are culinary practice ranges, not regulatory limits. Test and record them for your own product and equipment.',
         '<b>ملاحظة على الأرقام:</b> نسب المحلول الملحي وأزمنة النقع ونسب التمليح الجاف في الجدول نطاقات ممارسة طهوية وليست حدودًا تنظيمية. اختبرها وسجّلها لمنتجك ومعداتك.') +
    H('Safety of mechanically tenderised and injected meat', 'سلامة اللحم المطرى ميكانيكيًا أو المحقون') +
    P('Piercing, injecting or needling can push surface bacteria into the centre. Treat the product as non-intact and cook it to the minced-meat reference (FDA: 68°C for 17 s, §3-401.11(A)(2)). Label it for guests who order steak “pink”.',
      'الثقب أو الحقن أو الوخز قد يدفع بكتيريا السطح إلى المركز. عامل المنتج كغير سليم واطهُه وفق مرجع المفروم (FDA: 68°م لمدة 17 ثانية، البند 3-401.11(A)(2)). ونبّه الضيوف الذين يطلبون الشريحة «وردية».') +
    mistakes(('Dry-aging in a general-purpose cold room.', 'التعتيق الجاف في غرفة تبريد عامة.'),
             ('Reusing raw marinade as a sauce without boiling.', 'إعادة استخدام التتبيلة النيئة صلصة دون غلي.'),
             ('Marinating at room temperature to “speed it up”.', 'التتبيل في حرارة الغرفة «للتسريع».')) +
    advice('write the brining or aging method as a recipe with time, temperature, weight and a date label; treat it as a production process, not an improvisation.',
           'اكتب طريقة النقع أو التعتيق كوصفة بزمن وحرارة ووزن وملصق تاريخ؛ فهي عملية إنتاج لا ارتجال.'))

OBJ['science'] = objectives(
    ('Explain protein denaturation, collagen conversion and the Maillard reaction in kitchen terms.', 'شرح دنترة البروتين وتحول الكولاجين وتفاعل ميلارد بمصطلحات المطبخ.'),
    ('Use time, temperature and moisture to control tenderness and juiciness.', 'استخدام الزمن والحرارة والرطوبة للتحكم في الطراوة والعصارة.'))
EXT['science'] = (
    H('Applying the science', 'تطبيق العلم') +
    TABLE([('Goal', 'الهدف'), ('Technique', 'التقنية'), ('Why', 'السبب')], [
        [('Juicy tender steak', 'شريحة طرية عصيرية'), ('Quick high heat, rest, slice against the grain', 'حرارة عالية سريعة وراحة وتشريح عكس الألياف'), ('Stops before actin squeezes out much juice', 'يتوقف قبل أن يعصر الأكتين عصارة كثيرة')],
        [('Tender braised shin', 'موزة مطهوة طرية'), ('Long, gentle moist heat', 'حرارة رطبة لطيفة طويلة'), ('Gives collagen time to convert to gelatin', 'يعطي الكولاجين وقتًا ليتحول إلى جيلاتين')],
        [('Brown crust', 'قشرة بنية'), ('Dry surface, hot pan, no crowding', 'سطح جاف ومقلاة ساخنة دون ازدحام'), ('Surface water must evaporate before browning starts', 'يجب تبخر ماء السطح قبل بدء التحمير')],
    ]) +
    mistakes(('Moving meat constantly in the pan so it never browns.', 'تحريك اللحم باستمرار فلا يتحمر.'),
             ('Salting wet meat and searing at once, which steams it.', 'تمليح لحم مبلل وتشويحه فورًا فيتبخر.')) +
    advice('pat meat dry before searing; a dry surface is the cheapest improvement in crust.',
           'جفف اللحم قبل التشويح؛ فالسطح الجاف أرخص تحسين للقشرة.'))

OBJ['methods'] = objectives(
    ('Choose and execute roasting, grilling, searing, braising, stewing and sous vide.', 'اختيار وتنفيذ التحمير والشوي والتشويح والطهي المغطى واليخني والسو فيد.'),
    ('Apply HACCP controls to sous vide and cook-chill.', 'تطبيق ضوابط الهاسب على السو فيد والتبريد بعد الطهي.'))
EXT['methods'] = (
    NOTE('<b>Note on figures:</b> oven and pan temperatures in the table are typical culinary ranges; adjust to your equipment and product.',
         '<b>ملاحظة على الأرقام:</b> حرارة الفرن والمقلاة في الجدول نطاقات طهوية معتادة؛ عدّلها حسب معداتك ومنتجك.') +
    H('Sous vide and cook-chill: regulatory points (FDA Food Code §3-502.12)', 'السو فيد والتبريد بعد الطهي: نقاط تنظيمية (البند 3-502.12)') +
    UL(('Reduced-oxygen packaging of TCS food needs a HACCP plan; for cook-chill and sous vide the plan goes to the regulatory authority before implementation.', 'تغليف الأغذية TCS بنقص الأكسجين يحتاج خطة هاسب؛ وللتبريد بعد الطهي والسو فيد تُقدَّم الخطة للجهة الرقابية قبل التطبيق.'),
       ('Cook, seal, cool to 5°C in the package, then to 1°C within 48 hours. Then hold at 5°C or below for up to 7 days, hold frozen, or use within 30 days of packaging as the code specifies.', 'اطهُ وأحكم الإغلاق وبرّد إلى 5°م داخل العبوة ثم إلى 1°م خلال 48 ساعة. ثم احفظ عند 5°م أو أقل حتى 7 أيام أو مجمدًا أو استخدمه خلال 30 يومًا من التعبئة كما ينص القانون.'),
       ('Electronic time/temperature monitoring and records kept at least 6 months are required for the refrigerated option.', 'يلزم مراقبة إلكترونية للزمن والحرارة وسجلات لستة أشهر على الأقل لخيار التبريد.'),
       ('Local law may differ: confirm the adopted code before offering sous vide.', 'قد يختلف القانون المحلي: تأكد من القانون المعتمد قبل تقديم السو فيد.')) +
    mistakes(('Cooking sous vide without a validated time for the thickness.', 'الطهي بالسو فيد دون زمن متحقق منه للسمك.'),
             ('Crowding the pan so the meat steams.', 'ازدحام المقلاة فيتبخر اللحم.'),
             ('Braising at a boil, which toughens the meat.', 'الطهي المغطى على غليان فيقسو اللحم.')) +
    advice('for every method, write the finishing core temperature on the recipe card, and probe at the thickest point.',
           'اكتب حرارة القلب النهائية على بطاقة الوصفة لكل طريقة، وقِس عند أسمك نقطة.'))

OBJ['doneness'] = objectives(
    ('Relate culinary doneness to the legal and safety limits.', 'ربط درجات النضج الطهوية بالحدود القانونية وحدود السلامة.'),
    ('Predict carryover and plan resting.', 'توقع الحرارة المتبقية والتخطيط للراحة.'))
EXT['doneness'] = (
    H('Undercooked service (FDA Food Code §3-401.11(C)–(D), §3-603.11)', 'التقديم غير تام الطهي') +
    P('Serving animal food raw or undercooked on guest request is allowed only under the code’s conditions, including a written consumer advisory, and not for highly susceptible populations. The advisory can describe the item (for example “raw oysters”) or mark it with an asterisk and a footnote that raw or undercooked animal foods may increase the risk of foodborne illness.',
      'يجوز تقديم الأغذية الحيوانية نيئة أو غير تامة الطهي بطلب الضيف بشروط القانون فقط ومنها تنبيه مكتوب للمستهلك، ولا يُقدَّم للفئات شديدة التأثر. ويمكن أن يصف التنبيه الصنف (مثل «محار نيئ») أو يضع نجمة وحاشية بأن الأغذية الحيوانية النيئة أو غير تامة الطهي قد تزيد خطر الأمراض.') +
    H('Practical application: planning a roast', 'تطبيق عملي: التخطيط لقطعة تحمير') +
    P('A large roast to finish at 57°C core: with about 5°C carryover, remove it near 52°C, rest 15–30 minutes, and re-probe before carving. Record the real carryover for your oven and size.',
      'قطعة تحمير كبيرة تنتهي عند 57°م في القلب: مع نحو 5°م حرارة متبقية أخرجها قرابة 52°م وأرحها 15–30 دقيقة وأعد القياس قبل التشريح. سجّل الحرارة المتبقية الفعلية لفرنك وحجمك.') +
    mistakes(('Serving minced meat pink because the steak was pink.', 'تقديم المفروم ورديًا لأن الشريحة كانت وردية.'),
             ('Probing once and not rechecking after rest.', 'القياس مرة واحدة دون إعادته بعد الراحة.'),
             ('Cutting immediately and losing juice on the board.', 'التقطيع فورًا وضياع العصارة على اللوح.')) +
    advice('state the doneness policy for guests on the menu or in training: what you will cook to order, and what you will not.',
           'اذكر سياسة النضج للضيوف في القائمة أو التدريب: ما تطهوه حسب الطلب وما لا تطهوه.'))

OBJ['safety-yield'] = objectives(
    ('Apply receiving, storage, thawing and date-marking rules to meat.', 'تطبيق قواعد الاستلام والتخزين والإذابة وتعليم التواريخ على اللحوم.'),
    ('Calculate cooking yield and portion cost.', 'حساب عائد الطهي وتكلفة الحصة.'))
EXT['safety-yield'] = (
    H('Refrigerator storage reference (USDA, at 4°C / 40°F or below)', 'مرجع التخزين المبرد (USDA، عند 4°م أو أقل)') +
    TABLE([('Raw product', 'المنتج النيئ'), ('Refrigerator', 'الثلاجة'), ('Freezer (quality)', 'المجمد (للجودة)')], [
        [('Ground meat and poultry', 'اللحم والدواجن المفرومة'), ('1–2 days', 'يوم إلى يومين'), ('3–4 months', '3–4 أشهر')],
        [('Steaks, chops, roasts (beef, veal, lamb, pork)', 'الشرائح والقطع والتحمير'), ('3–5 days', '3–5 أيام'), ('4–12 months', '4–12 شهرًا')],
        [('Fresh poultry, whole or pieces', 'الدواجن الطازجة كاملة أو قطع'), ('1–2 days', 'يوم إلى يومين'), ('9 months to 1 year', '9 أشهر إلى سنة')],
        [('Cooked meat or poultry', 'اللحم أو الدواجن المطهوة'), ('3–4 days (consumer guidance)', '3–4 أيام (إرشاد للمستهلك)'), ('—', '—')],
    ]) +
    P('These are consumer guidance from USDA/FoodSafety.gov. In a professional kitchen, date-mark under the FDA Food Code (§3-501.17): ready-to-eat TCS food prepared on site and held more than 24 hours at 5°C or below may be kept up to 7 days, with the preparation day as Day 1. Your HACCP plan or a validated shelf life may set a shorter period; never extend it.',
      'هذه إرشادات للمستهلك من USDA/FoodSafety.gov. في المطبخ المهني علّم التواريخ وفق قانون FDA (البند 3-501.17): الغذاء الجاهز TCS المحضر في الموقع والمحفوظ أكثر من 24 ساعة عند 5°م أو أقل يُحفظ حتى 7 أيام ويُحتسب يوم التحضير اليوم الأول. وقد تحدد خطة الهاسب أو صلاحية متحقق منها مدة أقصر؛ ولا تمدّدها أبدًا.') +
    H('Worked yield example', 'مثال عائد محسوب') +
    P('2.0 kg trimmed shin braised to 1.3 kg cooked: yield = 1.3 ÷ 2.0 × 100 = 65%. If trimmed shin costs 400 per kg, cost per cooked kg = 400 ÷ 0.65 = 615.38.',
      'موزة مشذبة 2.0 كجم بعد الطهي 1.3 كجم: العائد = 1.3 ÷ 2.0 × 100 = 65%. إن كانت تكلفة الكيلو المشذب 400 فتكلفة الكيلو المطهو = 400 ÷ 0.65 = 615.38.') +
    mistakes(('Costing on as-purchased weight, ignoring trim and cooking loss.', 'التكلفة على وزن الشراء مع إهمال التشذيب وفاقد الطهي.'),
             ('Storing raw meat above cooked food.', 'تخزين اللحم النيئ فوق المطهو.')) +
    advice('test your own yield on every important cut and review it when the supplier or the cooking method changes.',
           'اختبر عائدك الفعلي لكل قطعية مهمة وراجعه عند تغيير المورد أو طريقة الطهي.'))

OBJ['troubleshooting'] = objectives(('Diagnose common quality defects and name the corrective action.', 'تشخيص عيوب الجودة الشائعة وتحديد الإجراء التصحيحي.'),)

EXTRA_QUIZ = [
 (('How long may raw ground meat stay in the refrigerator (USDA consumer guidance)?', 'كم تبقى اللحوم المفرومة النيئة في الثلاجة (إرشاد USDA للمستهلك)؟'),
  ('1–2 days', 'يوم إلى يومين'), [('3–5 days', '3–5 أيام'), ('7 days', '7 أيام'), ('10 days', '10 أيام')],
  ('Steaks and roasts are 3–5 days.', 'والشرائح والقطع 3–5 أيام.')),
 (('Which item needs 74°C instantaneous under the FDA Food Code?', 'أي صنف يحتاج 74°م لحظيًا في قانون FDA؟'),
  ('Poultry and stuffed foods', 'الدواجن والأغذية المحشوة'), [('Intact beef steak', 'شريحة بقري سليمة'), ('Minced beef', 'بقري مفروم'), ('Intact lamb', 'ضأن سليم')],
  ('Minced is 68°C for 17 s; intact meat 63°C for 15 s.', 'المفروم 68°م لمدة 17 ثانية والسليم 63°م لمدة 15 ثانية.')),
 (('A steak has been needle-tenderised. Cook it to the standard for:', 'شريحة تمت تطريتها بالإبر. اطهها وفق معيار:'),
  ('Minced / non-intact meat (68°C for 17 s)', 'المفروم / غير السليم (68°م لمدة 17 ثانية)'), [('Intact meat (63°C for 15 s)', 'السليم (63°م لمدة 15 ثانية)'), ('Rare, at 50°C', 'نادر عند 50°م'), ('Any, if seared', 'أي معيار إن شُوّيت')],
  ('Needling can carry surface bacteria inward.', 'الوخز قد ينقل بكتيريا السطح للداخل.')),
 (('A cook-chill or sous vide programme without a variance requires:', 'برنامج تبريد بعد الطهي أو سو فيد بلا استثناء يتطلب:'),
  ('A HACCP plan submitted to the regulator before implementation', 'خطة هاسب تُقدَّم للجهة الرقابية قبل التطبيق'), [('Only a verbal approval', 'موافقة شفهية فقط'), ('Nothing if the bags are sealed', 'لا شيء إن كانت الأكياس مغلقة'), ('A thicker bag', 'كيس أسمك')],
  ('§3-502.12 also sets cooling and shelf-life criteria.', 'والبند 3-502.12 يضع أيضًا معايير للتبريد والصلاحية.')),
 (('Where may meat be dry-aged?', 'أين يجوز تعتيق اللحم جافًا؟'),
  ('In a dedicated chamber with controlled temperature, humidity and airflow', 'في غرفة مخصصة بحرارة ورطوبة وتهوية مضبوطة'), [('In the general cold room', 'في غرفة التبريد العامة'), ('On the bench', 'على الطاولة'), ('In the freezer', 'في المجمد')],
  ('It needs a validated plan.', 'تحتاج خطة متحقق منها.')),
 (('An acidic marinade mainly affects:', 'التتبيلة الحمضية تؤثر أساسًا في:'),
  ('The surface of the meat', 'سطح اللحم'), [('The whole centre', 'المركز كله'), ('The bone', 'العظم'), ('Nothing', 'لا شيء')],
  ('Penetration is shallow.', 'الاختراق ضحل.')),
 (('A large roast should finish at 57°C. With about 5°C carryover, remove it near:', 'قطعة تحمير كبيرة تنتهي عند 57°م. مع نحو 5°م حرارة متبقية أخرجها قرابة:'),
  ('52°C', '52°م'), [('57°C', '57°م'), ('62°C', '62°م'), ('45°C', '45°م')],
  ('Record the real carryover for your oven and size.', 'سجّل الحرارة المتبقية الفعلية لفرنك وحجمك.')),
 (('2.0 kg of trimmed shin gives 1.3 kg cooked. The cooking yield is:', '2.0 كجم موزة مشذبة أعطت 1.3 كجم مطهوة. عائد الطهي:'),
  ('65%', '65%'), [('35%', '35%'), ('85%', '85%'), ('154%', '154%')],
  ('Cooked weight ÷ raw trimmed weight × 100.', 'الوزن المطهو ÷ النيئ المشذب × 100.')),
 (('For duck breast, the usual technique for the skin is to:', 'تقنية جلد صدر البط المعتادة:'),
  ('Score it and render the fat slowly', 'تشريطه وتذويب الدهن ببطء'), [('Remove it', 'نزعه'), ('Sear on very high heat at once', 'تشويحه فورًا على حرارة عالية جدًا'), ('Boil it first', 'غليه أولًا')],
  ('Slow rendering gives crisp skin and less fat.', 'التذويب البطيء يعطي جلدًا مقرمشًا ودهنًا أقل.')),
]

EXTRA_REFS = [
 ('U.S. Food and Drug Administration. <i>Food Code 2026</i> (published 30 September 2026): §§3-401.11, 3-501.13 to 3-501.19, 3-502.11, 3-502.12, 3-603.11.', 'https://www.fda.gov/media/194741/download?attachment'),
 ('FoodSafety.gov (USDA/HHS). <i>Cold Food Storage Charts</i> (refrigerator at 4°C / 40°F or below; freezer times are for quality).', 'https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts'),
]
