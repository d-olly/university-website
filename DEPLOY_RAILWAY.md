# رفع الموقع على Railway (أو Render)

الموقع مربوط بالـ Router الحقيقي على:
`https://svnu-ai-router-backend.vercel.app/chat`
ومفيش أي ردود تجريبية (mock) في المشروع.

## على Railway
1. railway.com ثم Login with GitHub ثم New Project ثم Deploy from GitHub repo، واختاري الـ repo.
2. من تبويب Variables أضيفي:
   - SECRET_KEY = أي نص طويل عشوائي (مهم)
   - ROUTER_URL = (اختياري) لو عايزة تغيري رابط الـ Router. لو سبتيه فاضي هيستخدم الرابط اللي فوق.
3. من Settings ثم Networking ثم Generate Domain.
4. افتحي الرابط، وافتحي كمان /health. المفروض يظهر mode: router مع رابط الـ Router.

## على Render (بديل)
New ثم Web Service ثم الـ repo.
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 90`
وبعدها نفس المتغيرات.

## ملاحظات
- لو الـ Router مش متاح، الموقع بيعرض رسالة خطأ واضحة (تعذر الاتصال / الخدمة استغرقت وقتًا طويلًا) بدل أي رد مزيف.
- الخطط المجانية بتنيّم الخدمة لو مفيش استخدام، فجرّبي الرابط قبل العرض.
