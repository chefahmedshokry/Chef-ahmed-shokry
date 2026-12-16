"""Section 16: Kitchen Management & Leadership."""
from lib import t, P, H, UL, OL, NOTE, TABLE

CHAPTERS, RECIPES = [], []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('brigade', 'Brigade and hierarchy', 'البريجاد والتسلسل الوظيفي',
 P('The brigade system, associated with Escoffier, gives each task one owner and one line of reporting. Titles and reporting lines differ between hotels; write your own organisation chart.',
   'نظام البريجاد المرتبط بإسكوفييه يجعل لكل مهمة مسؤولًا واحدًا وخط إبلاغ واحدًا. تختلف المسميات وخطوط الإبلاغ بين الفنادق، فارسم هيكل منشأتك.'),
 TABLE([('Role','الدور'),('Main responsibility','المسؤولية الرئيسية'),('Measured by','يقاس بـ')], [
  [('Executive Chef','الشيف التنفيذي'),('Culinary direction, budget, safety system, senior people, all outlets','التوجه المطبخي والميزانية ونظام السلامة والقيادات وكل المنافذ'),('Food cost, labour cost, audit results, guest feedback, retention','تكلفة الطعام والعمالة ونتائج التدقيق ورأي الضيوف وبقاء الفريق')],
  [('Executive Sous Chef','الشيف التنفيذي المساعد'),('Runs daily operations; deputises; production and staffing','يدير التشغيل اليومي وينوب ويشرف على الإنتاج والعمالة'),('Service readiness, schedule accuracy, waste','جاهزية الخدمة ودقة الجداول والهدر')],
  [('Chef de Cuisine','رئيس مطبخ المنفذ'),('Owns one outlet: menu, quality, team, cost','يملك منفذًا واحدًا: القائمة والجودة والفريق والتكلفة'),('Outlet P&L, consistency','ربحية المنفذ وثبات المستوى')],
  [('Sous Chef','السوس شيف'),('Leads shifts, runs the pass, checks standards, trains','يقود الورديات والباس ويراجع المعايير ويدرب'),('Ticket times, checks completed, training records','أزمنة الطلبات وإتمام الفحوص وسجلات التدريب')],
  [('Chef de Partie','رئيس المحطة'),('One station: prep, recipes, ordering, hygiene, commis','محطة واحدة: التحضير والوصفات والطلبيات والنظافة والمساعدين'),('Par accuracy, recipe compliance, station hygiene','دقة المخزون ومطابقة الوصفات ونظافة المحطة')],
  [('Demi Chef / Commis','ديمي شيف / كوميه'),('Prepares and cooks to standard while learning','يحضر ويطهو حسب المعيار أثناء التعلم'),('Skill checklist progress','التقدم في قائمة المهارات')],
  [('Steward and hygiene team','فريق الستيواردنج'),('Warewashing, cleaning, chemicals, waste','غسل الأواني والنظافة والكيماويات والمخلفات'),('Cleaning verification','التحقق من النظافة')]]),
 NOTE('Every role includes food safety duty. “It is not my station” is never a reason to ignore a hazard.','السلامة الغذائية واجب في كل دور، و«ليست محطتي» ليست عذرًا لتجاهل خطر.'))

ch('leadership', 'Leadership, communication and delegation', 'القيادة والتواصل والتفويض',
 P('A kitchen leader sets the standard by behaviour: calm voice, clean station, fair treatment and keeping promises. Authority from a title does not replace trust.','قائد المطبخ يرسخ المعيار بسلوكه: صوت هادئ ومحطة نظيفة ومعاملة عادلة ووفاء بالوعد. وسلطة المسمى لا تعوض الثقة.'),
 UL(('<b>Closed-loop calls:</b> the receiver repeats the order (“two sea bass, one no butter — heard”).','<b>النداء المغلق:</b> يكرر المستلم الطلب («قاروص اثنين، واحد دون زبدة — سمعت»).'),
    ('<b>Delegate the outcome:</b> what, to what standard, by when, with what authority, and when to report.','<b>فوّض النتيجة:</b> ماذا وبأي معيار ومتى وبأي صلاحية ومتى يبلّغ.'),
    ('<b>Correct in private, praise specifically.</b> Stop an unsafe act immediately, without humiliation.','<b>صحح على انفراد وامدح بالتحديد.</b> وأوقف الفعل الخطر فورًا دون إهانة.'),
    ('<b>Multilingual teams:</b> use pictures, demonstration and teach-back; a nod is not proof of understanding.','<b>الفرق متعددة اللغات:</b> استخدم الصور والعرض العملي وإعادة الشرح، فالإيماءة لا تثبت الفهم.')),
 TABLE([('Person’s readiness','جاهزية الشخص'),('Leader’s approach','أسلوب القائد')], [
  [('New to the task','جديد على المهمة'),('Tell and show; check often','وجّه وأرِ وراجع كثيرًا')],[('Some skill, unsure','لديه مهارة ومتردد'),('Coach; ask and explain','درّب واسأل واشرح')],
  [('Skilled','متمكن'),('Agree the result; support on request','اتفق على النتيجة وادعم عند الطلب')],[('Expert and reliable','خبير موثوق'),('Delegate; review outcomes','فوض وراجع النتائج')]]))

ch('recruitment', 'Recruitment, interviewing and probation', 'الاستقطاب والمقابلات وفترة الاختبار',
 OL(('Write the job description: tasks, standards, shift pattern, reporting line.','اكتب الوصف الوظيفي: المهام والمعايير ونظام الورديات وخط الإبلاغ.'),
    ('Use the same questions and scorecard for every candidate.','استخدم الأسئلة وبطاقة التقييم نفسها لكل المرشحين.'),
    ('Run a short practical trial: knife work, one technique, hygiene behaviour, cleaning. Follow the law on paying trial work.','نفذ اختبارًا عمليًا قصيرًا: السكين وتقنية واحدة وسلوك النظافة والتنظيف، مع الالتزام بالقانون في أجر التجربة.'),
    ('Check right to work, health certificate where required, and references with consent.','تحقق من أحقية العمل والشهادة الصحية حيث تلزم والمراجع بموافقة المرشح.'),
    ('Agree probation goals in writing and review them at fixed dates.','اتفق كتابة على أهداف فترة الاختبار وراجعها في مواعيد محددة.')),
 TABLE([('Interview question','سؤال المقابلة'),('Look for','ما تبحث عنه')], [
  [('Tell me about a busy service that went wrong.','احكِ عن خدمة مزدحمة ساءت.'),('Own actions, safety, learning','مسؤوليته والسلامة والتعلم')],
  [('You see a colleague skip hand washing. What do you do?','رأيت زميلًا يتخطى غسل اليدين، ماذا تفعل؟'),('Speaks up, reports if repeated','ينبه ويبلغ عند التكرار')],
  [('How do you check a sauce before service?','كيف تراجع الصلصة قبل الخدمة؟'),('Taste with clean spoon, texture, temperature, recipe','تذوق بملعقة نظيفة وقوام وحرارة ووصفة')]]),
 NOTE('Do not ask about religion, marriage, pregnancy plans or other protected matters. Selection criteria must relate to the job.','لا تسأل عن الدين أو الزواج أو خطط الحمل وغيرها من المسائل المحمية، ويجب أن ترتبط معايير الاختيار بالوظيفة.'))

ch('training', 'Training and staff development', 'التدريب وتطوير العاملين',
 P('Train in small units with a standard, a demonstration, supervised practice and a signed check. Training that is not observed on the job is not finished.','درّب على وحدات صغيرة بمعيار وعرض وممارسة تحت إشراف وتحقق موقّع. والتدريب الذي لم يُشاهد أثره في العمل لم يكتمل.'),
 TABLE([('Stage','المرحلة'),('Content','المحتوى'),('Evidence','الدليل')], [
  [('Day 1','اليوم الأول'),('Safety, hygiene, fire, allergens, reporting','السلامة والنظافة والحريق ومسببات الحساسية والإبلاغ'),('Signed induction','تعريف موقّع')],
  [('Week 1–4','الأسابيع 1–4'),('Station tasks and core recipes','مهام المحطة والوصفات الأساسية'),('Skill checklist','قائمة المهارات')],
  [('Month 2–3','الشهر 2–3'),('Speed, consistency, ordering, labelling','السرعة والثبات والطلب والبطاقات'),('Observed services','خدمات مُلاحظة')],
  [('Ongoing','مستمر'),('Cross-training, new menu, refresher on safety','تدريب تبادلي وقائمة جديدة وتنشيط السلامة'),('Skills matrix','مصفوفة المهارات')]]),
 H('Skills matrix levels','مستويات مصفوفة المهارات'),
 UL(('1 — learning; 2 — works with support; 3 — works alone to standard; 4 — can teach.','1 يتعلم؛ 2 يعمل بمساعدة؛ 3 يعمل منفردًا بالمعيار؛ 4 يستطيع التعليم.')))

ch('performance', 'Performance, motivation and discipline', 'الأداء والتحفيز والانضباط',
 P('Appraise against observable standards agreed in advance. Give feedback during the year, so an appraisal contains no surprises.','قيّم وفق معايير ملحوظة متفق عليها سلفًا، وقدم الملاحظات خلال العام حتى لا يحمل التقييم مفاجآت.'),
 TABLE([('Feedback step','خطوة الملاحظة'),('Example','مثال')], [
  [('Situation','الموقف'),('At yesterday’s dinner service','في خدمة عشاء أمس')],[('Behaviour','السلوك'),('three plates left the grill without a core check','خرجت ثلاثة أطباق من الشواية دون قياس الحرارة')],
  [('Impact','الأثر'),('one was under 74°C and was returned','أحدها كان دون 74°م وأعيد')],[('Agreement','الاتفاق'),('probe every chicken portion; I will check at 8 pm','تقاس كل حصة دجاج وأراجع الساعة 8')]]),
 P('Motivation comes from fair pay and rotas, clear standards, visible progress, respect and a say in the work. Recognition must be specific and fair.','الحافز من أجر وجداول عادلة ومعايير واضحة وتقدم ملموس واحترام ورأي في العمل، والتقدير محدد وعادل.'),
 H('Progressive discipline','الانضباط المتدرج'),
 OL(('Record facts; hear the employee.','وثق الوقائع واستمع للموظف.'),('Coaching and a written plan.','توجيه وخطة مكتوبة.'),('Formal warnings as company policy and law allow.','إنذارات رسمية وفق سياسة المنشأة والقانون.'),('Escalate with Human Resources; serious misconduct follows the legal procedure.','التصعيد مع الموارد البشرية، والمخالفة الجسيمة تتبع الإجراء القانوني.')),
 NOTE('Disciplinary steps, working hours and dismissal are legal matters. In Egypt the Labour Law No. 14 of 2025 applies from 1 September 2025; confirm details with HR or a lawyer. Other countries differ.','الإجراءات التأديبية وساعات العمل والفصل مسائل قانونية. في مصر يطبق قانون العمل رقم 14 لسنة 2025 من 1 سبتمبر 2025، فراجع التفاصيل مع الموارد البشرية أو محامٍ، وتختلف الدول.'))

ch('conflict', 'Conflict, wellbeing and respect at work', 'النزاعات وسلامة العاملين والاحترام',
 OL(('Separate the people; make the service safe.','افصل الطرفين وأمّن الخدمة.'),('Hear each privately; write facts, not adjectives.','استمع لكل منهما منفردًا واكتب وقائع لا أوصافًا.'),('Agree the shared standard and specific actions.','اتفقا على المعيار المشترك وإجراءات محددة.'),('Follow up on a date.','تابع في موعد محدد.')),
 P('Harassment, violence, discrimination and retaliation are never “kitchen culture”. Provide a reporting route that does not pass only through the accused person.','التحرش والعنف والتمييز والانتقام ليست «ثقافة مطبخ» أبدًا. ووفر طريقًا للإبلاغ لا يمر فقط بالشخص المشكو منه.'),
 UL(('Watch heat stress: water, breaks, ventilation.','راقب الإجهاد الحراري: ماء وراحة وتهوية.'),('Plan rest between late and early shifts.','خطط للراحة بين الوردية المتأخرة والمبكرة.'),('Prevent slips, cuts, burns and lifting injuries; record near misses.','امنع الانزلاق والجروح والحروق وإصابات الرفع وسجل الحوادث الوشيكة.')))

ch('scheduling', 'Scheduling and labour cost', 'الجدولة وتكلفة العمالة',
 P('Build the rota from forecast covers and events, then skills cover, legal hours and leave. Do not copy last week.','ابنِ الجدول من الإشغال المتوقع والمناسبات ثم تغطية المهارات والساعات القانونية والإجازات، ولا تنسخ الأسبوع السابق.'),
 TABLE([('Measure','المقياس'),('Formula','المعادلة'),('Worked example','مثال محسوب')], [
  [('Labour cost %','نسبة تكلفة العمالة'),('Labour cost ÷ sales × 100','تكلفة العمالة ÷ المبيعات × 100'),'180,000 ÷ 900,000 = 20%'],
  [('Covers per labour hour','الأغطية لكل ساعة عمل'),('Covers ÷ hours worked','الأغطية ÷ ساعات العمل'),'600 ÷ 120 = 5'],
  [('Hours needed','الساعات المطلوبة'),('Forecast covers ÷ target covers per hour','الأغطية المتوقعة ÷ المستهدف للساعة'),'750 ÷ 5 = 150 h'],
  [('Prime cost %','نسبة التكلفة الأولية'),('(Food and beverage cost + labour) ÷ sales × 100','(تكلفة الأغذية والمشروبات + العمالة) ÷ المبيعات × 100'),'(270,000 + 180,000) ÷ 900,000 = 50%']]),
 NOTE('Figures are illustrative. Targets depend on the concept, country and what each cost includes.','الأرقام توضيحية، والمستهدف يعتمد على نوع المنشأة والبلد ومكونات كل تكلفة.'),
 UL(('Cover every shift with a safety lead, a trained first aider where required and someone who knows allergens.','غطِّ كل وردية بمسؤول سلامة ومسعف مدرب حيث يلزم ومن يعرف مسببات الحساسية.'),('Publish early; record swaps.','انشر مبكرًا وسجل التبديلات.')))

ch('briefings', 'Briefings, handover, meetings and planning', 'الاجتماعات القصيرة والتسليم والتخطيط',
 TABLE([('Pre-service briefing (10 min)','اجتماع ما قبل الخدمة (10 دقائق)'),('Content','المحتوى')], [
  [('Business','الأعمال'),('Covers, VIPs, events, timings','الإشغال وكبار الضيوف والمناسبات والمواعيد')],[('Guests’ needs','احتياجات الضيوف'),('Allergies and special diets, with the person responsible','الحساسية والأنظمة الخاصة مع المسؤول')],
  [('Menu','القائمة'),('Changes, unavailable items, tasting','التغييرات والأصناف غير المتاحة والتذوق')],[('Safety and one focus','السلامة وهدف واحد'),('One hazard and one quality target','خطر واحد وهدف جودة واحد')]]),
 H('Handover log','سجل التسليم'),
 UL(('Stock, items cooling (with start time and temperature), equipment faults, guest issues, unfinished prep, orders due.','المخزون، والأصناف قيد التبريد (بوقت البدء والحرارة)، وأعطال المعدات، ومشكلات الضيوف، والتحضير الناقص، والطلبيات المستحقة.')),
 P('Meetings need an agenda, decisions, owners and dates. Planning runs daily (prep), weekly (rota, orders), monthly (cost, training) and yearly (budget, menu cycle, maintenance, audits).','للاجتماع جدول أعمال وقرارات ومسؤولون ومواعيد. والتخطيط يومي (التحضير) وأسبوعي (الجداول والطلبيات) وشهري (التكلفة والتدريب) وسنوي (الميزانية ودورة القوائم والصيانة والتدقيق).'))

ch('luxury', 'Luxury hotel standards', 'معايير الفنادق الفاخرة',
 P('Luxury is consistency and anticipation: the same dish and welcome on a quiet day and a full house. Brand and rating schemes publish their own requirements; follow the current document of your property, not memory.','الفخامة ثبات واستباق: الطبق والترحيب نفسه في الهدوء والامتلاء. وللعلامات وجهات التصنيف متطلباتها المنشورة، فاتبع وثيقة منشأتك الحالية لا الذاكرة.'),
 UL(('Guest preference and allergy record handled with privacy.','سجل تفضيلات الضيف وحساسيته مع حفظ الخصوصية.'),('Written plating photos and tasting before service.','صور معتمدة للتقديم وتذوق قبل الخدمة.'),('Room service, VIP amenities and banquets held to the same safety limits.','خدمة الغرف وضيافة كبار الزوار والولائم بحدود السلامة نفسها.'),
    ('Service recovery: listen, apologise, act within authority, record, fix the cause.','معالجة الشكوى: استمع واعتذر وتصرف ضمن صلاحيتك وسجل وعالج السبب.'),('Sustainability: responsible sourcing and measured waste reduction, without unproven claims.','الاستدامة: توريد مسؤول وتقليل هدر مقاس دون ادعاءات غير مثبتة.')))

import content_management_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('Who normally runs one station?','من يدير عادة محطة واحدة؟'), [('Chef de Partie','رئيس المحطة'),('Executive Chef','الشيف التنفيذي'),('Commis','الكوميه')], 0, ('The station has one owner.','للمحطة مسؤول واحد.')),
 (('A closed-loop call means:','النداء المغلق يعني:'), [('Shouting once','الصياح مرة'),('The receiver repeats the message','تكرار المستلم للرسالة'),('No talking at the pass','الصمت عند الباس')], 1, ('Repetition confirms it.','التكرار يؤكد الفهم.')),
 (('Labour 60,000 and sales 250,000 give:','عمالة 60,000 ومبيعات 250,000 تساوي:'), [('24%','24%'),('41.7%','41.7%'),('4.2%','4.2%')], 0, ('60,000 ÷ 250,000.','60,000 ÷ 250,000.')),
 (('Before saying a task is learned, you should:','قبل اعتبار المهمة مكتسبة عليك:'), [('Ask “understood?”','أن تسأل «فهمت؟»'),('Observe it done to standard','أن تشاهد أداءها بالمعيار'),('Send a message','أن ترسل رسالة')], 1, ('Teach-back and observation.','إعادة الشرح والملاحظة.')),
]
_DISTRACTOR = [('Restaurant manager','مدير المطعم'),('Silence at the pass','صمت عند المنفذ'),('0.24%','0.24%'),('Trust the nod','ثق بالإيماءة')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Runs a briefing covering allergies and one focus','يدير اجتماعًا يشمل الحساسية وهدفًا واحدًا'), ('Delegates with standard, deadline and check','يفوّض بمعيار وموعد ومراجعة'),
             ('Gives situation–behaviour–impact feedback','يقدم ملاحظة: موقف وسلوك وأثر'), ('Builds a rota from a forecast with skill cover','يبني جدولًا من التوقعات مع تغطية المهارات'),
             ('Writes a complete handover','يكتب تسليمًا مكتملًا'), ('Calculates labour and prime cost','يحسب تكلفة العمالة والتكلفة الأولية')]
REFS = [('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1'),
        ('Egypt. Labour Law No. 14 of 2025 (record at UNEP LEAP).', 'https://leap.unep.org/en/countries/eg/national-legislation/law-no-14-2025-promulgating-labour-law'),
        ('Escoffier, A. (1903). <i>Le Guide Culinaire</i>.', None)]
REFS += X.EXTRA_REFS
