/* Target positions: CV section order, suggested template and wording to choose from.
   These are suggestions only. Nothing here is added to a CV unless the chef taps it. */
(function (root) {
  'use strict';
  var LEAD = ['summary', 'skills', 'experience', 'certifications', 'awards', 'education', 'languages', 'references'];
  var STATION = ['summary', 'experience', 'skills', 'certifications', 'awards', 'education', 'languages', 'references'];
  var ENTRY = ['summary', 'education', 'certifications', 'experience', 'skills', 'languages', 'awards', 'references'];

  var TERMS = {
    executive: {
      en: { management: ['Multi-outlet kitchen leadership', 'Budget and food cost control', 'Menu engineering', 'Manpower planning', 'Supplier negotiation', 'Pre-opening'], safety: ['HACCP system ownership', 'Food safety audits'] },
      ar: { management: ['قيادة مطابخ متعددة المنافذ', 'ضبط الميزانية وتكلفة الطعام', 'هندسة قوائم الطعام', 'تخطيط العمالة', 'التفاوض مع الموردين', 'تجهيز ما قبل الافتتاح'], safety: ['مسؤولية نظام الهاسب', 'تدقيق سلامة الغذاء'] }
    },
    sous: {
      en: { management: ['Shift leadership', 'Staff rotas', 'Training and appraisal', 'Ordering and stock control', 'Recipe standardisation'], safety: ['HACCP monitoring', 'Allergen control'] },
      ar: { management: ['قيادة الوردية', 'جداول العمل', 'التدريب والتقييم', 'الطلبات ومراقبة المخزون', 'توحيد الوصفات'], safety: ['مراقبة الهاسب', 'ضبط مسببات الحساسية'] }
    },
    partie: {
      en: { kitchen: ['Section mise en place', 'À la carte service', 'Banqueting production', 'Supervising commis'], safety: ['Temperature records', 'Labelling and FIFO'] },
      ar: { kitchen: ['تجهيزات القسم (Mise en place)', 'خدمة الطلب من القائمة', 'إنتاج الولائم', 'الإشراف على المساعدين'], safety: ['سجلات الحرارة', 'الملصقات وتدوير المخزون'] }
    },
    pastry: {
      en: { kitchen: ['Laminated doughs', 'Chocolate tempering', 'Plated desserts', 'Viennoiserie', 'Petit fours', 'Sugar work'], safety: ['Allergen control', 'Egg and dairy handling'] },
      ar: { kitchen: ['العجائن المورقة', 'تقسية الشوكولاتة', 'حلويات الطبق', 'معجنات الإفطار (Viennoiserie)', 'البتي فور', 'أعمال السكر'], safety: ['ضبط مسببات الحساسية', 'تداول البيض والألبان'] }
    },
    commis: {
      en: { kitchen: ['Knife skills', 'Vegetable preparation', 'Stocks and basic sauces', 'Receiving and storage', 'Cleaning schedules'], safety: ['Personal hygiene', 'Basic food hygiene'] },
      ar: { kitchen: ['مهارات السكين', 'تحضير الخضروات', 'المرق والصلصات الأساسية', 'الاستلام والتخزين', 'جداول التنظيف'], safety: ['النظافة الشخصية', 'أساسيات صحة الغذاء'] }
    }
  };

  var P = {
    executiveChef: { en: 'Executive Chef', ar: 'الشيف التنفيذي', order: LEAD, terms: TERMS.executive, template: 'executive' },
    executiveSousChef: { en: 'Executive Sous Chef', ar: 'مساعد الشيف التنفيذي', order: LEAD, terms: TERMS.executive, template: 'executive' },
    sousChef: { en: 'Sous Chef', ar: 'سو شيف', order: STATION, terms: TERMS.sous, template: 'modern' },
    chefDeCuisine: { en: 'Chef de Cuisine', ar: 'شيف دي كوزين (رئيس المطبخ)', order: LEAD, terms: TERMS.executive, template: 'modern' },
    headChef: { en: 'Head Chef', ar: 'رئيس الطهاة', order: LEAD, terms: TERMS.executive, template: 'executive' },
    kitchenManager: { en: 'Kitchen Manager', ar: 'مدير المطبخ', order: LEAD, terms: TERMS.executive, template: 'twocolumn' },
    chefDePartie: { en: 'Chef de Partie', ar: 'شيف دي بارتي (رئيس قسم)', order: STATION, terms: TERMS.partie, template: 'classic' },
    pastryChef: { en: 'Pastry Chef', ar: 'شيف حلويات', order: STATION, terms: TERMS.pastry, template: 'modern' },
    commisChef: { en: 'Commis Chef', ar: 'مساعد طاهٍ (Commis)', order: ENTRY, terms: TERMS.commis, template: 'classic' }
  };
  var api = { list: P, ids: Object.keys(P), defaultOrder: STATION };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CVPositions = api;
})(this);
