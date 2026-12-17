from lib import t, P, H, UL, OL, NOTE, TABLE
from recipe_kit import I, R

CHAPTERS = []
def ch(slug, en, ar, *blocks): CHAPTERS.append((slug, en, ar, ''.join(blocks)))

ch('functionality', 'Pastry fundamentals and ingredient functionality', 'أساسيات الحلواني ووظائف المكونات',
 TABLE([('Ingredient','المكون'),('Function','الوظيفة')], [
  [('Flour and starch','الدقيق والنشا'),('Structure and thickening','البنية والتكثيف')],[('Sugar','السكر'),('Sweetness, tenderness, moisture, colour, freezing point','الحلاوة والطراوة والرطوبة واللون ونقطة التجمد')],[('Fat','الدهن'),('Shortening, aeration, lamination, flavour','تقصير العجين والتهوية والتوريق والنكهة')],[('Egg','البيض'),('Coagulation, foaming, emulsifying','التخثر والرغوة والاستحلاب')],[('Dairy','الألبان'),('Water, fat, proteins, browning','ماء ودهن وبروتين وتحمير')],[('Leaveners','الروافع'),('Gas by chemical, air or steam','غاز بالكيمياء أو الهواء أو البخار')]]),
 NOTE('Pastry is formulation: weigh everything, including liquids, and change one variable at a time.', 'الحلواني تركيبة دقيقة: زن كل شيء حتى السوائل، وغير عاملًا واحدًا كل مرة.'))

ch('sugar', 'Sugar science and sugar work', 'علم السكر والعمل بالسكر',
 TABLE([('Stage','المرحلة'),('Temperature, approx.','الحرارة تقريبًا'),('Use','الاستخدام')], [
  [('Thread','الخيط'),'106–112°C',('Syrups','الشربات')],[('Soft ball','الكرة الطرية'),'112–116°C',('Fondant, Italian meringue 116–121°C','الفوندان؛ والمارينج الإيطالي 116–121°م')],[('Firm / hard ball','الكرة المتماسكة / الصلبة'),'118–130°C',('Nougat, marshmallow','النوجا والمارشملو')],[('Soft / hard crack','الكسر اللين / الصلب'),'132–154°C',('Brittles, pulled sugar','الحلوى الهشة والسكر المسحوب')],[('Caramel','الكراميل'),'160–180°C',('Sauces, decorations','الصلصات والزينة')]]),
 P('Glucose syrup, invert sugar or a little acid limit crystallisation. Brush the pan sides with water and do not stir a boiling syrup. Altitude changes boiling behaviour. Sugar burns are severe: keep cold water ready and wear protection.', 'الجلوكوز والسكر المحول وقليل الحمض تقلل التبلور. امسح جوانب القدر بالماء ولا تقلب الشربات المغلي. الارتفاع يغير سلوك الغليان. حروق السكر خطيرة: جهز ماءً باردًا وارتدِ الحماية.'))

ch('gels-eggs', 'Eggs, dairy, gelatin, pectin and starch', 'البيض والألبان والجيلاتين والبكتين والنشا',
 UL(('<b>Gelatin:</b> bloom in cold water (about 5 parts), melt gently, do not boil. Sheets differ by “bloom” strength. Use certified halal bovine or fish gelatin.','<b>الجيلاتين:</b> يشرب ماء باردًا (نحو 5 أضعاف) ويذاب برفق دون غليان، وتختلف قوته (Bloom). استخدم بقريًا أو سمكيًا معتمدًا حلالًا.'),('<b>Pectin:</b> high-methoxyl needs high sugar and acid; low-methoxyl gels with calcium.','<b>البكتين:</b> عالي الميثوكسيل يحتاج سكرًا وحمضًا مرتفعين، ومنخفضه يتهلم بالكالسيوم.'),('<b>Starch:</b> cornstarch custards must boil briefly to thicken fully.','<b>النشا:</b> كاسترد النشا يحتاج غليانًا قصيرًا ليكتمل تكثيفه.'),('Fresh pineapple, kiwi and papaya enzymes stop gelatin setting; cook them first.','إنزيمات الأناناس والكيوي والبابايا الطازجة تمنع تماسك الجيلاتين فاطهها أولًا.'),('Use pasteurised egg wherever it is not cooked through.','استخدم البيض المبستر في كل ما لا ينضج تمامًا.')))

ch('creams', 'Custards, crèmes, mousses and ganache', 'الكاسترد والكريمات والموس والجاناش',
 TABLE([('Preparation','التحضير'),('Method','الطريقة'),('Target','الهدف')], [
  [('Crème anglaise','كريم أنجليز'),('Temper yolks; stir over gentle heat','معادلة الصفار مع التقليب على نار هادئة'),('82–85°C, coats spoon','82–85°م تغلف الملعقة')],[('Pastry cream','كريم باتسيير'),('Starch-bound; boil while whisking','مربوط بالنشا ويغلى مع الخفق'),('Boil 1–2 min','يغلي 1–2 دقيقة')],[('Baked custard','كاسترد الفرن'),('Water bath, 140–160°C','حمام مائي 140–160°م'),('Set with slight wobble','تماسك باهتزاز خفيف')],[('Mousse','موس'),('Base plus aeration, folded','أساس مع تهوية بالطي'),('Light, holds shape','خفيف يحتفظ بشكله')],[('Ganache','جاناش'),('Hot cream onto chocolate; emulsify from centre','كريمة ساخنة على الشوكولاتة واستحلاب من المنتصف'),('Glossy; ratio sets firmness','لامع والنسبة تحدد القوام')]]))

ch('cakes-doughs', 'Cakes, choux, shortcrust, puff pastry and croissants', 'الكيك وعجينة الشو والعجائن القصيرة والمورقة والكرواسون',
 TABLE([('Product','المنتج'),('Principle','المبدأ'),('Key control','الضابط الأساسي')], [
  [('Sponge','الإسفنج'),('Egg foam','رغوة البيض'),('Fold gently; bake at once','طي برفق وخبز فوري')],[('Pound cake','كيك الباوند'),('Creamed butter and sugar','كريمة الزبدة والسكر'),('Ingredients at about 20°C','مكونات نحو 20°م')],[('Choux','الشو'),('Cooked paste; steam lifts','عجينة مطهوة يرفعها البخار'),('Dry the panade; do not open early','جفف العجينة ولا تفتح الفرن مبكرًا')],[('Shortcrust / tart','العجينة القصيرة / التارت'),('Fat limits gluten','الدهن يحد الجلوتين'),('Do not overwork; rest cold','لا تفرط في العجن وأرِح باردة')],[('Puff','المورقة'),('Layers lifted by steam','طبقات يرفعها البخار'),('Cold butter, rests between turns','زبدة باردة وراحة بين الطيات')],[('Croissant','الكرواسون'),('Laminated yeast dough','عجين مخمر مورق'),('Proof at 24–27°C so butter stays in','تخمير 24–27°م حتى لا تسيل الزبدة')]]),
 P('<b>Entremet:</b> a composed cake of base, crunch, insert, mousse and glaze, built in a ring and usually assembled frozen. Plan textures and acidity before shapes.', '<b>الأنتروميه:</b> كيكة مركبة من قاعدة وقرمشة وحشوة داخلية وموس وتغطية تبنى في حلقة وغالبًا بالتجميد. خطط القوام والحموضة قبل الشكل.'))

ch('frozen', 'Ice creams, sorbets and frozen desserts', 'الآيس كريم والسوربيه والحلويات المجمدة',
 P('Freezing texture depends on water, sugars, fat, solids and air (overrun). More dissolved sugar lowers the freezing point and softens. Churn cold mix quickly for small ice crystals, then harden. Pasteurise ice cream mix, cool fast, age at ≤5°C, clean the machine daily as the maker states. Do not refreeze melted product.', 'قوام المجمدات يعتمد على الماء والسكريات والدهن والمواد الصلبة والهواء (Overrun). زيادة السكر الذائب تخفض نقطة التجمد وتطري. اخفق الخليط باردًا بسرعة لبلورات صغيرة ثم صلبه. بستر خليط الآيس كريم وبرده سريعًا وعتقه عند 5°م أو أقل ونظف الماكينة يوميًا حسب الشركة، ولا تعد تجميد الذائب.'))

ch('chocolate', 'Chocolate tempering and crystallisation', 'تقسية الشوكولاتة وتبلورها',
 P('Cocoa butter can crystallise in several forms. <b>Tempering</b> creates enough of the stable form V for gloss, snap and clean release. Compound coating with other fats does not need tempering.', 'تتبلور زبدة الكاكاو بعدة أشكال. و<b>التقسية</b> تكوّن قدرًا كافيًا من الشكل المستقر V فيعطي اللمعان والكسرة والخروج النظيف من القالب. أما الشوكولاتة المركبة بدهون أخرى فلا تحتاجها.'),
 TABLE([('Chocolate','الشوكولاتة'),('Melt','الإذابة'),('Cool to','التبريد إلى'),('Work at','درجة العمل')], [
  [('Dark','الداكنة'),'45–50°C','27–28°C','31–32°C'],[('Milk','بالحليب'),'40–45°C','26–27°C','29–30°C'],[('White','البيضاء'),'40–45°C','25–26°C','28–29°C']]),
 P('Follow the maker’s curve. Keep water out. <b>Fat bloom</b> is grey streaking from unstable crystals or heat; <b>sugar bloom</b> is roughness from moisture. Test a strip: it should set glossy within about 3–5 minutes at about 20°C.', 'اتبع منحنى المصنع وأبعد الماء. <b>التزهر الدهني</b> خطوط رمادية من بلورات غير مستقرة أو حرارة، و<b>السكري</b> خشونة من الرطوبة. اختبر شريطًا: يتماسك لامعًا خلال 3–5 دقائق عند نحو 20°م.'))

ch('plating-storage', 'Dessert plating, storage, shelf life and troubleshooting', 'تقديم الحلوى والتخزين ومعالجة العيوب',
 UL(('A plate needs a focal item, contrast of temperature and texture, acidity and restraint. Everything should be edible.','يحتاج الطبق عنصرًا رئيسيًا وتباين حرارة وقوام وحموضة واقتصادًا، وكل ما فيه يؤكل.'),('Cream and egg desserts: keep at ≤5°C. This guidance does not establish a shelf life; use only the documented, validated shelf life approved for the operation.','حلويات الكريمة والبيض تحفظ عند 5°م أو أقل. لا تحدد هذه الإرشادات مدة صلاحية؛ تستخدم فقط مدة صلاحية موثقة ومتحققًا منها ومعتمدة للمنشأة.'),('Declare gluten, milk, egg, nuts, peanuts, soy, sesame.','أعلن الجلوتين والحليب والبيض والمكسرات والفول السوداني والصويا والسمسم.'),('Vanilla extract and liqueurs contain alcohol; use alcohol-free paste in halal operations.','خلاصة الفانيليا والمشروبات المنكهة تحتوي كحولًا، استخدم معجونًا خاليًا منه في المنشآت الحلال.')),
 TABLE([('Fault','العيب'),('Cause','السبب'),('Fix','الإصلاح')], [
  [('Curdled custard','كاسترد متخثر'),('Overheated','حرارة زائدة'),('Blend at once over ice; prevent with thermometer','اخلط فورًا فوق ثلج والوقاية بالترمومتر')],[('Split ganache','جاناش منفصل'),('Fat separated','انفصال الدهن'),('Whisk in a little warm cream','اخفق قليل كريمة دافئة')],[('Flat choux','شو منبسط'),('Wet paste, door opened','عجينة رطبة أو فتح الفرن'),('Dry more; keep closed','جفف أكثر وأبقِ مغلقًا')],[('Soggy tart base','قاعدة تارت طرية'),('Under-baked, wet filling','خبز ناقص وحشوة رطبة'),('Blind bake; seal','اخبزها فارغة واعزلها')]]))

PS = ('Keep covered at ≤5°C. This recipe does not establish a shelf life; follow the operation-approved validated date-marking plan.','يحفظ مغطى عند 5°م أو أقل. لا تحدد هذه الوصفة مدة صلاحية؛ اتبع خطة التأريخ المتحقق منها والمعتمدة للمنشأة.')
def Y(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate,store=PS,ccp=('Cook the egg or use pasteurised egg. Chill in a shallow tray: 57°C to 21°C within 2 h, then to ≤5°C within a total of 6 h from 57°C (FDA Food Code 2026 §3-501.14); keep at 5°C or below.','اطهُ البيض أو استخدم البيض المبستر. برّد في صينية ضحلة: من 57°م إلى 21°م خلال ساعتين، ثم إلى 5°م أو أقل خلال مدة إجمالية لا تتجاوز 6 ساعات من 57°م (FDA Food Code 2026 البند 3-501.14)؛ واحفظ عند 5°م أو أقل.')):
    return R(code,en,ar,cat,yld,portion,prep,cook,ing,method,temp,tex,app,flav,al,mist,note,plate,unit='g',store=store,ccp=ccp)
RECIPES = [
 Y('PDC-001','Pastry Cream','كريم باتسيير',('Cream','كريمة'),1200,60,15,10,[I('Milk','حليب',1000,'ml'),I('Sugar','سكر',200),I('Egg yolks','صفار بيض',160),I('Cornstarch','نشا',90),I('Butter','زبدة',60),I('Alcohol-free vanilla paste','معجون فانيليا دون كحول',10)],
  [('Heat milk with half the sugar.','سخن الحليب بنصف السكر.'),('Whisk yolks, sugar and starch.','اخفق الصفار والسكر والنشا.'),('Temper, return and boil, whisking, 1–2 minutes.','عادل وأعد للقدر واغلِ مع الخفق 1–2 دقيقة.'),('Add butter and vanilla; film the surface; chill in a shallow tray.','أضف الزبدة والفانيليا وغطِّ السطح وبرد في صينية ضحلة.')],('Full boil','غليان كامل'),('Thick, smooth','سميك ناعم'),('Pale yellow','أصفر فاتح'),('Vanilla dairy','فانيليا وألبان'),('Milk, egg','الحليب والبيض'),('Under-boiling: it thins.','الغليان الناقص فيرتخي.'),('About 20 portions of 60 g.','نحو 20 حصة × 60 جم.'),('As filling.','تستخدم حشوة.')),
 Y('PDC-002','Dark Chocolate Mousse','موس الشوكولاتة الداكنة',('Mousse','موس'),1000,100,30,5,[I('Dark chocolate 64%','شوكولاتة داكنة 64%',300),I('Cream for base','كريمة للأساس',150,'ml'),I('Whipping cream','كريمة خفق',450,'ml'),I('Pasteurised egg white','بياض بيض مبستر',100),I('Sugar','سكر',50),I('Salt','ملح',2)],
  [('Make ganache with hot base cream and chocolate; cool to about 40°C.','اعمل جاناش بالكريمة الساخنة وبرده إلى نحو 40°م.'),('Whip cream to soft peaks.','اخفق الكريمة لقمم طرية.'),('Whisk white with sugar and salt to soft meringue.','اخفق البياض بالسكر والملح.'),('Fold meringue, then cream, into ganache.','اطوِ المارينج ثم الكريمة في الجاناش.'),('Portion; chill 4 h.','وزع وبرد 4 ساعات.')],('Ganache ~40°C; set ≤5°C','الجاناش نحو 40°م والتماسك 5°م'),('Airy, smooth','هوائي ناعم'),('Matte dark','داكن مطفي'),('Bittersweet','حلو مر'),('Milk, egg; soy (check chocolate)','الحليب والبيض، والصويا حسب الشوكولاتة'),('Cold ganache seizes; over-folding.','جاناش بارد يتحبب أو طي زائد.'),('No gelatin.','دون جيلاتين.'),('100 g with fresh fruit.','100 جم مع فاكهة.')),
 Y('PDC-003','Choux Pastry','عجينة الشو',('Dough','عجين'),1400,30,25,35,[I('Water','ماء',250,'ml'),I('Milk','حليب',250,'ml'),I('Butter','زبدة',220),I('Salt','ملح',8),I('Sugar','سكر',10),I('Flour','دقيق',280),I('Eggs (about)','بيض (تقريبًا)',480)],
  [('Boil liquids, butter, salt and sugar.','اغلِ السوائل والزبدة والملح والسكر.'),('Add flour at once; stir over heat until a film forms.','أضف الدقيق دفعة واحدة وقلب حتى تتكون طبقة بالقاع.'),('Cool slightly; beat in eggs gradually to a glossy V-ribbon.','برد قليلًا وأضف البيض تدريجيًا حتى شريط لامع على شكل V.'),('Pipe; bake 190°C about 30–35 minutes until dry and firm.','شكل بالكيس واخبز 190°م نحو 30–35 دقيقة حتى الجفاف.')],('190°C','190°م'),('Crisp hollow shell','قشرة مقرمشة مجوفة'),('Golden','ذهبي'),('Neutral, buttery','محايد زبدي'),('Gluten, egg, milk','الجلوتين والبيض والحليب'),('Adding all eggs blindly.','إضافة كل البيض دون مراقبة.'),('Egg amount depends on flour: add eggs until the paste forms a V-ribbon, and keep back any you do not need. Ingredients total about 1,500 g; yield is raw paste after boiling loss (about 1,400 g, an estimate, about 46 pieces of 30 g).','كمية البيض حسب الدقيق: أضف البيض حتى يتكون شريط V واحتفظ بما لا تحتاجه. مجموع المكونات نحو 1,500 جم؛ والعائد عجين نيء بعد فاقد الغليان (نحو 1,400 جم تقدير، أي نحو 46 قطعة × 30 جم).'),('Fill with PDC-001.','تحشى بـ PDC-001.'),store=('Fill close to service; freeze unfilled shells.','تحشى قرب التقديم وتجمد الفارغة.'),ccp=('Bake fully; refrigerate once filled.','اخبز تمامًا وتبرد بعد الحشو.')),
 Y('PDC-004','Om Ali','أم علي',('Baked dessert','حلوى فرن'),2000,200,20,25,[I('Baked puff pastry','عجينة مورقة مخبوزة',400),I('Milk','حليب',1200,'ml'),I('Cream','كريمة',250,'ml'),I('Sugar','سكر',160),I('Raisins','زبيب',80),I('Mixed nuts','مكسرات مشكلة',120),I('Coconut','جوز هند',40)],
  [('Break pastry into a dish with nuts, raisins and coconut.','فتت العجينة في طاجن مع المكسرات والزبيب وجوز الهند.'),('Heat milk and sugar to a boil.','سخن الحليب والسكر للغليان.'),('Pour over; spread cream on top.','اسكب وافرد الكريمة.'),('Bake 220°C until bubbling and browned.','اخبز 220°م حتى الفوران والتحمير.')],('220°C; centre ≥74°C','220°م والقلب 74°م أو أعلى'),('Soft, creamy, crisp top','طري كريمي بوجه مقرمش'),('Golden','ذهبي'),('Milky, nutty','لبني بالمكسرات'),('Gluten, milk, nuts; check pastry fat','الجلوتين والحليب والمكسرات، وتحقق من دهن العجينة'),('Cold milk: soggy.','حليب بارد يعجنها.'),('Use certified halal pastry.','استخدم عجينة معتمدة حلالًا.'),('200 g hot.','200 جم ساخنة.'),store=('Serve hot; or cool fast, ≤5°C, 1 day.','تقدم ساخنة أو تبرد سريعًا وتحفظ يومًا.')),
]
import content_pastry_ext as X
CHAPTERS[:] = [(s, en, ar, X.OBJ.get(s, '') + blocks + X.EXT.get(s, '')) for s, en, ar, blocks in CHAPTERS]
_OLD_QUIZ = [
 (('Working temperature of tempered dark chocolate:','درجة عمل الداكنة المقساة:'),[('45°C','45°م'),('31–32°C','31–32°م'),('20°C','20°م')],1,('Check the maker’s curve.','راجع منحنى المصنع.')),
 (('Crème anglaise is cooked to about:','يطهى كريم أنجليز إلى نحو:'),[('100°C','100°م'),('82–85°C','82–85°م'),('55°C','55°م')],1,('Above this it scrambles.','فوقها يتخثر.')),
 (('Choux rises mainly from:','ينتفخ الشو أساسًا بـ:'),[('Yeast','الخميرة'),('Steam','البخار'),('Baking soda','البيكربونات')],1,('Water turns to steam.','الماء يتبخر.')),
 (('Fresh pineapple in a gelatin mousse:','الأناناس الطازج في موس بالجيلاتين:'),[('Stops setting','يمنع التماسك'),('Sets harder','يزيد التماسك'),('No effect','لا يؤثر')],0,('Cook it first.','اطهه أولًا.')),
]
_DISTRACTOR = [('60°C','60°م'),('120°C','120°م'),('Cold water','ماء بارد'),('Makes no difference','لا فرق')]

def _build_quiz():
    base = []
    for (q, opts, ans, why), d in zip(_OLD_QUIZ, _DISTRACTOR):
        base.append((q, opts[ans], [o for i, o in enumerate(opts) if i != ans] + [d], why))
    base += list(X.EXTRA_QUIZ)
    out = []
    for n, (q, correct, others, why) in enumerate(base):
        pos = (n * 3 + 1) % 4
        out.append((q, others[:pos] + [correct] + others[pos:], pos, why))
    return out

QUIZ = _build_quiz()
assert len(QUIZ) == 12 and all(len(o) == 4 for _, o, _, _ in QUIZ)

CHECKLIST = [('Tempers chocolate and passes a strip test','يقسي الشوكولاتة وينجح باختبار الشريط'),('Makes custards without curdling','يصنع الكاسترد دون تخثر'),('Laminates with distinct layers','يورق بطبقات واضحة'),('Plates a balanced dessert','يقدم طبق حلوى متوازنًا')]
REFS = [('Gisslen, W. <i>Professional Baking</i>. Wiley.',None),('Friberg, B. <i>The Professional Pastry Chef</i>. Wiley.',None),('McGee, H. (2004). <i>On Food and Cooking</i>. Scribner.',None),('U.S. FDA. <i>Food Code 2026</i>.','https://www.fda.gov/media/194741/download?attachment')]

REFS += X.EXTRA_REFS
