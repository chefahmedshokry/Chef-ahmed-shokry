"""P7c expansion of Section 15 (Menu Engineering & Costing). Additive. All worked examples are arithmetic and use
illustrative prices. Receiving limits: FDA Food Code 2026 §3-202.11 (5C cold, eggs 7C, hot 57C), §3-203.12
(shellfish tags kept 90 days)."""
from lib import P, TABLE
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('standard-recipes', [('Write and version a standardized recipe.', 'كتابة وصفة قياسية وإصدارها.'), ('Scale a recipe by a factor.', 'توسيع وصفة بمعامل.')],
  miss=[('Costing an untested recipe.', 'تكلفة وصفة غير مختبرة.'), ('Scaling salt and spice linearly without tasting.', 'توسيع الملح والتوابل خطيًا دون تذوق.')],
  rec=('cook a new recipe three times and record actual yield and time before costing it.', 'اطبخ الوصفة الجديدة ثلاث مرات وسجّل العائد والزمن الفعليين قبل تكلفتها.'))
A('yield', [('Calculate yield %, EP cost and purchase quantity.', 'حساب نسبة العائد وتكلفة الجزء الصالح وكمية الشراء.'), ('Run a butcher test.', 'إجراء اختبار الجزارة.')],
  body=P('Second example: whole salmon 6.0 kg at 300/kg = 1,800; fillets 3.6 kg; yield 60%; EP cost = 300 ÷ 0.60 = 500 per kg. A 180 g portion costs 90.',
         'مثال ثانٍ: سلمون كامل 6.0 كجم بسعر 300/كجم = 1,800؛ الفيليه 3.6 كجم؛ العائد 60%؛ تكلفة الجزء الصالح = 300 ÷ 0.60 = 500 للكجم. وحصة 180 جم تكلفتها 90.'),
  miss=[('Using one yield figure for all suppliers and seasons.', 'استخدام نسبة عائد واحدة لكل الموردين والمواسم.'), ('Crediting trim that is not actually used.', 'احتساب قصاصات لا تُستخدم فعلًا.')],
  rec=('repeat butcher tests when the supplier, grade or cut changes, and date them.', 'كرر اختبارات الجزارة عند تغيير المورد أو الدرجة أو القطعة وأرّخها.'))
A('pricing', [('Calculate food cost % and contribution margin.', 'حساب نسبة تكلفة الغذاء وهامش المساهمة.'), ('Derive a price from a target percentage.', 'اشتقاق سعر من نسبة مستهدفة.')],
  miss=[('Pricing with tax-inclusive sales.', 'التسعير بمبيعات شاملة الضريبة.'), ('Chasing the lowest food cost % instead of total margin.', 'مطاردة أدنى نسبة تكلفة بدل إجمالي الهامش.')],
  rec=('show both food cost % and contribution margin on every costing sheet; decide on both.', 'أظهر نسبة التكلفة وهامش المساهمة في كل بطاقة تكلفة؛ وقرر بهما معًا.'))
A('menu-engineering', [('Classify items as star, plowhorse, puzzle or dog.', 'تصنيف الأصناف إلى نجم وحصان عمل ولغز وكلب.'), ('Propose tested actions for each class.', 'اقتراح إجراءات مجرَّبة لكل فئة.')],
  miss=[('Analysing items from different categories together.', 'تحليل أصناف من فئات مختلفة معًا.'), ('Using one week with a special event.', 'استخدام أسبوع واحد فيه مناسبة خاصة.')],
  rec=('review the menu quarterly and change only one or two items at a time so the effect can be read.', 'راجع القائمة كل ربع سنة وغيّر صنفًا أو صنفين فقط في كل مرة لقراءة الأثر.'))
A('portion', [('Set and control portion weights.', 'تحديد وضبط أوزان الحصص.'), ('Calculate the cost of over-portioning.', 'حساب تكلفة الإفراط في التقديم.')],
  miss=[('No scale or scoop at the station.', 'غياب الميزان أو المغرفة عند المحطة.'), ('Judging portion by eye.', 'تقدير الحصة بالعين.')],
  rec=('weigh five random portions per shift and record them; the average and spread show the drift.', 'زِن خمس حصص عشوائية في كل وردية وسجّلها؛ فالمتوسط والتشتت يكشفان الانحراف.'))
A('purchasing', [('Write a purchase specification with delivery temperature.', 'كتابة مواصفة شراء بحرارة تسليم.'), ('Score suppliers with a weighted matrix.', 'تقييم الموردين بمصفوفة موزونة.')],
  body=TABLE([('Receiving check (FDA Food Code §3-202.11)', 'فحص الاستلام (البند 3-202.11)'), ('Limit', 'الحد')],
             [[('Cold TCS food', 'أغذية باردة تتطلب ضبط الحرارة'), ('5°C or below', '5°م أو أقل')], [('Shell eggs', 'بيض القشر'), ('7°C or below', '7°م أو أقل')], [('Hot food', 'الأغذية الساخنة'), ('57°C or above', '57°م أو أكثر')], [('Frozen food', 'الأغذية المجمدة'), ('Frozen solid, no thaw signs', 'متجمدة تمامًا بلا علامات ذوبان')]]) +
       P('Keep shellfish tags for 90 days from the date the container is emptied (§3-203.12). State allergen declarations and traceability as part of every specification.',
         'احتفظ ببطاقات المحار 90 يومًا من تاريخ إفراغ العبوة (البند 3-203.12). واجعل إقرار مسببات الحساسية وإمكانية التتبع جزءًا من كل مواصفة.'),
  miss=[('Accepting a delivery without a temperature check.', 'قبول توريد دون فحص الحرارة.'), ('Choosing a supplier on price alone.', 'اختيار مورد بالسعر فقط.')],
  rec=('give every delivery a reject rule and a named person with authority to refuse it.', 'ضع لكل توريد قاعدة رفض وشخصًا مسمّى له صلاحية الرفض.'))
A('inventory', [('Set par levels and order quantities.', 'ضبط مستويات المخزون المرجعية وكميات الطلب.'), ('Apply FIFO and FEFO.', 'تطبيق FIFO وFEFO.')],
  miss=[('Storing new stock in front of old.', 'وضع المخزون الجديد أمام القديم.'), ('Counting different units in different weeks.', 'عد وحدات مختلفة في أسابيع مختلفة.')],
  rec=('count high-value items weekly and low-value monthly (ABC approach), always in the same shelf order.', 'عدّ الأصناف عالية القيمة أسبوعيًا ومنخفضة القيمة شهريًا (نهج ABC) وبنفس ترتيب الرفوف دائمًا.'))
A('waste', [('Classify waste by type and cause.', 'تصنيف الهدر حسب النوع والسبب.'), ('Prioritise the largest cost first.', 'البدء بأكبر تكلفة.')],
  miss=[('Saving unsafe food to avoid waste.', 'الاحتفاظ بطعام غير آمن لتجنب الهدر.'), ('No record of reasons.', 'عدم تسجيل الأسباب.')],
  rec=('price waste in money as well as weight so priorities are clear.', 'سعّر الهدر بالمال وليس بالوزن فقط لتتضح الأولويات.'))
A('forecasting', [('Forecast portions from covers and menu mix.', 'توقع الحصص من الأغطية وخليط القائمة.'), ('Set a food budget from sales and target cost %.', 'وضع ميزانية غذاء من المبيعات ونسبة التكلفة المستهدفة.')],
  miss=[('Ignoring the calendar (holidays, Ramadan, events).', 'تجاهل التقويم (الأعياد ورمضان والمناسبات).'), ('Never checking forecast against actual.', 'عدم مقارنة التوقع بالفعلي.')],
  rec=('record forecast versus actual each day; the gap is your forecasting accuracy.', 'سجّل التوقع مقابل الفعلي يوميًا؛ فالفجوة هي دقة توقعك.'))
A('variance', [('Calculate actual food cost and variance.', 'حساب تكلفة الغذاء الفعلية والانحراف.'), ('List causes of variance in order.', 'ترتيب أسباب الانحراف.')],
  body=P('Variance = actual cost % − theoretical cost %. In the example, actual 32.5% against a theoretical figure gives the points to explain; investigate counting and cut-off first because they are the cheapest to check.',
         'الانحراف = نسبة التكلفة الفعلية − النظرية. وفي المثال تعطي 32.5% الفعلية مقابل النظرية النقاط المطلوب تفسيرها؛ ابدأ بفحص العد والإقفال لأنهما الأرخص تحققًا.'),
  miss=[('Blaming theft before checking counts.', 'اتهام السرقة قبل فحص الجرد.'), ('Reporting numbers with no actions.', 'رفع أرقام بلا إجراءات.')],
  rec=('close the month on the same day each period so figures compare.', 'أقفل الشهر في اليوم نفسه كل فترة لتكون الأرقام قابلة للمقارنة.'))
A('mistakes', [('Recognise common costing errors and correct them.', 'التعرف على أخطاء التكلفة الشائعة وتصحيحها.')],
  rec=('before trusting any costing sheet, recompute one line by hand with a calculator.', 'قبل الوثوق بأي بطاقة تكلفة أعد حساب بند واحد يدويًا بالآلة الحاسبة.'))

EXTRA_QUIZ = [
 (('Whole salmon 6.0 kg, fillets 3.6 kg. Yield:', 'سلمون كامل 6.0 كجم والفيليه 3.6 كجم. العائد:'), ('60%', '60%'), [('40%', '40%'), ('167%', '167%'), ('36%', '36%')], ('3.6 ÷ 6.0.', '3.6 ÷ 6.0.')),
 (('Shell eggs are received at:', 'يُستلم بيض القشر عند:'), ('7°C or below', '7°م أو أقل'), [('15°C', '15°م'), ('20°C', '20°م'), ('Any temperature', 'أي حرارة')], ('FDA §3-202.11.', 'البند 3-202.11.')),
 (('Shellfish tags are kept for:', 'تحفظ بطاقات المحار لمدة:'), ('90 days', '90 يومًا'), [('7 days', '7 أيام'), ('1 day', 'يوم'), ('1 year', 'سنة')], ('§3-203.12.', 'البند 3-203.12.')),
 (('Par = 12 kg/day × 2 days + 8 kg. Par is:', 'المخزون المرجعي = 12 كجم/يوم × يومين + 8 كجم. هو:'), ('32 kg', '32 كجم'), [('20 kg', '20 كجم'), ('24 kg', '24 كجم'), ('44 kg', '44 كجم')], ('12 × 2 + 8.', '12 × 2 + 8.')),
 (('Selling price 480, plate cost 150. Contribution margin:', 'سعر البيع 480 وتكلفة الطبق 150. هامش المساهمة:'), ('330', '330'), [('150', '150'), ('480', '480'), ('630', '630')], ('Price − cost.', 'السعر − التكلفة.')),
 (('A Dog item should be:', 'الصنف «الكلب» يجب:'), ('Redesigned or removed unless it has a necessary role', 'إعادة تصميمه أو حذفه ما لم يكن له دور ضروري'), [('Promoted heavily', 'الترويج له بقوة'), ('Priced higher without change', 'رفع سعره دون تغيير'), ('Ignored forever', 'تجاهله دائمًا')], ('Low on both measures.', 'منخفض في المقياسين.')),
 (('Sales 360,000, target food cost 31%. Food budget:', 'مبيعات 360,000 ونسبة تكلفة مستهدفة 31%. ميزانية الغذاء:'), ('111,600', '111,600'), [('31,000', '31,000'), ('120,000', '120,000'), ('11,160', '11,160')], ('360,000 × 0.31.', '360,000 × 0.31.')),
]
EXTRA_REFS = [('U.S. FDA. <i>Food Code 2026</i> (§§3-202.11, 3-203.12).', 'https://www.fda.gov/media/194741/download?attachment')]
