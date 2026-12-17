"""P7a expansion of Section 16 (Kitchen Management & Leadership). Additive. Management frameworks are
professional practice, not regulation; legal matters (hours, discipline, dismissal) must be confirmed with HR/a lawyer.
Food-safety references: FDA Food Code 2026 §3-501.14 (cooling), §3-501.16 (holding)."""
from lib import P, TABLE, UL, H
from ext_kit import add, build_quiz

OBJ, EXT = {}, {}
def A(*a, **k): add(OBJ, EXT, *a, **k)

A('brigade', [('Describe each brigade role, its reporting line and how it is measured.', 'وصف كل دور في الجوقة وخط التبعية وكيفية قياسه.'), ('Draw an organisation chart for a kitchen.', 'رسم هيكل تنظيمي لمطبخ.')],
  miss=[('Two people each believing the other owns a task.', 'شخصان يظن كل منهما أن المهمة عند الآخر.'), ('Titles without written responsibilities.', 'ألقاب بلا مسؤوليات مكتوبة.')],
  rec=('give every station one named owner on the rota; where two people share ownership, nobody owns it.', 'عيّن لكل محطة مالكًا واحدًا مسمّى في الجدول؛ فحيث يشترك اثنان لا يملك أحد.'))
A('leadership', [('Use closed-loop communication on the pass.', 'استخدام التواصل المغلق عند منفذ الخدمة.'), ('Delegate an outcome with standard, deadline and check point.', 'تفويض نتيجة بمعيار وموعد ونقطة متابعة.')],
  miss=[('Delegating a task with no standard or deadline.', 'تفويض مهمة بلا معيار أو موعد.'), ('Correcting a cook in front of the team.', 'تصحيح طباخ أمام الفريق.')],
  rec=('use the situation–behaviour–impact structure: say what happened, what you saw and the effect, then agree the next step.', 'استخدم بنية الموقف–السلوك–الأثر: اذكر ما حدث وما رأيته وأثره ثم اتفقوا على الخطوة التالية.'))
A('recruitment', [('Write a job description and a scoring sheet.', 'كتابة وصف وظيفي وورقة تقييم.'), ('Plan a lawful practical trial.', 'تخطيط تجربة عملية قانونية.')],
  body=TABLE([('Scorecard item', 'بند التقييم'), ('Weight (example)', 'الوزن (مثال)')],
             [[('Technical skills in the trial', 'المهارات الفنية في التجربة'), '35%'], [('Hygiene and safe behaviour', 'النظافة والسلوك الآمن'), '25%'], [('Teamwork and communication', 'العمل الجماعي والتواصل'), '20%'], [('Reliability and references', 'الالتزام والمراجع'), '20%']]) +
       P('Weights are an illustrative example; set them to match the role.', 'الأوزان مثال توضيحي؛ حدّدها بما يناسب الدور.'),
  miss=[('Hiring on impression without a scorecard.', 'التوظيف بالانطباع دون ورقة تقييم.'), ('Skipping reference or work-permit checks.', 'تجاوز التحقق من المراجع أو تصريح العمل.')],
  rec=('score each candidate immediately after the trial, before discussing, to avoid bias.', 'قيّم كل مرشح فور التجربة وقبل المناقشة لتفادي التحيز.'))
A('training', [('Design a training unit: standard, demonstration, practice, check.', 'تصميم وحدة تدريب: معيار وعرض وتطبيق وفحص.'), ('Use a skills matrix to track progress.', 'استخدام مصفوفة المهارات لتتبع التقدم.')],
  body=P('Training record (minimum fields): employee, topic, date, trainer, standard used, result, next review date. Food safety, allergen and equipment-safety training should be recorded and repeated at planned intervals.',
         'سجل التدريب (الحد الأدنى): الموظف والموضوع والتاريخ والمدرب والمعيار والنتيجة وموعد المراجعة. ويُسجَّل تدريب السلامة الغذائية ومسببات الحساسية وسلامة المعدات ويُكرَّر على فترات مخططة.'),
  miss=[('Showing once and assuming it is learned.', 'العرض مرة واحدة والافتراض أنه تُعلِّم.'), ('Training with no record.', 'تدريب بلا سجل.')],
  rec=('use teach-back: ask the learner to demonstrate and explain the task before signing it off.', 'استخدم التعليم المرتد: اطلب من المتدرب أن يؤدي المهمة ويشرحها قبل اعتمادها.'))
A('performance', [('Run a fact-based appraisal against agreed standards.', 'إجراء تقييم أداء مبني على الوقائع بمعايير متفق عليها.'), ('Apply progressive discipline within company policy and law.', 'تطبيق التدرج التأديبي ضمن سياسة الشركة والقانون.')],
  miss=[('Saving all feedback for the annual appraisal.', 'ادخار كل الملاحظات للتقييم السنوي.'), ('Skipping documentation of facts.', 'إهمال توثيق الوقائع.')],
  rec=('keep short dated notes of observed behaviour; memory is not evidence.', 'احتفظ بملاحظات قصيرة مؤرخة عن السلوك المُلاحَظ؛ فالذاكرة ليست دليلًا.'))
A('conflict', [('Handle a workplace conflict in four steps.', 'معالجة نزاع في العمل بأربع خطوات.'), ('Recognise and report harassment and heat stress.', 'التعرف على التحرش والإجهاد الحراري والإبلاغ عنهما.')],
  miss=[('Treating harassment as kitchen culture.', 'اعتبار التحرش ثقافة مطبخ.'), ('Ignoring signs of fatigue and heat illness.', 'تجاهل علامات الإرهاق والإجهاد الحراري.')],
  rec=('provide a reporting route that does not depend on the person involved, and follow up on a stated date.', 'وفّر مسار إبلاغ لا يعتمد على الشخص المعني، وتابع في موعد محدد.'))
A('scheduling', [('Build a rota from the forecast.', 'بناء جدول من التوقعات.'), ('Calculate labour cost percentage and prime cost.', 'حساب نسبة تكلفة العمالة والتكلفة الأساسية.')],
  body=P('Worked example: food cost 90,000, labour 75,000 and sales 250,000 give prime cost 165,000 ÷ 250,000 = 66%. Labour per cover = 75,000 ÷ number of covers; compare it week to week.',
         'مثال محلول: تكلفة الغذاء 90,000 والعمالة 75,000 والمبيعات 250,000 فالتكلفة الأساسية 165,000 ÷ 250,000 = 66%. وتكلفة العمالة للغطاء = 75,000 ÷ عدد الأغطية؛ قارنها أسبوعيًا.'),
  miss=[('Copying last week’s rota without checking the forecast.', 'نسخ جدول الأسبوع الماضي دون مراجعة التوقعات.'), ('Ignoring rest between shifts.', 'تجاهل الراحة بين الورديات.')],
  rec=('publish the rota early and always keep one person per shift who knows allergens and holds the safety lead role.', 'انشر الجدول مبكرًا واحرص على وجود شخص في كل وردية يعرف مسببات الحساسية ويقود السلامة.'))
A('briefings', [('Run a 10-minute pre-service briefing.', 'إدارة إحاطة ما قبل الخدمة في 10 دقائق.'), ('Write a handover log that includes cooling items.', 'كتابة سجل تسليم يتضمن الأصناف قيد التبريد.')],
  body=P('Handover for items in cooling: write the start time and temperature so the next shift can check against FDA Food Code §3-501.14 (57°C to 21°C within 2 hours, then to 5°C within 6 hours in total).',
         'التسليم للأصناف قيد التبريد: اكتب وقت البدء والحرارة ليتحقق منها الفريق التالي وفق قانون FDA البند 3-501.14 (من 57°م إلى 21°م خلال ساعتين ثم إلى 5°م خلال 6 ساعات إجمالًا).'),
  miss=[('Verbal-only handover.', 'تسليم شفهي فقط.'), ('Briefings that skip allergies and 86’d items.', 'إحاطات تتجاوز الحساسية والأصناف النافدة.')],
  rec=('end every briefing with one focus point for the shift and one named owner.', 'اختم كل إحاطة بنقطة تركيز واحدة للوردية ومسؤول مسمّى.'))
A('luxury', [('Describe consistency and anticipation as luxury standards.', 'وصف الاتساق والاستباق كمعايير للفخامة.'), ('Apply service recovery.', 'تطبيق معالجة شكاوى الضيوف.')],
  body=P('Always verify brand or rating-scheme requirements in the current published document; this course does not state them from memory.',
         'تحقق دائمًا من متطلبات العلامة أو نظام التصنيف في وثيقتها الحالية المنشورة؛ فهذه المادة لا تذكرها من الذاكرة.'),
  miss=[('Promising what the kitchen cannot deliver.', 'وعد الضيف بما لا يستطيع المطبخ تقديمه.'), ('Handling allergy information casually.', 'التعامل مع معلومات الحساسية بلا اهتمام.')],
  rec=('write every guest allergy on the ticket and confirm it back at the pass.', 'اكتب كل حساسية للضيف على التذكرة وأكدها عند المنفذ.'))

_MARK = H('Common mistakes', 'الأخطاء الشائعة')
def _ins(slug, block):
    cur = EXT.get(slug, '')
    k = cur.find(_MARK)
    EXT[slug] = (cur[:k] + block + cur[k:]) if k >= 0 else cur + block

_ins('training',
  H('Person in charge and hand-washing training (FDA Food Code 2026)', 'المسؤول المناوب وتدريب غسل اليدين (قانون FDA 2026)') +
  P('§2-101.11 requires a person in charge (PIC) to be present during all operating hours, and §2-102.12 requires the PIC to be a certified food protection manager who passed a test from an accredited program (certain minimal-risk operations are exempt). Which rule binds your kitchen depends on your jurisdiction; confirm it with the local authority. For hand washing, §2-301.12 requires at least 20 seconds in total at a hand-washing sink: rinse under warm running water, apply soap, scrub 10 to 15 seconds including nails and between fingers, rinse thoroughly and dry. Make this a signed-off competency in every new employee’s training unit.',
    'يشترط البند 2-101.11 وجود مسؤول مناوب (PIC) في كل ساعات التشغيل، ويشترط 2-102.12 أن يكون المسؤول المناوب مديرًا معتمدًا لحماية الغذاء اجتاز اختبارًا من برنامج معتمد (مع استثناء بعض المنشآت قليلة الخطورة). والقاعدة الملزمة لمطبخك تعتمد على الاختصاص القضائي، فتأكد منها لدى الجهة المحلية. وفي غسل اليدين يشترط 2-301.12 عشرين ثانية على الأقل إجمالًا عند حوض غسل اليدين: اشطف بماء دافئ جارٍ، وضع الصابون، وافرك 10 إلى 15 ثانية بما فيها الأظافر وما بين الأصابع، واشطف جيدًا وجفف. اجعل هذا كفاءة موقّعة في وحدة تدريب كل موظف جديد.'))

_ins('briefings',
  H('Employee health reporting (FDA Food Code 2026 §2-201.11 and §2-201.12)', 'إبلاغ الموظفين عن حالتهم الصحية (قانون FDA 2026 البندان 2-201.11 و2-201.12)') +
  P('The code requires food employees to report to the person in charge: vomiting, diarrhea, jaundice, sore throat with fever, or an infected open lesion on the hands or arms that is not properly covered; and a diagnosis of norovirus, hepatitis A, Shigella, STEC or non-typhoidal Salmonella (typhoid fever is also listed). Exposure to a confirmed outbreak or implicated food is reportable too.',
    'يشترط القانون أن يبلّغ العاملون في الغذاء المسؤول المناوب عن: القيء أو الإسهال أو اليرقان أو التهاب الحلق مع الحمى أو جرح مفتوح ملتهب في اليدين أو الذراعين غير مغطى جيدًا؛ وعن تشخيص النوروفيروس أو التهاب الكبد A أو الشيغيلا أو STEC أو السالمونيلا غير التيفية (وتُذكر الحمى التيفية كذلك). ويُبلَّغ كذلك عن التعرض لتفشٍّ مؤكد أو لغذاء مشتبه به.') +
  TABLE([('Situation', 'الموقف'), ('Action by the person in charge', 'إجراء المسؤول المناوب')], [
    [('Vomiting or diarrhea (cause not non-infectious)', 'قيء أو إسهال (السبب ليس غير معدٍ)'), ('Exclude from the establishment', 'الاستبعاد من المنشأة')],
    [('Jaundice, hepatitis A or typhoid fever', 'يرقان أو التهاب الكبد A أو حمى تيفية'), ('Exclude', 'الاستبعاد')],
    [('Sore throat with fever', 'التهاب حلق مع حمى'), ('Restrict; exclude if serving a highly susceptible population', 'التقييد؛ والاستبعاد إن كانت المنشأة تخدم فئة شديدة التأثر')],
    [('Uncovered infected wound or boil', 'جرح أو دمّل ملتهب غير مغطى'), ('Restrict', 'التقييد')],
  ]) +
  P('Return-to-work conditions are set by the regulator, so record each case and follow the local rule.',
    'شروط العودة للعمل تحددها الجهة الرقابية، فسجّل كل حالة والتزم بالقاعدة المحلية.'))

EXTRA_QUIZ = [
 (('Food cost 90,000, labour 75,000, sales 250,000. Prime cost %:', 'تكلفة غذاء 90,000 وعمالة 75,000 ومبيعات 250,000. التكلفة الأساسية %:'), ('66%', '66%'), [('36%', '36%'), ('30%', '30%'), ('120%', '120%')], ('(90,000 + 75,000) ÷ 250,000.', '(90,000 + 75,000) ÷ 250,000.')),
 (('The best way to give feedback is:', 'أفضل طريقة لتقديم الملاحظات:'), ('Specific, timely, in private', 'محددة وفي وقتها وعلى انفراد'), [('Only at the yearly appraisal', 'في التقييم السنوي فقط'), ('Publicly, to set an example', 'علنًا ليكون عبرة'), ('Through rumours', 'عبر الشائعات')], ('Situation–behaviour–impact.', 'الموقف–السلوك–الأثر.')),
 (('Teach-back means:', 'التعليم المرتد يعني:'), ('The learner explains or shows the task', 'المتدرب يشرح أو يؤدي المهمة'), [('The trainer repeats it louder', 'المدرب يكرره بصوت أعلى'), ('Returning equipment', 'إعادة المعدات'), ('A written warning', 'إنذار كتابي')], ('A nod is not proof.', 'الإيماءة ليست إثباتًا.')),
 (('A cooling item is handed over to the next shift with:', 'صنف قيد التبريد يُسلَّم للوردية التالية مع:'), ('Start time and temperature', 'وقت البدء والحرارة'), [('Nothing', 'لا شيء'), ('Only its name', 'اسمه فقط'), ('Its price', 'سعره')], ('Needed for §3-501.14 limits.', 'لازم لحدود البند 3-501.14.')),
 (('Selection questions in an interview must relate to:', 'أسئلة الاختيار في المقابلة يجب أن ترتبط بـ:'), ('The job requirements', 'متطلبات الوظيفة'), [('Marital status', 'الحالة الاجتماعية'), ('Religion', 'الدين'), ('Pregnancy plans', 'خطط الحمل')], ('Protected matters are not asked.', 'لا يُسأل عن الأمور المحمية.')),
 (('Who deals with legal discipline and dismissal?', 'من يتولى التأديب القانوني والفصل؟'), ('HR and the law, with the chef following the procedure', 'الموارد البشرية والقانون ويتبع الشيف الإجراء'), [('The chef alone, at once', 'الشيف وحده فورًا'), ('The nearest colleague', 'أقرب زميل'), ('Nobody', 'لا أحد')], ('Confirm with HR or a lawyer.', 'تأكد مع الموارد البشرية أو محامٍ.')),
 (('A skills matrix level 4 means:', 'المستوى 4 في مصفوفة المهارات يعني:'), ('Can teach the skill', 'يستطيع تعليم المهارة'), [('Just started', 'بدأ للتو'), ('Works with support', 'يعمل بمساعدة'), ('Not trained', 'غير مدرب')], ('Levels 1–4.', 'المستويات 1–4.')),
 (('A rota should be built from:', 'يُبنى الجدول من:'), ('The forecast, skills and legal hours', 'التوقعات والمهارات والساعات القانونية'), [('Last week’s copy', 'نسخة الأسبوع الماضي'), ('Preferences only', 'الرغبات فقط'), ('Chance', 'الصدفة')], ('Plan from demand.', 'خطط من الطلب.')),
]
EXTRA_REFS = []
