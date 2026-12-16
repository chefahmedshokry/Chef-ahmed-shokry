from lib import t, P, H, UL, OL, NOTE, TABLE

CHAPTERS = []
def ch(slug, en, ar, *blocks):
    CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('standard-recipes', 'Standardized recipes and recipe yield', 'الوصفات القياسية وعائد الوصفة',
 P('A <b>standardized recipe</b> is a tested instruction that gives the same quality, quantity and cost each time in a specific kitchen. It is the base of purchasing, production, allergen information and costing.','<b>الوصفة القياسية</b> تعليمات مجرَّبة تعطي الجودة والكمية والتكلفة نفسها كل مرة في مطبخ محدد. وهي أساس الشراء والإنتاج ومعلومات الحساسية والتكلفة.'),
 H('How to standardize','كيف توحّد الوصفة؟'),
 OL(('Write ingredients by weight or volume with specification.','اكتب المكونات بالوزن أو الحجم مع المواصفة.'),('Cook it at least three times; record actual yield, time and equipment.','اطهها ثلاث مرات على الأقل وسجل العائد والوقت والمعدات الفعلية.'),('Taste with a panel and correct.','تذوقها لجنة ثم صحّح.'),('Fix portion size, plating photo and allergens.','ثبّت حجم الحصة وصورة التقديم ومسببات الحساسية.'),('Version and date it; recost when prices or suppliers change.','ضع رقم إصدار وتاريخًا وأعد التكلفة عند تغير الأسعار أو الموردين.')),
 P('<b>Scaling factor = required yield ÷ original yield.</b> 25 portions from a 10-portion recipe is ×2.5. Check seasoning, leavening, evaporation and vessel size; they do not always scale linearly.','<b>معامل التوسيع = العائد المطلوب ÷ العائد الأصلي.</b> 25 حصة من وصفة 10 حصص تعني ×2.5. راجع التتبيل ومواد الرفع والتبخر وحجم الوعاء فهي لا تتوسع خطيًا دائمًا.'))

ch('yield', 'Yield percentage, as-purchased and edible portion cost', 'نسبة العائد وتكلفة المشترى والجزء الصالح',
 P('<b>AP (as purchased)</b> is what you buy. <b>EP (edible portion)</b> is what you can serve. <b>Yield % = EP weight ÷ AP weight × 100.</b> <b>EP cost per kg = AP price per kg ÷ yield (as a decimal)</b>, after crediting any trim you really use.','<b>AP</b> هو ما تشتريه، و<b>EP</b> هو الجزء الصالح للتقديم. <b>نسبة العائد % = وزن الصالح ÷ وزن المشترى × 100.</b> و<b>تكلفة كجم الصالح = سعر كجم الشراء ÷ العائد (كسرًا عشريًا)</b>، بعد خصم قيمة القصاصات المستخدمة فعلًا.'),
 H('Worked butcher test (illustrative prices)','اختبار جزارة محسوب (أسعار افتراضية)'),
 TABLE([('Line','البند'),('Weight','الوزن'),('Value','القيمة')], [
  [('Whole tenderloin bought at 400/kg','فيليه كامل بسعر 400 للكجم'),('5000 g','5000 جم'),'2000.00'],
  [('Portionable meat','لحم قابل للتقطيع'),('3500 g','3500 جم'),('to be found','المطلوب حسابه')],
  [('Usable trim credited at 180/kg','قصاصات صالحة بقيمة 180 للكجم'),('600 g','600 جم'),'−108.00'],
  [('Waste and loss','هالك وفاقد'),('900 g','900 جم'),'0.00'],
 ]),
 P('Yield = 3500 ÷ 5000 = <b>70%</b>. Net cost = 2000 − 108 = 1892. EP cost per kg = 1892 ÷ 3.5 = <b>540.57</b>. A 200 g portion = <b>108.11</b>. Cost factor = 540.57 ÷ 400 = 1.3514: when the price changes, multiply the new price per kg by this factor, as long as yield and trim value hold.','العائد = 3500 ÷ 5000 = <b>70%</b>. صافي التكلفة = 2000 − 108 = 1892. تكلفة كجم الصالح = 1892 ÷ 3.5 = <b>540.57</b>. حصة 200 جم = <b>108.11</b>. معامل التكلفة = 540.57 ÷ 400 = 1.3514: عند تغير السعر اضرب سعر الكجم الجديد في المعامل ما دام العائد وقيمة القصاصات ثابتين.'),
 NOTE('<b>Purchase quantity = EP needed ÷ yield.</b> For 50 portions × 200 g = 10 kg EP: 10 ÷ 0.70 = 14.29 kg to buy.','<b>كمية الشراء = الصالح المطلوب ÷ العائد.</b> 50 حصة × 200 جم = 10 كجم صالح، فتشتري 10 ÷ 0.70 = 14.29 كجم.'))

ch('pricing', 'Food cost percentage, selling price and contribution margin', 'نسبة تكلفة الطعام وسعر البيع وهامش المساهمة',
 P('<b>Food cost % = food cost ÷ net food sales × 100.</b> <b>Contribution margin (CM) = selling price − food cost.</b> <b>Price from target % = plate cost ÷ target (decimal).</b> Use prices net of tax and service charge.','<b>نسبة تكلفة الطعام % = تكلفة الطعام ÷ صافي المبيعات × 100.</b> <b>هامش المساهمة = سعر البيع − تكلفة الطعام.</b> <b>السعر من النسبة المستهدفة = تكلفة الطبق ÷ النسبة (كسرًا).</b> استخدم أسعارًا صافية دون الضريبة ورسم الخدمة.'),
 TABLE([('Plate component','مكوّن الطبق'),('Cost','التكلفة')], [
  [('Tenderloin 200 g','فيليه 200 جم'),'108.11'],[('Garnish','المقبلات المصاحبة'),'29.00'],[('Sauce','الصلصة'),'12.89'],[('Total plate cost','إجمالي تكلفة الطبق'),'150.00']]),
 P('At a 32% target the calculated price is 150 ÷ 0.32 = 468.75. Listed at 480: food cost 31.25%, CM 330. The calculation is a floor check; the final price also depends on guest value, competitors, menu position and labour intensity. A lower percentage is not always more profit: 30% on a 100 dish leaves 70; 40% on a 300 dish leaves 180.','عند نسبة مستهدفة 32% يكون السعر المحسوب 150 ÷ 0.32 = 468.75. وعند عرضه بـ480: تكلفة الطعام 31.25% والهامش 330. الحساب فحص للحد الأدنى، والسعر النهائي يتأثر بقيمة الضيف والمنافسين وموقع الصنف وكثافة العمالة. والنسبة الأقل لا تعني ربحًا أكبر دائمًا: 30% على طبق بـ100 تترك 70، و40% على طبق بـ300 تترك 180.'))

ch('menu-engineering', 'Menu engineering, menu mix and profitability', 'هندسة القوائم ومزيج المبيعات والربحية',
 P('Menu engineering (Kasavana and Smith) classifies items within one category by <b>popularity</b> and <b>contribution margin</b>. Menu mix % = item sales ÷ total units sold. An item is popular if its mix is at least 70% of an equal share: (1 ÷ number of items) × 0.70. Margin is high if it is at least the weighted average CM.','تصنف هندسة القوائم (Kasavana وSmith) أصناف الفئة الواحدة حسب <b>الشعبية</b> و<b>هامش المساهمة</b>. نسبة المزيج = مبيعات الصنف ÷ إجمالي الوحدات. ويعد الصنف شائعًا إذا بلغ مزيجه 70% على الأقل من الحصة المتساوية: (1 ÷ عدد الأصناف) × 0.70. والهامش مرتفع إذا ساوى أو تجاوز المتوسط المرجح.'),
 TABLE([('Item','الصنف'),('Price','السعر'),('Cost','التكلفة'),('Sold','المباع'),'CM',('Mix','المزيج'),('Class','التصنيف')], [
  ['A','480','150','120','330','24%',('Star','نجم')],['B','320','80','260','240','52%',('Plowhorse','حصان العمل')],['C','520','210','60','310','12%',('Puzzle','لغز')],['D','260','100','60','160','12%',('Dog','كلب')]]),
 P('Popularity threshold = 0.70 ÷ 4 = 17.5%. Weighted average CM = 130,200 ÷ 500 = 260.40. Total sales 187,600; food cost 57,400 = 30.6%.','حد الشعبية = 0.70 ÷ 4 = 17.5%. متوسط الهامش المرجح = 130,200 ÷ 500 = 260.40. إجمالي المبيعات 187,600 وتكلفة الطعام 57,400 أي 30.6%.'),
 TABLE([('Class','التصنيف'),('Meaning','المعنى'),('Actions to test','إجراءات للتجربة')], [
  [('Star','نجم'),('Popular, high margin','شائع وهامش مرتفع'),('Protect quality and position; review price carefully','حافظ على الجودة والموقع وراجع السعر بحذر')],
  [('Plowhorse','حصان العمل'),('Popular, low margin','شائع وهامش منخفض'),('Reduce cost without reducing value; small price step; pair with profitable sides','قلل التكلفة دون إنقاص القيمة؛ زيادة سعر طفيفة؛ إقران بإضافات مربحة')],
  [('Puzzle','لغز'),('High margin, low sales','هامش مرتفع ومبيعات ضعيفة'),('Rename, reposition, train service staff, review price','تغيير الاسم والموقع وتدريب الخدمة ومراجعة السعر')],
  [('Dog','كلب'),('Low on both','منخفض في الاثنين'),('Redesign or remove, unless it has a necessary role','إعادة تصميم أو حذف ما لم يكن له دور ضروري')],
 ]),
 NOTE('Analyse a representative period, one category at a time, and consider labour, station load and allergen needs before deciding.','حلل فترة ممثلة، وفئة واحدة في كل مرة، وراعِ العمالة وضغط المحطات ومتطلبات الحساسية قبل القرار.'))

ch('portion', 'Portion control', 'ضبط الحصص',
 UL(('Define weight or volume in the recipe and issue the right tool: scale, scoop, ladle.','حدد الوزن أو الحجم في الوصفة ووفر الأداة المناسبة: ميزان أو مغرفة أو مكيال.'),('Pre-portion expensive items; spot-check during service.','قسّم الأصناف الغالية مسبقًا وافحص عشوائيًا أثناء الخدمة.'),('Use plating photos.','استخدم صور التقديم.')),
 P('<b>Cost of over-portioning:</b> 15 g extra on the tenderloin above = 0.015 × 540.57 = 8.11 per plate. At 40 plates a day for 30 days that is 9,730.','<b>تكلفة زيادة الحصة:</b> 15 جم زائدة على الفيليه السابق = 0.015 × 540.57 = 8.11 للطبق، ومع 40 طبقًا يوميًا لمدة 30 يومًا تصبح 9,730.'))

ch('purchasing', 'Purchasing specifications and supplier evaluation', 'مواصفات الشراء وتقييم الموردين',
 P('A purchase specification states exactly what is acceptable: name, grade or origin, size or cut, fat trim, pack, delivery temperature, shelf life on arrival, certification (for example halal) and substitution rules.','تحدد مواصفة الشراء المقبول بدقة: الاسم والدرجة أو المنشأ والحجم أو القطعية ونسبة الدهن والعبوة وحرارة التسليم والصلاحية المتبقية عند الاستلام والشهادات (مثل الحلال) وقواعد الاستبدال.'),
 TABLE([('Sample specification','مثال مواصفة'),('Requirement','المطلوب')], [
  [('Product','المنتج'),('Chilled chicken breast, boneless, skinless, halal','صدور دجاج مبردة دون عظم أو جلد، حلال')],
  [('Size','الحجم'),('180–220 g each','180–220 جم للقطعة')],
  [('Delivery','التسليم'),('5°C or below; intact vacuum or modified-atmosphere pack','5°م أو أقل؛ عبوة مفرغة أو معدلة الهواء سليمة')],
  [('Shelf life on arrival','الصلاحية عند الوصول'),('At least two thirds remaining','ثلثا المدة على الأقل')],
  [('Reject if','يرفض إذا'),('Off odour, slime, leaking pack, no traceability','رائحة غير طبيعية أو لزوجة أو تسريب أو غياب التتبع')]]),
 H('Weighted supplier score','تقييم المورد الموزون'),
 TABLE([('Criterion','المعيار'),('Weight','الوزن'),('Score /5','الدرجة /5'),('Weighted','الموزون')], [
  [('Food safety and documentation','سلامة الغذاء والمستندات'),'35%','4','1.40'],[('Quality to specification','مطابقة المواصفة'),'30%','4','1.20'],[('Delivery reliability','انتظام التوريد'),'20%','3','0.60'],[('Price and terms','السعر والشروط'),'15%','5','0.75'],[('Total','الإجمالي'),'100%','',('3.95 / 5','3.95 / 5')]]),
 P('Set a minimum food safety score that cannot be offset by a low price. Separate who orders, receives and pays where staffing allows.','ضع حدًا أدنى لدرجة سلامة الغذاء لا يعوضه السعر المنخفض. وافصل بين من يطلب ومن يستلم ومن يدفع ما أمكن.'))

ch('inventory', 'Receiving, inventory, par stock, FIFO and FEFO', 'الاستلام والمخزون وحد الأمان وFIFO وFEFO',
 P('At receiving, compare the delivery with the purchase order, specification and invoice: count, weigh, check temperature and dates, and record shortages with a credit note.','عند الاستلام قارن التوريد بأمر الشراء والمواصفة والفاتورة: عدّ وزن وافحص الحرارة والتواريخ وسجل العجز بإشعار دائن.'),
 P('<b>FIFO:</b> first in, first out. <b>FEFO:</b> first expired, first out, and it takes priority when dates differ from arrival order.','<b>FIFO:</b> الداخل أولًا يخرج أولًا. <b>FEFO:</b> الأقرب انتهاءً يخرج أولًا، وله الأولوية إذا اختلفت التواريخ عن ترتيب الوصول.'),
 P('<b>Par level = average daily use × delivery cycle or lead time (days) + safety stock.</b> Example: 12 kg × 2 + 8 = 32 kg. With 10 kg on hand and nothing on order, order 22 kg, subject to shelf life.','<b>حد المخزون Par = متوسط الاستهلاك اليومي × دورة أو مدة التوريد بالأيام + مخزون الأمان.</b> مثال: 12 كجم × 2 + 8 = 32 كجم. فإذا كان المتاح 10 ولا يوجد طلب قادم تطلب 22 كجم مع مراعاة الصلاحية.'),
 UL(('Count at the same time, with two people for high-value stock.','اجرد في التوقيت نفسه، وبشخصين للأصناف الغالية.'),('Value at a consistent method and record transfers between outlets.','قيّم بطريقة ثابتة وسجل التحويلات بين المنافذ.'),('Review slow-moving and near-date stock weekly.','راجع الراكد وقريب الانتهاء أسبوعيًا.')))

ch('waste', 'Waste control', 'التحكم في الهدر',
 TABLE([('Waste type','نوع الهدر'),('Cause','السبب'),('Control','الضابط')], [
  [('Spoilage','تلف'),('Over-ordering, poor rotation','شراء زائد وتدوير ضعيف'),('Par review, FEFO','مراجعة الحد وFEFO')],
  [('Preparation','تحضير'),('Poor cutting, unused trim','تقطيع ضعيف وقصاصات غير مستغلة'),('Butcher tests, approved trim uses','اختبارات الجزارة واستخدامات معتمدة')],
  [('Overproduction','إنتاج زائد'),('Weak forecast','توقع ضعيف'),('Batch cooking, forecast review','طهي على دفعات ومراجعة التوقع')],
  [('Plate waste','بقايا الأطباق'),('Portion too large or disliked item','حصة كبيرة أو صنف غير مرغوب'),('Portion and recipe review','مراجعة الحصة والوصفة')]]),
 P('Weigh and record waste by type and reason for two weeks, fix the largest cost first, then measure again. Never save unsafe food to reduce waste.','زن وسجل الهدر بنوعه وسببه أسبوعين، وعالج الأعلى تكلفة أولًا ثم أعد القياس. لا تحتفظ بغذاء غير آمن لتقليل الهدر.'))

ch('forecasting', 'Production forecasting and budgeting', 'توقع الإنتاج وإعداد الموازنة',
 P('<b>Forecast portions = expected covers × item menu mix.</b> 200 covers × 24% = 48 portions of item A; add an agreed buffer based on past accuracy and on whether surplus can be safely reused.','<b>الحصص المتوقعة = عدد الضيوف المتوقع × نسبة مزيج الصنف.</b> 200 ضيف × 24% = 48 حصة من الصنف A، مع هامش متفق عليه حسب دقة التوقع السابقة وإمكانية إعادة الاستخدام بأمان.'),
 OL(('Forecast covers and average spend by period, using bookings, history, season, events and religious calendar such as Ramadan.','توقع الضيوف ومتوسط الإنفاق لكل فترة من الحجوزات والسجل والموسم والفعاليات والمناسبات مثل رمضان.'),('Food sales × target food cost % = food budget. 360,000 × 31% = 111,600.','مبيعات الطعام × النسبة المستهدفة = موازنة الطعام. 360,000 × 31% = 111,600.'),('Plan purchasing and labour against it and review weekly.','خطط الشراء والعمالة عليها وراجع أسبوعيًا.')))

ch('variance', 'Food cost analysis, variance and profitability reporting', 'تحليل التكلفة والانحرافات وتقارير الربحية',
 P('<b>Actual food used = opening inventory + purchases − closing inventory.</b> Then adjust for transfers, staff meals and other non-sale uses according to your accounting policy.','<b>الاستهلاك الفعلي = مخزون أول المدة + المشتريات − مخزون آخر المدة.</b> ثم يعدَّل بالتحويلات ووجبات العاملين وغيرها من الاستخدامات غير البيعية حسب السياسة المحاسبية.'),
 TABLE([('Line','البند'),('Value','القيمة')], [
  [('Opening inventory','مخزون أول المدة'),'42,000'],[('+ Purchases','+ المشتريات'),'118,000'],[('− Closing inventory','− مخزون آخر المدة'),'38,000'],[('− Staff meals and transfers out','− وجبات العاملين والتحويلات'),'5,000'],[('Actual cost of food sold','التكلفة الفعلية للمبيعات'),'117,000'],[('Food sales','مبيعات الطعام'),'360,000'],[('Actual food cost %','النسبة الفعلية'),'32.5%'],[('Theoretical (recipes × units sold)','النظرية (الوصفات × المباع)'),'110,160 = 30.6%'],[('Variance','الانحراف'),('6,840 = 1.9 points','6,840 = 1.9 نقطة')]]),
 P('Investigate in order: counting and cut-off errors, unrecorded transfers, price changes, yield, portioning, waste, voids and unrecorded meals, then loss. Report sales, actual and theoretical cost, variance, top causes, actions, owner and date.','افحص بالترتيب: أخطاء الجرد وتوقيت القطع، والتحويلات غير المسجلة، وتغير الأسعار، والعائد، والحصص، والهدر، والإلغاءات والوجبات غير المسجلة، ثم الفقد. ويتضمن التقرير المبيعات والتكلفة الفعلية والنظرية والانحراف وأهم الأسباب والإجراءات والمسؤول والموعد.'))

ch('mistakes', 'Common mistakes and troubleshooting', 'الأخطاء الشائعة ومعالجتها',
 TABLE([('Mistake','الخطأ'),('Effect','الأثر'),('Correction','التصحيح')], [
  [('Costing from AP price without yield','التسعير من سعر الشراء دون العائد'),('Cost understated','تكلفة أقل من الحقيقة'),('Yield test','اختبار عائد')],
  [('Using prices including tax','استخدام أسعار شاملة الضريبة'),('Food cost % looks low','تبدو النسبة منخفضة'),('Use net sales','استخدم صافي المبيعات')],
  [('Forgetting oil, seasoning, garnish','إهمال الزيت والتتبيل والزينة'),('Hidden variance','انحراف خفي'),('Cost them or apply a documented allowance','احسبها أو طبق نسبة موثقة')],
  [('Removing a Dog without checking role','حذف صنف ضعيف دون مراجعة دوره'),('Guest need unmet','احتياج ضيف غير ملبى'),('Check dietary and group demand','راجع الاحتياجات الغذائية وطلب المجموعات')],
  [('One stock count error','خطأ في الجرد'),('False variance','انحراف زائف'),('Recount high-value items','أعد جرد الأصناف الغالية')]]))

import content_costing_ext as X
from ext_kit import build_quiz
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('5 kg bought, 3.5 kg usable. Yield?','اشتريت 5 كجم والصالح 3.5 كجم. ما العائد؟'), [('30%','30%'),('70%','70%'),('143%','143%')], 1, ('EP ÷ AP.','الصالح ÷ المشترى.')),
 (('Price 400, cost 120. Food cost %?','السعر 400 والتكلفة 120. ما النسبة؟'), [('30%','30%'),('33%','33%'),('70%','70%')], 0, ('120 ÷ 400.','120 ÷ 400.')),
 (('Popular item with low contribution margin is a:','صنف شائع بهامش منخفض هو:'), [('Star','نجم'),('Plowhorse','حصان العمل'),('Puzzle','لغز')], 1, ('High mix, low CM.','مزيج مرتفع وهامش منخفض.')),
 (('Need 7 kg EP at 70% yield. Buy:','تحتاج 7 كجم صالحًا بعائد 70%. تشتري:'), [('4.9 kg','4.9 كجم'),('9.1 kg','9.1 كجم'),('10 kg','10 كجم')], 2, ('7 ÷ 0.70.','7 ÷ 0.70.')),
 (('FEFO means:','تعني FEFO:'), [('First expired, first out','الأقرب انتهاءً يخرج أولًا'),('First entered, first out','الداخل أولًا يخرج أولًا'),('Free extra for orders','إضافة مجانية للطلبات')], 0, ('Dates take priority.','الأولوية للتاريخ.')),
 (('Opening 10,000, purchases 30,000, closing 12,000. Used:','أول المدة 10,000 والمشتريات 30,000 وآخر المدة 12,000. الاستهلاك:'), [('28,000','28,000'),('32,000','32,000'),('52,000','52,000')], 0, ('10 + 30 − 12 thousand.','10 + 30 − 12 ألفًا.')),
 (('With 5 items, the popularity threshold is:','مع 5 أصناف يكون حد الشعبية:'), [('20%','20%'),('14%','14%'),('70%','70%')], 1, ('0.70 ÷ 5.','0.70 ÷ 5.')),
]

_DISTRACTOR = [('7%','7%'),('0.3%','0.3%'),('Dog','كلب'),('7 kg','7 كجم'),('First eaten, first out','ما أُكل أولًا يخرج أولًا'),('42,000','42,000'),('7%','7%')]
QUIZ = build_quiz(_OLD_QUIZ, _DISTRACTOR, X.EXTRA_QUIZ)

CHECKLIST = [('Standardizes and costs one recipe','يوحد وصفة ويحسب تكلفتها'),('Performs a yield or butcher test','ينفذ اختبار عائد أو جزارة'),('Writes a purchase specification','يكتب مواصفة شراء'),('Receives a delivery against order and specification','يستلم توريدًا مقابل الأمر والمواصفة'),('Sets a par level and order quantity','يحدد حد المخزون وكمية الطلب'),('Runs a menu engineering analysis and proposes actions','يحلل القائمة ويقترح إجراءات'),('Explains a food cost variance','يفسر انحراف تكلفة الطعام')]

FORMS = [
 ('inventory-sheet','Inventory sheet','ورقة الجرد', [('Item','الصنف'),('Unit','الوحدة'),('Par','المخزون القياسي'),('On hand','المتاح'),('Unit price','سعر الوحدة'),('Nearest expiry','أقرب انتهاء')]),
 ('purchase-spec','Purchase specification','مواصفة الشراء', [('Product','المنتج'),('Grade / cut / size','الدرجة / القطعية / الحجم'),('Pack','العبوة'),('Delivery °C','حرارة التسليم'),('Shelf life on arrival','الصلاحية عند الوصول'),('Reject if','يرفض إذا')]),
 ('supplier-score','Supplier evaluation','تقييم المورد', [('Supplier','المورد'),('Safety /5','السلامة /5'),('Quality /5','الجودة /5'),('Delivery /5','التوريد /5'),('Price /5','السعر /5'),('Decision','القرار')]),
 ('waste-log','Waste log','سجل الهدر', [('Date','التاريخ'),('Item','الصنف'),('Weight g','الوزن جم'),('Type','النوع'),('Reason','السبب'),('Cost','التكلفة')]),
]

REFS = [
 ('Kasavana, M. L., &amp; Smith, D. I. (1982). <i>Menu Engineering: A Practical Guide to Menu Analysis</i>. Hospitality Publications.', None),
 ('Dopson, L. R., &amp; Hayes, D. K. <i>Food and Beverage Cost Control</i>. Wiley.', None),
 ('The Culinary Institute of America (2024). <i>The Professional Chef</i>, 10th ed. Wiley. ISBN 978-1-119-49095-1.','https://www.wiley-vch.de/en/areas-interest/hospitality-culinary/the-professional-chef-978-1-119-49095-1'),
]
REFS += X.EXTRA_REFS
