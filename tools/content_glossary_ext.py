"""P11 expansion of Section 18 (Glossary, Documentation & Assessment). Additive; internal assessment tools grant no
certificate or accreditation. FDA Food Code 2026 values only (§3-401.11, §3-501.14, §3-501.16)."""
from lib import P
from ext_kit import add

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('abbreviations', [('Use kitchen and food-safety abbreviations correctly.', 'استخدام اختصارات المطبخ والسلامة الغذائية استخدامًا صحيحًا.'), ('Write each abbreviation in full the first time it appears on a document.', 'كتابة كل اختصار كاملًا عند أول ظهور في الوثيقة.')],
  body=P('Terminology governance: each English term in this library has one agreed Arabic rendering. When you write a new recipe, label or training sheet, take the term from the glossary rather than translating it again.',
         'حوكمة المصطلحات: لكل مصطلح إنجليزي في هذه المكتبة ترجمة عربية معتمدة واحدة. وعند كتابة وصفة أو ملصق أو ورقة تدريب جديدة خذ المصطلح من المعجم ولا تترجمه من جديد.'),
  miss=[('Using an abbreviation that colleagues from another kitchen read differently.', 'استخدام اختصار يقرؤه زملاء من مطبخ آخر بمعنى مختلف.'), ('Two different Arabic words for the same term on two documents.', 'كلمتان عربيتان مختلفتان للمصطلح نفسه في وثيقتين.')],
  rec=('keep a one-page abbreviation list at the pass and add a term only after the team agrees its single wording.', 'احتفظ بقائمة اختصارات من صفحة واحدة عند المنفذ ولا تضف مصطلحًا إلا بعد اتفاق الفريق على صياغة واحدة له.'))
A('written-exam', [('Answer applied questions on safety, costing, sauces, production and allergens.', 'الإجابة عن أسئلة تطبيقية في السلامة والتكلفة والصلصات والإنتاج والحساسية.'), ('Show the calculation, not only the answer.', 'إظهار الحساب لا الإجابة فقط.')],
  body=P('Marking guide for Part B: 10 marks = 4 for correct method or reasoning, 3 for accurate numbers and limits (for example 63°C, 68°C or 74°C cooking limits, 5°C cold holding, 57°C hot holding, cooling 57°C to 21°C in 2 hours and to 5°C in 6 hours), 2 for practical detail and 1 for clear writing. Costing example: plate cost 72 at a 30% target gives 72 ÷ 0.30 = 240 as the minimum price before market review.',
         'دليل التصحيح للجزء ب: 10 درجات = 4 للطريقة أو الاستدلال الصحيح و3 للأرقام والحدود الدقيقة (مثل حدود الطهي 63°م و68°م و74°م، والحفظ البارد 5°م، والحفظ الساخن 57°م، والتبريد من 57°م إلى 21°م في ساعتين وإلى 5°م في 6 ساعات) و2 للتفاصيل العملية و1 لوضوح الكتابة. مثال التكلفة: تكلفة الطبق 72 بنسبة مستهدفة 30% تعطي 72 ÷ 0.30 = 240 كحد أدنى للسعر قبل مراجعة السوق.'),
  miss=[('Giving a number without the unit or the limit it refers to.', 'ذكر رقم بلا وحدته أو الحد الذي يخصه.'), ('Quoting a temperature without saying for which food.', 'ذكر حرارة دون تحديد الغذاء.')],
  rec=('assessors should mark against this guide and have a second assessor review any borderline paper.', 'يجب أن يصحح المقيّمون وفق هذا الدليل وأن يراجع مقيّم ثانٍ أي ورقة حدّية.'))
A('practical-exam', [('Perform timed practical tasks to a written standard.', 'أداء مهام عملية زمنية وفق معيار مكتوب.'), ('Understand that a critical food-safety breach fails the assessment.', 'فهم أن أي مخالفة حرجة في السلامة الغذائية تعني الرسوب.')],
  body=P('Examples of a critical breach: probing without sanitising, cooking poultry below 74°C, using the same board for raw and ready-to-eat food, or serving food held below 57°C or above 5°C outside a written time limit. Record the probe readings as evidence.',
         'أمثلة على المخالفة الحرجة: القياس بمسبار غير معقم، أو طهي الدواجن دون 74°م، أو استخدام اللوح نفسه للنيئ والجاهز للأكل، أو تقديم طعام محفوظ دون 57°م أو فوق 5°م خارج حد زمني مكتوب. سجّل قراءات المسبار كدليل.'),
  miss=[('Starting without setting up the station and labels.', 'البدء دون تجهيز المحطة والملصقات.'), ('Not recording the temperature log.', 'عدم تسجيل سجل الحرارة.')],
  rec=('give candidates the task sheet and the marking rubric in advance, so the test measures skill, not surprise.', 'أعطِ المرشحين ورقة المهام وسلّم التقييم مسبقًا ليقيس الاختبار المهارة لا المفاجأة.'))
A('advanced-competency', [('Collect observed evidence for each competency over several weeks.', 'جمع أدلة ملاحَظة لكل كفاءة على مدى أسابيع.'), ('Score 1–4 honestly and set a development plan.', 'التقييم من 1 إلى 4 بصدق ووضع خطة تطوير.')],
  body=P('These are internal tools: they grant no certificate, licence or accreditation, and results should not be advertised as qualifications. Keep the evidence file (tastings, costed menu, HACCP review, banquet plan, training records, variance report) with the score sheet.',
         'هذه أدوات داخلية: فهي لا تمنح شهادة أو ترخيصًا أو اعتمادًا، ولا يجوز الإعلان عن نتائجها كمؤهلات. احتفظ بملف الأدلة (التذوقات والقائمة المكلفة ومراجعة HACCP وخطة الوليمة وسجلات التدريب وتقرير الانحراف) مع ورقة التقييم.'),
  miss=[('Scoring from impression without evidence.', 'التقييم بالانطباع دون أدلة.'), ('Using the score as a promise of promotion or certification.', 'اعتبار الدرجة وعدًا بالترقية أو بالشهادة.')],
  rec=('review the scores with the candidate within a week and write two development actions with dates.', 'راجع الدرجات مع المرشح خلال أسبوع واكتب إجراءي تطوير بتواريخ.'))

EXTRA_QUIZ = [
 (('TCS means:', 'TCS تعني:'), ('Time/Temperature Control for Safety food', 'غذاء يحتاج ضبط الوقت والحرارة للسلامة'), [('Total cooking schedule', 'جدول الطهي الكلي'), ('Taste, colour, smell', 'الطعم واللون والرائحة'), ('Table cleaning system', 'نظام تنظيف الطاولات')], ('A food-safety category.', 'فئة في السلامة الغذائية.')),
 (('Plate cost 72, target food cost 30%. Minimum price:', 'تكلفة الطبق 72 والنسبة المستهدفة 30%. الحد الأدنى للسعر:'), ('240', '240'), [('21.6', '21.6'), ('102', '102'), ('2,400', '2,400')], ('72 ÷ 0.30.', '72 ÷ 0.30.')),
 (('Hot food is held at:', 'يُحفظ الطعام الساخن عند:'), ('57°C or above', '57°م أو أكثر'), [('45°C', '45°م'), ('30°C', '30°م'), ('Room temperature', 'حرارة الغرفة')], ('FDA §3-501.16.', 'البند 3-501.16.')),
 (('An internal competency score grants:', 'الدرجة الداخلية للكفاءة تمنح:'), ('No certificate or accreditation', 'لا شهادة ولا اعتمادًا'), [('An official licence', 'ترخيصًا رسميًا'), ('A university degree', 'شهادة جامعية'), ('A health permit', 'تصريح صحة')], ('Internal tools only.', 'أدوات داخلية فقط.')),
 (('In the practical rubric a critical food-safety breach means:', 'في سلّم التقييم العملي المخالفة الحرجة في السلامة تعني:'), ('Fail', 'رسوب'), [('Lose 1 mark', 'خسارة درجة'), ('Retake only the plating', 'إعادة التقديم فقط'), ('Nothing', 'لا شيء')], ('Safety carries 30 marks and any critical breach fails.', 'السلامة 30 درجة وأي مخالفة حرجة رسوب.')),
 (('Each English term in the library should have:', 'كل مصطلح إنجليزي في المكتبة يجب أن يكون له:'), ('One agreed Arabic rendering', 'ترجمة عربية واحدة معتمدة'), [('A new translation each time', 'ترجمة جديدة في كل مرة'), ('No Arabic', 'لا عربية'), ('Several rival translations', 'عدة ترجمات متنافسة')], ('Use the glossary.', 'استخدم المعجم.')),
]
EXTRA_REFS = []
