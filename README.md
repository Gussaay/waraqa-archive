# أرشيف الورّاقة — Waraqa Archive

نظام أرشفة مستندات خاص ومتكامل: **Paperless-ngx** للأرشفة والتصنيف والبحث،
و**Waraqa** لقراءة المستندات العربية الممسوحة ضوئياً بدقة تحفظ التشكيل.

## كيف يعمل
1. ضع المستند العربي (PDF أو صورة) في مجلد `inbox-arabic/`.
2. خدمة `waraqa-ocr` تقرأه بـWaraqa (أوفلاين، على CPU) وتنتج PDF قابلاً للبحث
   وملف JSON فيه النص بنسختين: دقيقة بالتشكيل، ومجرّدة منه للبحث المرن.
3. الناتج يدخل مجلد `consume/` فيلتقطه Paperless-ngx، يصنّفه بالوسوم
   والمرسل ونوع المستند، ويجعله قابلاً للبحث بالنص الكامل.
4. المستندات غير العربية يمكن وضعها مباشرة في `consume/`، وPaperless
   يقرأها بـTesseract (عربي + إنجليزي مضبوطين افتراضياً).

## التشغيل
```bash
cp .env.example .env   # عدّل المفاتيح وكلمات السر
docker compose up -d
docker compose exec webserver createsuperuser
```
ثم افتح http://localhost:8000

## المتطلبات
- Docker + Docker Compose
- 4GB RAM مريحة (2GB حد أدنى)، وتخزين يكبر مع حجم الأرشيف
- النسخ الاحتياطي لمجلدات `media` وقاعدة البيانات مسؤولية المشغّل

## التراخيص والفضل
- Paperless-ngx: GPL-3.0 — https://github.com/paperless-ngx/paperless-ngx
- Waraqa: Apache-2.0 — https://github.com/ieasybooks/waraqa
- كل مكوّن يعمل في حاويته الخاصة دون تعديل كوده؛ هذا المستودع يجمعهما
  ويضيف خدمة الربط فقط.
