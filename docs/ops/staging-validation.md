# التحقق على Staging

الحالة (2027-01-02): **لم يُختبر أي شيء على مشروع مستضاف أو على هاتف حقيقي بعد.** الإنتاج: NO-GO.

## المشاريع
| المشروع | المعرّف | الحالة عند الفحص |
|---|---|---|
| الإنتاج `chefahmedshokry's Project` | `urizurpevvnlegkwvkzq` | **INACTIVE** (السبب غير معروف؛ لم يُغيَّر) |
| القديم `chef-ahmed-shokry-haccp-test` (eu-west-2، PostgreSQL 17، أُنشئ 2026-12-27) | `wichktbqcwagdolsppgn` | ACTIVE_HEALTHY، فارغ |

القديم: لا جداول ولا دوال للتطبيق، لا مستخدمين، لا ملفات تخزين، لا migrations، لا edge functions، ولم تظهر طلبات
في سجلات آخر 24 ساعة (ما قبلها لم يُفحص). إعدادات الموقع لا تشير إليه.
النسخة الاحتياطية: **لا توجد**، ولا توجد بيانات تطبيق لنسخها. إعدادات Auth والمفاتيح لا يشملها أي dump.

## المعتمد (2027-01-02): المشروع القديم هو Staging
معرّفه أُزيل من قائمة المنع **على فرع `staging/haccp-preview` فقط**؛ على `fix/haccp-real-backend` ما زال ممنوعاً.
الإنتاج ممنوع على الفرعين. لا إيقاف ولا إنشاء لأي مشروع.

## الأسرار الخمسة
المكان: GitHub، بيئة `haccp-staging` (Environment secrets، لا Repository secrets)، ومقيدة بفرع
`staging/haccp-preview`. القيم من مشروع **Staging فقط**. لا تُرسل في أي محادثة أو تقرير أو ملف.

| الاسم | ما هو | من يستخدمه | حساسيته |
|---|---|---|---|
| `HACCP_STAGING_REF` | `wichktbqcwagdolsppgn` | الفحص والـdrill | غير سري |
| `HACCP_STAGING_POOLER_HOST` | اسم مضيف Session pooler فقط | الفحص والـdrill | منخفضة |
| `HACCP_STAGING_DB_PASSWORD` | كلمة مرور قاعدة Staging | الفحص والـdrill | **سري** |
| `HACCP_STAGING_ANON_KEY` | مفتاح anon | الـdrill | عام بطبيعته |
| `HACCP_STAGING_SERVICE_ROLE_KEY` | مفتاح service_role | الـdrill: إنشاء حسابات وهمية | **سري جداً، يتجاوز RLS** |

بعد انتهاء الاختبار احذف السرّين الأخيرين الحساسين (كلمة المرور وservice_role) من GitHub.

## خطوات الهاتف (Safari) بالترتيب
قد تختلف أسماء القوائم قليلاً.
1. Supabase، مشروع `chef-ahmed-shokry-haccp-test` (تأكد من المعرّف): Authentication، أوقف
   **Allow new users to sign up**؛ ثم Multi-Factor وتأكد أن TOTP مفعّل.
2. عيّن كلمة مرور قاعدة البيانات (Database settings، Reset password). خذ Session pooler host من زر Connect،
   والمفتاحين من API Keys (تبويب legacy).
3. GitHub، المستودع: Settings، Environments، New environment باسم `haccp-staging`؛
   Deployment branches: اختر Selected وأضف `staging/haccp-preview` فقط؛ ثم أضف الأسرار الخمسة.
4. Actions، **Content AAL2 security regression**، Run workflow، الفرع `staging/haccp-preview`،
   suite = `staging-restore-check`، confirm = `DISPOSABLE`. (تجربة استعادة تُلغى في النهاية؛ تبقى القاعدة فارغة.)
5. **فقط إذا نجحت** الخطوة 4: شغّل مرة أخرى بـsuite = `staging`. (اختبارات Supabase المستضاف؛ تترك
   الجداول وحسابات وهمية في Staging.)
6. بعدها الاختبار اليدوي على رابط المعاينة: أنشئ حسابين وهميين من Authentication، Users؛ ودور المالك يُمنح
   بأمر SQL على Staging فقط.

## حدود تجربة الاستعادة
تنفّذ أوامر السكربت وفحوصه داخل معاملة واحدة ثم تلغيها. تثبت أن الاستعادة تمر بصلاحيات المشروع المستضاف
وأن النتيجة تطابق المصدر، ولا تثبت استعادة محفوظة (commit). قيم التسلسلات الموجودة مسبقاً في `auth` لا تتراجع.
الاستعادة المحفوظة على مشروع مستضاف تحتاج قاعدة فارغة بعد الـdrill، أي مسحاً يحتاج موافقة مستقلة.

## اختبار iPhone (Safari) على رابط المعاينة
سجّل لكل بند: نجح / فشل / لم يُختبر، مع صورة عند الفشل. بيانات وهمية فقط.
تأكد أولاً أن العنوان ينتهي بـ`.vercel.app` وليس `chef-ahmed-shokry.vercel.app`.

| # | الخطوة | المتوقع |
|---|---|---|
| 1 | `auth/login.html`: دخول المالك وإعداد TOTP | يفتح صفحة المالك بعد الرمز |
| 2 | رمز خاطئ | رسالة خطأ دون دخول |
| 3 | `auth/login.html?next=haccp` بحساب الموظف | يعود إلى `haccp-central.html` |
| 4 | `auth/staff-mfa.html`: الموظف يفعّل التحقق | Verified |
| 5 | `auth/staff-accounts.html`: المالك يفعّل الحساب | Saved |
| 6 | المالك ينشئ منشأتين ويربط الموظف بواحدة | الموظف لا يرى الأخرى |
| 7 | إنشاء سجل مركزي ثم إغلاق Safari وإعادة فتحه | السجل موجود |
| 8 | مراجعة السجل بحساب المدير، وفتح السجل التاريخي | النسخ والمراجعة ظاهرة |
| 9 | وضع الطيران: احفظ سجلاً، ثم أعد الاتصال | ينتظر ثم يُرسل مرة واحدة |
| 10 | `haccp-records.html`: سجل محلي، أعد فتح الصفحة | محفوظ على الجهاز |
| 11 | زر اللغة (عربي/إنجليزي) | النص والاتجاه صحيحان |
| 12 | زر «طباعة» ثم معاينة الطباعة | العربية متصلة ومن اليمين، بلا قص |
