"""Phase P4 expansion of Section 02 (Sauces & Emulsions): the original hand-written page
(sauces-emulsions.html, 12 chapters, applied by tools/integrate_sauces.py) and the generated page
(sauces-advanced.html). Existing text is kept; blocks are added.
Verified in FDA Food Code 2026: 3-302.13 and 3-801.11 (pasteurised egg for raw-egg sauces),
3-501.14 (cooling), 3-403.11 (reheating), 3-501.16 and 3-501.19 (hot holding, time control)."""
from lib import t, P, H, UL, OL, NOTE, TABLE
from content_safety_ext import objectives, mistakes, advice

# ======================================================= original page: 12 chapters (EN html, AR html)
def li(items, i):
    return ''.join('<li>' + x[i] + '</li>' for x in items)

def block(objs, body, miss, rec):
    """Return (EN, AR) HTML strings. objs/miss: lists of (en, ar). body: list of (en_html, ar_html). rec: (en, ar)."""
    out = []
    for i, (lo, lm, lr) in enumerate((('Learning objectives', 'Common mistakes', 'Professional recommendation'),
                                      ('أهداف التعلم', 'الأخطاء الشائعة', 'توصية مهنية'))):
        s = f'<h3>{lo}</h3><ul>{li(objs, i)}</ul>'
        s += ''.join(b[i] for b in body)
        s += f'<h3>{lm}</h3><ul>{li(miss, i)}</ul>'
        s += f'<div class="callout"><b>{lr}:</b> {rec[i]}</div>'
        out.append(s)
    return tuple(out)

def tbl(head, rows):
    """head: list of (en, ar); rows: list of lists of (en, ar). Returns (EN, AR) table html."""
    res = []
    for i in (0, 1):
        h = ''.join(f'<th>{c[i]}</th>' for c in head)
        r = ''.join('<tr>' + ''.join(f'<td>{c[i]}</td>' for c in row) + '</tr>' for row in rows)
        res.append(f'<table><tr>{h}</tr>{r}</table>')
    return tuple(res)

def sec(title, en, ar):
    return (f'<h3>{title[0]}</h3>{en}', f'<h3>{title[1]}</h3>{ar}')

ORIG = {}

ORIG[1] = block(
    [('Define a sauce by its function: moisture, flavour, richness, acidity, contrast and cohesion.', 'تعريف الصلصة بوظيفتها: الرطوبة والنكهة والدسامة والحموضة والتباين والترابط.'),
     ('Balance flavour, texture, intensity, temperature and appearance.', 'موازنة النكهة والقوام والشدة والحرارة والمظهر.'),
     ('Choose a sauce that supports the main ingredient.', 'اختيار صلصة تدعم المكوّن الرئيسي.')],
    [sec(('Practical application: pairing', 'تطبيق عملي: الاقتران'),
         '<p>Rich, fatty food (duck, lamb shoulder) pairs with acid and sharpness (gastrique, verjus, chimichurri); lean, delicate food (poached white fish) pairs with butter-based or light sauces; starchy, neutral food accepts rich or spicy sauces. Taste the sauce with the food, at service temperature.</p>',
         '<p>الطعام الغني الدهني (البط وكتف الضأن) يقترن بالحموضة والحدة (جاستريك أو عصير عنب حامض أو تشيمي تشوري)؛ والطعام الخفيف قليل الدهن (سمك أبيض مسلوق) يقترن بصلصات الزبدة أو الخفيفة؛ والنشويات المحايدة تقبل الصلصات الغنية أو الحارة. تذوّق الصلصة مع الطعام وبحرارة التقديم.</p>')],
    [('Over-powering the main ingredient with sauce.', 'طغيان الصلصة على المكوّن الرئيسي.'), ('Tasting at the wrong temperature and seasoning too heavily.', 'التذوق بحرارة غير مناسبة والمبالغة في التتبيل.'), ('No clear purpose for the sauce on the plate.', 'غياب غرض واضح للصلصة في الطبق.')],
    ('Taste every sauce with a spoon of the actual dish, not alone.', 'تذوّق كل صلصة مع ملعقة من الطبق الفعلي لا منفردة.'))

ORIG[2] = block(
    [('Name the five classical mother sauces and their bases and thickeners.', 'تسمية الصلصات الأم الكلاسيكية الخمس وقواعدها ومكثفاتها.'),
     ('Derive standard small sauces from each mother sauce.', 'اشتقاق الصلصات الصغيرة المعتادة من كل صلصة أم.'),
     ('Recognise egg, milk, wheat and fish allergens in derivatives.', 'التعرف على مسببات البيض والحليب والقمح والسمك في المشتقات.')],
    [tbl([('Mother sauce', 'الصلصة الأم'), ('Base and thickener', 'الأساس والمكثف'), ('Example derivatives', 'أمثلة مشتقات'), ('Main allergens', 'أهم المسببات')],
         [[('Béchamel', 'بشاميل'), ('Milk, white roux', 'حليب وروكس أبيض'), ('Mornay, soubise', 'مورناي وسوبيز'), ('Milk, wheat; cheese adds milk', 'حليب وقمح؛ والجبن يضيف حليبًا')],
          [('Velouté', 'فيلوتيه'), ('White stock, blond roux', 'مرق أبيض وروكس أشقر'), ('Suprême, allemande', 'سوپريم وألمان'), ('Wheat; egg and milk in finished derivatives', 'قمح؛ وبيض وحليب في المشتقات')],
          [('Espagnole / demi-glace', 'إسبانيول / ديمي جلاس'), ('Brown stock, brown roux, tomato', 'مرق بني وروكس بني وطماطم'), ('Robert, bordelaise', 'روبير وبوردليز'), ('Wheat; celery; wine sulphites', 'قمح وكرفس وكبريتيت النبيذ')],
          [('Tomate', 'توماتي'), ('Tomato, aromatics', 'طماطم ونكهات'), ('Provençale, Creole styles', 'أنماط بروفنسال وكريول'), ('Check stock, pork and celery', 'افحص المرق ولحم الخنزير والكرفس')],
          [('Hollandaise', 'هولنديز'), ('Egg yolk, butter, acid', 'صفار البيض وزبدة وحمض'), ('Béarnaise, maltaise, mousseline', 'بيرنيز ومالتيز وموسلين'), ('Egg, milk', 'بيض وحليب')]])],
    [('Treating the mother sauces as fixed recipes rather than systems.', 'اعتبار الصلصات الأم وصفات جامدة لا أنظمة.'), ('Skipping the roux cooking stage, leaving a raw-flour taste.', 'تجاوز نضج الروكس فيبقى طعم الدقيق النيئ.'), ('Boiling a liaison after adding yolk and cream.', 'غلي الليزون بعد إضافة الصفار والكريمة.')],
    ('Teach the mother sauces as five thickening and emulsion systems; the derivatives then follow from the system.', 'درّس الصلصات الأم كخمسة أنظمة تكثيف واستحلاب؛ فتتبعها المشتقات.'))

ORIG[3] = block(
    [('Explain how fond, jus and reduction concentrate flavour.', 'شرح كيف يركز الفوند والجوس والاختزال النكهة.'),
     ('Reduce a liquid by measured volume and note the yield.', 'اختزال سائل بحجم محسوب وتسجيل العائد.')],
    [sec(('Practical application: measured reduction', 'تطبيق عملي: اختزال محسوب'),
         '<p>Record the starting volume and the target (for example 2.0 L reduced by half to 1.0 L, a yield of 50%). Skim during reduction, season only at the end because salt concentrates, and strain through a fine sieve. Cool and store following the cooling limits in the production chapter.</p>',
         '<p>سجّل الحجم الابتدائي والهدف (مثلًا 2.0 لتر يُختزل للنصف إلى 1.0 لتر أي عائد 50%). اغرف الرغوة أثناء الاختزال وتبّل في النهاية فقط لأن الملح يتركز، وصفِّ بمصفاة ناعمة. وبرّد وخزّن وفق حدود التبريد في فصل الإنتاج.</p>')],
    [('Salting before reducing, then over-salty sauce.', 'التمليح قبل الاختزال فتخرج الصلصة مالحة.'), ('Boiling hard so the sauce clouds and scorches.', 'الغلي الشديد فتتعكر الصلصة وتحترق.'), ('Not recording the volume, so results change each day.', 'عدم تسجيل الحجم فتتغير النتائج يوميًا.')],
    ('Reduce in a wide pan for speed and control; deglaze fond while it is still hot.', 'اختزل في مقلاة واسعة للسرعة والتحكم؛ وأذب الفوند وهو ساخن.'))

ORIG[4] = block(
    [('Compare roux, slurry, beurre manié, liaison, purée and reduction as thickeners.', 'المقارنة بين الروكس والمحلول النشوي والبور مانييه والليزون والهريس والاختزال كمكثفات.'),
     ('Choose a thickener for gluten-free or vegan service.', 'اختيار مكثف للخدمة الخالية من الجلوتين أو النباتية.')],
    [tbl([('Thickener', 'المكثف'), ('Use', 'الاستخدام'), ('Note', 'ملاحظة')],
         [[('Roux (equal weights fat and flour)', 'روكس (وزن متساوٍ من الدهن والدقيق)'), ('Mother sauces, gravies', 'الصلصات الأم والجريفي'), ('Contains wheat; darker roux thickens less', 'يحتوي قمحًا؛ والروكس الداكن أقل تكثيفًا')],
          [('Starch slurry (cornstarch, arrowroot)', 'محلول نشوي (نشا الذرة أو الأروروت)'), ('Quick finishing; gluten-free', 'تكثيف سريع؛ خالٍ من الجلوتين'), ('Cooks translucent; prolonged boiling or freezing can thin it', 'يصبح شفافًا؛ والغلي الطويل أو التجميد قد يخفف قوامه')],
          [('Beurre manié', 'بور مانييه'), ('Last-minute adjustment', 'تعديل في اللحظة الأخيرة'), ('Contains wheat and milk', 'يحتوي قمحًا وحليبًا')],
          [('Liaison (yolk and cream)', 'ليزون (صفار وكريمة)'), ('Finishing velouté-type sauces', 'إنهاء صلصات من نوع الفيلوتيه'), ('Temper; do not boil; egg and milk allergens', 'عدّل الحرارة تدريجيًا ولا تغلِ؛ مسببات البيض والحليب')],
          [('Vegetable purée', 'هريس خضار'), ('Rustic and plant-based sauces', 'صلصات ريفية ونباتية'), ('Check allergens and fibre texture', 'افحص المسببات وقوام الألياف')]])],
    [('Adding starch directly to hot liquid, which forms lumps.', 'إضافة النشا مباشرة لسائل ساخن فيتكتل.'), ('Under-cooking the roux or the starch.', 'عدم إنضاج الروكس أو النشا.'), ('Thickening before reducing, then over-thick sauce.', 'التكثيف قبل الاختزال فتصير الصلصة ثقيلة.')],
    ('Thicken a little under the target: starch continues to thicken as the sauce cools and rests.', 'ثخّن أقل من الهدف قليلًا؛ فالنشا يستمر في التكثيف مع التبريد.'))

ORIG[5] = block(
    [('Explain emulsion type, emulsifier and droplet size.', 'شرح نوع المستحلب والمستحلِب وحجم القطيرات.'),
     ('Apply the FDA rule for raw-egg sauces.', 'تطبيق قاعدة FDA للصلصات بالبيض النيئ.')],
    [sec(('Raw egg in emulsified sauces (FDA Food Code §3-302.13, §3-801.11)', 'البيض النيئ في الصلصات المستحلبة'),
         '<p>The FDA Food Code requires pasteurised eggs or egg products in foods such as Caesar salad, hollandaise or béarnaise sauce, mayonnaise and meringue, unless they are cooked as the code specifies. Highly susceptible populations (hospital, nursery, care homes) have the stricter rule in §3-801.11. Confirm the rule adopted where you operate.</p>',
         '<p>يشترط قانون FDA استخدام بيض مبستر أو منتجات بيض في أغذية مثل سلطة سيزر وصلصتي الهولنديز والبيرنيز والمايونيز والميرينج، ما لم تُطهَ كما يحدد القانون. وللفئات شديدة التأثر (المستشفيات والحضانات ودور الرعاية) قاعدة أشد في البند 3-801.11. تأكد من القاعدة المعتمدة في بلد التشغيل.</p>')],
    [('Adding the oil too fast, so the emulsion breaks.', 'إضافة الزيت بسرعة فينكسر المستحلب.'), ('Using cold, clumpy ingredients.', 'استخدام مكونات باردة متكتلة.'), ('Using shell eggs for a raw-egg sauce.', 'استخدام بيض بقشره في صلصة بيض نيئ.')],
    ('Start the oil drop by drop, then widen to a thin stream; keep a spoon of water or fresh yolk ready for rescue.', 'ابدأ بالزيت قطرة قطرة ثم خيطًا رفيعًا؛ وجهّز ملعقة ماء أو صفارًا جديدًا للإنقاذ.'))

ORIG[6] = block(
    [('Prepare hollandaise, béarnaise, mayonnaise, beurre blanc and vinaigrette.', 'تحضير الهولنديز والبيرنيز والمايونيز وبور بلان والفينيجريت.'),
     ('Separate preparation warmth from legal hot-holding limits.', 'التمييز بين دفء التحضير وحدود الحفظ الساخن القانونية.')],
    [sec(('Practical application: service plan', 'تطبيق عملي: خطة الخدمة'),
         '<p>Make hollandaise in small batches (for example 500 ml for a service), hold at 57°C or above in a covered, clean vessel under a time record, or use the written 4-hour time control, and discard leftovers. Never top up an old batch with a new one.</p>',
         '<p>حضّر الهولنديز دفعات صغيرة (مثلًا 500 مل للخدمة) واحفظها عند 57°م أو أكثر في وعاء نظيف مغطى مع سجل زمن، أو استخدم الضبط الزمني المكتوب لأربع ساعات، وتخلص من المتبقي. ولا تضف دفعة جديدة على قديمة.</p>')],
    [('Holding warm at 50°C “to keep the sauce stable”.', 'الحفظ دافئًا عند 50°م «لتبقى الصلصة ثابتة».'), ('Re-heating a cooled egg-butter sauce.', 'إعادة تسخين صلصة بيض وزبدة مبردة.'), ('Using too much heat when whisking yolks, scrambling them.', 'الحرارة الزائدة عند خفق الصفار فيتخثر.')],
    ('Make beurre blanc to order or in small batches; its stability window is narrow and so is the safe window.', 'حضّر البور بلان عند الطلب أو بدفعات صغيرة؛ فنافذة ثباته ضيقة وكذلك نافذة سلامته.'))

ORIG[7] = block(
    [('Describe gels, foams, spherification and plant-based thickening systems.', 'وصف الجل والرغوة والتكوير ونظم التكثيف النباتية.'),
     ('Handle hydrocolloids by weight with the safety precautions.', 'التعامل مع الهيدروكولويدات بالوزن مع احتياطات السلامة.')],
    [tbl([('Ingredient', 'المكوّن'), ('Behaviour', 'السلوك'), ('Practical note', 'ملاحظة عملية')],
         [[('Gelatin (animal)', 'جيلاتين (حيواني)'), ('Sets on chilling, melts when warm', 'يتماسك بالتبريد ويذوب بالدفء'), ('Animal-derived: not vegetarian; check the source for halal', 'ليس نباتيًا؛ تحقق من المصدر لأمر الحلال')],
          [('Agar (seaweed)', 'أغار (طحالب)'), ('Dissolve by boiling; sets on cooling', 'يذوب بالغلي ويتماسك بالتبريد'), ('Firmer, more heat-stable gel; plant-based', 'هلام أمتن وأكثر ثباتًا للحرارة؛ نباتي')],
          [('Xanthan gum', 'صمغ الزانثان'), ('Thickens hot or cold in small amounts', 'يثخن ساخنًا أو باردًا بكميات صغيرة'), ('Weigh to 0.01 g and test small batches', 'زن بدقة 0.01 جم وجرّب دفعات صغيرة')],
          [('Lecithin', 'ليسيثين'), ('Stabilises light foams', 'يثبت الرغاوي الخفيفة'), ('Often from soy: declare allergen', 'غالبًا من الصويا: أعلن المسبب')]])],
    [('Adding powders to liquid without dispersing, forming lumps.', 'إضافة المساحيق للسائل دون تفريق فتتكتل.'), ('Guessing quantities rather than weighing.', 'التخمين بدل الوزن.'), ('Not declaring soy or other allergens in modern systems.', 'عدم الإعلان عن الصويا وغيرها في الأنظمة الحديثة.')],
    ('Record the gram weight and the percentage of each hydrocolloid on the recipe card, and always test a small batch first.', 'سجّل وزن كل هيدروكولويد بالجرام ونسبته على بطاقة الوصفة، وجرّب دفعة صغيرة أولًا.'))

ORIG[8] = block(
    [('Recognise the flavour systems of major sauce traditions.', 'التعرف على نظم النكهة في تقاليد الصلصات الكبرى.'),
     ('Identify allergens and religious dietary issues in global sauces.', 'تحديد المسببات والاعتبارات الغذائية الدينية في الصلصات العالمية.')],
    [tbl([('Tradition', 'التقليد'), ('Typical base', 'القاعدة المعتادة'), ('Check for', 'افحص')],
         [[('Levantine and Egyptian (tahini, dukkah, shatta)', 'شامي ومصري (طحينة ودقة وشطة)'), ('Sesame, chilli, herbs, lemon, spices', 'سمسم وفلفل وأعشاب وليمون وتوابل'), ('Sesame, nuts', 'سمسم ومكسرات')],
          [('Asian (soy, fish sauce, oyster sauce)', 'آسيوي (صويا وصلصة السمك والمحار)'), ('Fermented, salty umami', 'مخمر مالح ذو أومامي'), ('Soy, wheat, fish, shellfish', 'صويا وقمح وسمك وقشريات')],
          [('Latin American (salsa, chimichurri)', 'أمريكا اللاتينية (سالسا وتشيمي تشوري)'), ('Chilli, herbs, vinegar', 'فلفل وأعشاب وخل'), ('Raw herbs and produce wash', 'أعشاب نيئة وغسل الخضار')],
          [('French wine sauces', 'صلصات النبيذ الفرنسية'), ('Wine, stock, butter', 'نبيذ ومرق وزبدة'), ('Alcohol and sulphites; offer alcohol-free versions', 'كحول وكبريتيت؛ وفّر نسخًا بلا كحول')]])],
    [('Substituting without matching the acid, salt and sweet balance.', 'الاستبدال دون مطابقة توازن الحموضة والملح والحلاوة.'), ('Serving wine-based sauces without informing the guest.', 'تقديم صلصات النبيذ دون إعلام الضيف.')],
    ('Keep an alcohol-free and a halal-clear version of each wine- or gelatin-based sauce on the recipe card.', 'احتفظ بنسخة بلا كحول وواضحة الحلال لكل صلصة قائمة على النبيذ أو الجيلاتين في بطاقة الوصفة.'))

ORIG[9] = block(
    [('Scale a sauce recipe by weight and calculate its yield.', 'توسيع وصفة صلصة بالوزن وحساب عائدها.'),
     ('Cost a sauce portion.', 'حساب تكلفة حصة الصلصة.')],
    [sec(('Worked example', 'مثال محسوب'),
         '<p>A reduction starts at 4.0 L and yields 1.6 L: yield = 1.6 ÷ 4.0 = 40%. Cost per litre of finished sauce = batch ingredient cost ÷ 1.6. If the batch costs 480, cost per litre = 300; a 50 ml portion costs 300 × 0.05 = 15. Figures are illustrative; use your own prices.</p>',
         '<p>اختزال يبدأ بـ 4.0 لتر وينتج 1.6 لتر: العائد = 1.6 ÷ 4.0 = 40%. تكلفة اللتر الجاهز = تكلفة مكونات الدفعة ÷ 1.6. إن كانت الدفعة 480 فتكلفة اللتر 300؛ وحصة 50 مل تكلف 300 × 0.05 = 15. الأرقام توضيحية فاستخدم أسعارك.</p>')],
    [('Scaling spices and salt linearly for very large batches without tasting.', 'توسيع التوابل والملح خطيًا في دفعات كبيرة دون تذوق.'), ('Costing on the raw volume rather than the finished yield.', 'حساب التكلفة على الحجم الخام لا العائد النهائي.')],
    ('Scale by weight, taste at each scale, and record the adjusted recipe as a new version.', 'وسّع بالوزن وتذوّق عند كل حجم وسجّل الوصفة المعدلة كإصدار جديد.'))

ORIG[10] = block(
    [('Diagnose lumps, splitting, thin or thick sauces and flavour faults.', 'تشخيص التكتل والانفصال والقوام الخفيف أو الثقيل وعيوب النكهة.'),
     ('Decide whether a failed sauce can be rescued safely.', 'تقرير إمكانية إنقاذ صلصة فاشلة بأمان.')],
    [sec(('Safety rule for rescue', 'قاعدة السلامة في الإنقاذ'),
         '<p>Rescuing a broken egg-butter sauce is acceptable only while the food is within its time and temperature limits and the sauce has not been held outside control. If the sauce has been in the temperature danger range beyond your plan limit, discard it rather than whisking it back together.</p>',
         '<p>إنقاذ صلصة بيض وزبدة منكسرة مقبول فقط ما دامت ضمن حدود الزمن والحرارة ولم تُحفظ خارج الضبط. وإن بقيت في مجال الخطر الحراري أكثر من حد خطتك فتخلص منها بدل إعادة خفقها.</p>')],
    [('Boiling a split sauce harder.', 'إغلاء صلصة منفصلة بقوة أكبر.'), ('Adding flour or starch to fix every problem.', 'إضافة الدقيق أو النشا لإصلاح كل مشكلة.'), ('Serving a rescued sauce without a taste and temperature check.', 'تقديم صلصة منقذة دون تذوق وقياس حرارة.')],
    ('Keep a rescue card by the station: what to add, in what order, and when to discard.', 'ضع بطاقة إنقاذ عند المحطة: ماذا تضيف وبأي ترتيب ومتى تتخلص.'))

ORIG[11] = block(
    [('Apply FDA limits to cooling, reheating and holding of sauces.', 'تطبيق حدود FDA على تبريد الصلصات وإعادة تسخينها وحفظها.'),
     ('Operate a time control and a service replenishment method.', 'تشغيل ضبط زمني وطريقة لتجديد الخدمة.')],
    [tbl([('Step', 'الخطوة'), ('FDA Food Code 2026 reference', 'مرجع FDA 2026')],
         [[('Hot holding', 'الحفظ الساخن'), ('57°C or above (§3-501.16(A)(1))', '57°م أو أكثر (البند 3-501.16(A)(1))')],
          [('Cooling', 'التبريد'), ('57°C to 21°C within 2 h, then to 5°C within 6 h in total (§3-501.14)', 'من 57°م إلى 21°م خلال ساعتين ثم 5°م خلال 6 ساعات إجمالًا (البند 3-501.14)')],
          [('Reheating for hot holding', 'إعادة التسخين للحفظ الساخن'), ('74°C for 15 s within 2 h from 5°C (§3-403.11)', '74°م لمدة 15 ثانية خلال ساعتين من 5°م (البند 3-403.11)')],
          [('Time as a control', 'الزمن كضابط'), ('Written procedure, maximum 4 h, marked, discard (§3-501.19)', 'إجراء مكتوب وحد أقصى 4 ساعات وتعليم وإتلاف (البند 3-501.19)')]])],
    [('Cooling a deep pot of sauce in the cold room.', 'تبريد قدر عميق من الصلصة في غرفة التبريد.'), ('No label with date and time.', 'عدم وجود ملصق بالتاريخ والوقت.'), ('Topping up service containers with old sauce.', 'تجديد أوعية الخدمة بصلصة قديمة.')],
    ('Pour sauces into shallow pans, stir over an ice bath, and log time and temperature at the start, 2 h and the end.', 'اسكب الصلصات في أوانٍ ضحلة وقلّب فوق حمام ثلج وسجّل الزمن والحرارة عند البداية وساعتين والنهاية.'))

ORIG[12] = block(
    [('Assess a sauce by a scored sensory and technical checklist.', 'تقييم صلصة بقائمة حسية وفنية بدرجات.'),
     ('Recognise competence from commis to chef de partie.', 'التعرف على الكفاءة من الكوميه إلى شيف الجزء.')],
    [tbl([('Criterion', 'المعيار'), ('Score 1–5', 'الدرجة 1–5'), ('Evidence', 'الدليل')],
         [[('Texture and body', 'القوام'), ('', ''), ('Coats the back of a spoon', 'يكسو ظهر الملعقة')],
          [('Seasoning and balance', 'التتبيل والتوازن'), ('', ''), ('Salt, acid and sweet in balance', 'توازن الملح والحموضة والحلاوة')],
          [('Appearance', 'المظهر'), ('', ''), ('Even colour, no split, no skin', 'لون متساوٍ دون انفصال أو قشرة')],
          [('Food safety and records', 'السلامة والسجلات'), ('', ''), ('Temperatures and labels recorded', 'الحرارة والملصقات مسجلة')],
          [('Allergen communication', 'التواصل بشأن المسببات'), ('', ''), ('Matrix correct and told to service', 'المصفوفة صحيحة والخدمة على علم')]])],
    [('Assessing only taste and ignoring safety records.', 'التقييم بالطعم فقط وإهمال سجلات السلامة.')],
    ('Assess on three separate days; one good sauce shows a good day, not a skill.', 'قيّم في ثلاثة أيام منفصلة؛ فصلصة جيدة واحدة تدل على يوم جيد لا مهارة.'))

# ======================================================= generated page sauces-advanced
OBJ, EXT = {}, {}
OBJ['mothers'] = objectives(
    ('Build a mother sauce and derive three small sauces from it.', 'إعداد صلصة أم واشتقاق ثلاث صلصات صغيرة منها.'),
    ('Identify the thickener and allergens in each.', 'تحديد المكثف والمسببات في كل صلصة.'))
EXT['mothers'] = (
    mistakes(('Leaving lumps because cold milk was added to a hot roux too fast.', 'ترك كتل بسبب إضافة الحليب البارد إلى روكس ساخن بسرعة.'),
             ('Not simmering long enough to cook out the flour.', 'عدم الغلي الهادئ كفاية لإنضاج الدقيق.')) +
    advice('strain every mother sauce through a fine sieve and keep a clean spoon-test habit: it should coat the spoon and hold a line drawn through it.',
           'صفِّ كل صلصة أم بمصفاة ناعمة والتزم اختبار الملعقة: تكسو الملعقة ويثبت الخط المرسوم فيها.'))
OBJ['thickeners'] = objectives(
    ('Choose roux, slurry, liaison or purée for a purpose.', 'اختيار الروكس أو المحلول النشوي أو الليزون أو الهريس بحسب الغرض.'),
    ('Offer a gluten-free thickening option.', 'توفير خيار تكثيف خالٍ من الجلوتين.'))
EXT['thickeners'] = (
    mistakes(('Adding dry starch straight into hot liquid.', 'إضافة النشا الجاف مباشرة إلى سائل ساخن.'),
             ('Boiling a yolk liaison.', 'غلي ليزون الصفار.')) +
    advice('thicken slightly under target; starch keeps thickening on cooling.', 'ثخّن أقل من الهدف قليلًا؛ فالنشا يستمر في التكثيف مع التبريد.'))
OBJ['emulsions'] = objectives(
    ('Prepare hollandaise, béarnaise, mayonnaise and beurre blanc with correct temperature control.', 'تحضير الهولنديز والبيرنيز والمايونيز وبور بلان بضبط حراري صحيح.'),
    ('Use pasteurised egg where the FDA Food Code requires it and manage hot holding.', 'استخدام البيض المبستر حيث يشترطه قانون FDA وضبط الحفظ الساخن.'))
EXT['emulsions'] = (
    P('The FDA Food Code (§3-302.13, §3-801.11) requires pasteurised eggs or egg products in raw-egg sauces such as hollandaise, béarnaise, mayonnaise and Caesar dressing unless they are cooked as the code specifies; highly susceptible populations have a stricter rule.',
      'يشترط قانون FDA (البندان 3-302.13 و3-801.11) بيضًا مبسترًا أو منتجات بيض في صلصات البيض النيئ مثل الهولنديز والبيرنيز والمايونيز وتتبيلة سيزر ما لم تُطهَ كما يحدد القانون؛ وللفئات شديدة التأثر قاعدة أشد.') +
    mistakes(('Adding butter or oil too quickly.', 'إضافة الزبدة أو الزيت بسرعة.'),
             ('Holding at a “warm” temperature below 57°C without a time control.', 'الحفظ عند درجة «دافئة» دون 57°م بلا ضبط زمني.')) +
    advice('prepare small batches close to service and assign one named person to monitor the holding vessel.',
           'حضّر دفعات صغيرة قرب الخدمة وكلّف شخصًا محددًا بمراقبة وعاء الحفظ.'))
OBJ['gastrique-jus-gravy'] = objectives(
    ('Differentiate gastrique, jus, jus lié and gravy.', 'التمييز بين الجاستريك والجوس والجوس المربوط والجريفي.'),
    ('Control caramelisation and reduction safely.', 'ضبط التكرمل والاختزال بأمان.'))
EXT['gastrique-jus-gravy'] = (
    mistakes(('Burning the sugar in a gastrique, then adding acid too fast: it can spit and burn the skin.', 'حرق السكر في الجاستريك ثم إضافة الحمض بسرعة فيتطاير ويحرق الجلد.'),
             ('Reducing a salted stock until too salty.', 'اختزال مرق مملح حتى يصير مالحًا جدًا.')) +
    advice('add the acid away from the heat and at arm’s length; wear sleeves and keep the pan lid at hand.',
           'أضف الحمض بعيدًا عن النار وبذراع ممدودة؛ وارتدِ أكمامًا وأبقِ غطاء المقلاة في متناولك.'))
OBJ['modern'] = objectives(
    ('Use agar, gelatin, xanthan and lecithin by weight.', 'استخدام الأغار والجيلاتين والزانثان والليسيثين بالوزن.'),
    ('Declare plant-based, animal-derived and allergen status.', 'الإعلان عن الحالة النباتية والحيوانية والمسببات.'))
EXT['modern'] = (
    P('Hydrocolloids are used in small amounts. Weigh to two decimals (0.01 g), disperse powders before heating, test a small batch and record grams and percentage on the card. Gelatin is animal-derived; lecithin is often soy-derived; declare both.',
      'تُستخدم الهيدروكولويدات بكميات صغيرة. زنها بدقة 0.01 جم وفرّق المساحيق قبل التسخين وجرّب دفعة صغيرة وسجّل الجرامات والنسبة على البطاقة. الجيلاتين حيواني والليسيثين غالبًا من الصويا؛ أعلن عنهما.') +
    mistakes(('Guessing quantities by spoon.', 'التقدير بالملعقة.'), ('Not stating the source of gelatin.', 'عدم ذكر مصدر الجيلاتين.')) +
    advice('keep a dedicated scale at 0.01 g for hydrocolloids and calibrate it with a reference weight.', 'خصص ميزانًا بدقة 0.01 جم للهيدروكولويدات وعايره بوزن مرجعي.'))
OBJ['production'] = objectives(
    ('Apply cooling, reheating and hot-holding limits to sauces.', 'تطبيق حدود التبريد وإعادة التسخين والحفظ الساخن على الصلصات.'),
    ('Diagnose and correct sauce faults.', 'تشخيص عيوب الصلصات وتصحيحها.'))
EXT['production'] = (
    TABLE([('Step', 'الخطوة'), ('FDA Food Code 2026', 'قانون FDA 2026')], [
        [('Hot holding', 'الحفظ الساخن'), ('57°C or above (§3-501.16(A)(1))', '57°م أو أكثر (3-501.16(A)(1))')],
        [('Cooling', 'التبريد'), ('57°C to 21°C within 2 h; to 5°C within 6 h total (§3-501.14)', 'من 57°م إلى 21°م خلال ساعتين و5°م خلال 6 ساعات إجمالًا (3-501.14)')],
        [('Reheating', 'إعادة التسخين'), ('74°C for 15 s, within 2 h from 5°C (§3-403.11)', '74°م لمدة 15 ثانية خلال ساعتين من 5°م (3-403.11)')],
        [('Time as a control', 'الزمن كضابط'), ('Written procedure, up to 4 h, marked and discarded (§3-501.19)', 'إجراء مكتوب حتى 4 ساعات مع تعليم وإتلاف (3-501.19)')],
    ]) +
    mistakes(('Cooling in a deep pot.', 'التبريد في قدر عميق.'), ('Reheating egg emulsions after chilling.', 'إعادة تسخين مستحلبات البيض بعد التبريد.')) +
    advice('write the hold-or-discard time on every sauce container at the moment of filling.', 'اكتب وقت الحفظ أو الإتلاف على كل وعاء صلصة لحظة تعبئته.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('emulsions',
  H('Raw-egg sauces: what the FDA Food Code 2026 says', 'صلصات البيض النيئ: ما يقوله قانون FDA 2026') +
  P('§3-302.13 requires pasteurised eggs or egg products instead of raw eggs in foods such as Caesar salad, hollandaise or béarnaise sauce, mayonnaise, meringue, eggnog and ice cream. The exceptions are foods cooked under §3-401.11(A)(1) or (2) or covered by §3-401.11(D). For eggs broken and prepared to a customer’s order for immediate service, §3-401.11(A)(1) requires 63°C (145°F) for 15 seconds. A sauce made in advance and held does not fit that immediate-service exception, so use pasteurised egg for it.',
    'يشترط البند 3-302.13 بيضًا مبسترًا أو منتجات بيض بدل البيض النيئ في أطعمة مثل سلطة سيزر والهولنديز والبيرنيز والمايونيز والميرنغ وإيج نوج والآيس كريم. والاستثناءات هي الأطعمة المطهوة وفق 3-401.11(A)(1) أو (2) أو المشمولة بـ 3-401.11(D). أما البيض المكسور والمحضّر لطلب الزبون للتقديم الفوري فيشترط 3-401.11(A)(1) له 63°م (145°ف) لمدة 15 ثانية. والصلصة المحضّرة مسبقًا والمحفوظة لا تدخل في استثناء التقديم الفوري، فتُستخدم لها بيضة مبسترة.') +
  H('Worked scenario: hollandaise for a brunch service', 'سيناريو تطبيقي: هولنديز لخدمة برانش') +
  UL(('Prepare from pasteurised egg yolk, in small batches, close to service.', 'حضّر من صفار بيض مبستر في دفعات صغيرة قرب الخدمة.'),
     ('Hold at 57°C or above, or use a written time control of up to 4 hours with the time marked on the container.', 'احفظ عند 57°م أو أكثر أو استخدم ضبطًا زمنيًا مكتوبًا حتى 4 ساعات مع تعليم الوقت على الوعاء.'),
     ('Discard at the end of the time; do not chill and reheat an egg emulsion.', 'أتلف عند انتهاء المدة؛ ولا تبرّد مستحلب البيض ثم تعيد تسخينه.')))

_ins('production',
  H('Cooling methods and date marking (FDA Food Code 2026)', 'طرق التبريد ووسم التاريخ (قانون FDA 2026)') +
  P('§3-501.15 allows the cooling limits in §3-501.14 to be met by shallow pans, smaller or thinner portions, rapid-cooling equipment, stirring in an ice-water bath, heat-transfer containers, adding ice as an ingredient, or a depth of no more than 2 inches (5 cm). Containers in cooling equipment must be arranged for heat transfer and loosely covered, or uncovered if protected. For date marking, §3-501.17(A) requires a date or day on refrigerated ready-to-eat TCS food prepared on site and held more than 24 hours, with a maximum of 7 days at 5°C (41°F) or below; the day of preparation is Day 1. §3-501.18 requires discarding food that exceeds the limit, has no date, or carries a date beyond the limit.',
    'يسمح البند 3-501.15 بتحقيق حدود التبريد في 3-501.14 بأوعية ضحلة أو أجزاء أصغر وأرق أو معدات تبريد سريع أو التحريك في حمام ماء وثلج أو حاويات نقل الحرارة أو إضافة الثلج مكونًا أو بعمق لا يتجاوز 5 سم (بوصتان). ويجب ترتيب الأوعية داخل أجهزة التبريد لتسهيل انتقال الحرارة وتغطيتها بإحكام غير تام، أو تركها مكشوفة إن كانت محمية. وفي وسم التاريخ يشترط 3-501.17(A) تاريخًا أو يومًا على الأغذية الجاهزة للأكل المبردة الخاضعة للتحكم بالزمن والحرارة المحضّرة في المكان والمحفوظة أكثر من 24 ساعة، بحد أقصى 7 أيام عند 5°م (41°ف) أو أقل، ويُعدّ يوم التحضير هو اليوم الأول. ويشترط 3-501.18 إتلاف الغذاء الذي تجاوز الحد أو بلا تاريخ أو بتاريخ يتجاوز الحد.') +
  TABLE([('Scenario', 'السيناريو'), ('Action', 'الإجراء')], [
    [('Velouté in a deep stockpot', 'فيلوتيه في قدر مرق عميق'), ('Divide into shallow pans (≤5 cm), stir in an ice-water bath, record times', 'قسّمه إلى أوعية ضحلة (≤5 سم) وحرّكه في حمام ثلج وسجّل الأوقات')],
    [('Béchamel made Monday, found Tuesday week', 'بشاميل محضّر الاثنين ووُجد في الثلاثاء التالي'), ('Day 1 = Monday, so Day 7 = Sunday; discard', 'الاثنين هو اليوم 1 فاليوم 7 هو الأحد؛ يُتلف')],
    [('Unlabelled container of demi-glace', 'وعاء ديمي جلاس بلا ملصق'), ('Discard: no date means it cannot be shown to be within the limit', 'يُتلف: غياب التاريخ يعني تعذر إثبات أنه ضمن الحد')],
  ]))

EXTRA_QUIZ = [
 (('Which sauce is a classic mother sauce?', 'أي صلصة من الصلصات الأم الكلاسيكية؟'),
  ('Béchamel', 'بشاميل'), [('Chimichurri', 'تشيمي تشوري'), ('Gastrique', 'جاستريك'), ('Pesto', 'بيستو')], ('Béchamel, velouté, espagnole, tomate, hollandaise.', 'بشاميل وفيلوتيه وإسبانيول وتوماتي وهولنديز.')),
 (('A roux is made from:', 'الروكس يُصنع من:'),
  ('Equal weights of fat and flour', 'وزن متساوٍ من الدهن والدقيق'), [('Two parts water to one part starch', 'جزءان ماء إلى جزء نشا'), ('Egg yolk and cream', 'صفار وكريمة'), ('Reduced stock only', 'مرق مختزل فقط')], ('It contains wheat.', 'ويحتوي القمح.')),
 (('The FDA Food Code requires which egg type in hollandaise and mayonnaise?', 'أي نوع بيض يشترطه قانون FDA في الهولنديز والمايونيز؟'),
  ('Pasteurised egg or egg product (unless cooked as specified)', 'بيض أو منتج بيض مبستر (ما لم يُطهَ كما يحدد)'), [('Fresh shell egg', 'بيض طازج بقشره'), ('Any egg if refrigerated', 'أي بيض إن كان مبردًا'), ('No requirement', 'لا شرط')], ('§3-302.13 and §3-801.11.', 'البندان 3-302.13 و3-801.11.')),
 (('Hot holding limit for a hollandaise held for service:', 'حد الحفظ الساخن لهولنديز محفوظة للخدمة:'),
  ('57°C or above, or a written time control up to 4 hours', '57°م أو أكثر أو ضبط زمني مكتوب حتى 4 ساعات'), [('45°C for any time', '45°م لأي مدة'), ('50–60°C', '50–60°م'), ('21°C overnight', '21°م طوال الليل')], ('§3-501.16 and §3-501.19.', 'البندان 3-501.16 و3-501.19.')),
 (('A sauce is cooled from 57°C. By when must it reach 21°C?', 'تُبرَّد صلصة من 57°م. متى يجب أن تبلغ 21°م؟'),
  ('Within 2 hours', 'خلال ساعتين'), [('Within 30 minutes', 'خلال 30 دقيقة'), ('Within 4 hours', 'خلال 4 ساعات'), ('By next morning', 'بحلول الصباح')], ('Then 5°C within 6 hours in total.', 'ثم 5°م خلال 6 ساعات إجمالًا.')),
 (('Which thickener is gluten-free?', 'أي مكثف خالٍ من الجلوتين؟'),
  ('Cornstarch slurry', 'محلول نشا الذرة'), [('Roux with wheat flour', 'روكس بدقيق القمح'), ('Beurre manié', 'بور مانييه'), ('Breadcrumb thickening', 'تكثيف بالبقسماط')], ('Confirm there is no cross-contact.', 'وتأكد من عدم الانتقال العرضي.')),
 (('Agar differs from gelatin because it:', 'يختلف الأغار عن الجيلاتين في أنه:'),
  ('Is plant-based and sets as a more heat-stable gel', 'نباتي ويكوّن هلامًا أثبت للحرارة'), [('Melts in the mouth easily', 'يذوب بسهولة في الفم'), ('Is animal-derived', 'حيواني المصدر'), ('Needs no heating', 'لا يحتاج تسخينًا')], ('Agar must be boiled to dissolve.', 'يجب غليه ليذوب.')),
 (('A hydrocolloid should be measured:', 'تُقاس الهيدروكولويدات:'),
  ('By weight to 0.01 g', 'بالوزن بدقة 0.01 جم'), [('By a heaped spoon', 'بملعقة مكومة'), ('By eye', 'بالعين'), ('By colour', 'باللون')], ('Small errors change texture a lot.', 'الأخطاء الصغيرة تغير القوام كثيرًا.')),
]
EXTRA_REFS = [
 ('U.S. Food and Drug Administration. <i>Food Code 2026</i> (published 30 September 2026): §§3-302.13, 3-403.11, 3-501.14, 3-501.16, 3-501.19, 3-801.11.', 'https://www.fda.gov/media/194741/download?attachment'),
]
