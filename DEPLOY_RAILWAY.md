# رفع الموقع على Railway (أو Render)

## قبل الرفع
1. استبدلوا في الـ repo الملفات: app.py و context.py و mock_endpoint.py و requirements.txt، وأضيفوا Procfile.
2. تأكدوا إن .venv و __pycache__ مش مرفوعين (موجودين في .gitignore).

## على Railway
1. railway.com ثم Login with GitHub ثم New Project ثم Deploy from GitHub repo، واختاروا الـ repo.
2. من تبويب Variables أضيفوا:
   - SECRET_KEY = أي نص طويل عشوائي
   - ROUTER_URL = (سيبوه فاضي دلوقتي، يتملي لما فريق التجميع يبعت الرابط)
3. من Settings ثم Networking ثم Generate Domain.
4. افتحوا الرابط، وافتحوا كمان /health. المفروض يظهر mode: mock.

## لما رابط الـ Router يوصل
غيّروا ROUTER_URL في Variables للرابط الكامل مع المسار، مثال: https://xxxx.up.railway.app/route
والموقع هيعيد النشر لوحده، وبعدها /health يظهر mode: router.

## على Render (بديل)
New ثم Web Service ثم الـ repo. Build Command: pip install -r requirements.txt . Start Command: gunicorn app:app .
وبعدها نفس المتغيرات.

## ملاحظات
- طالما ROUTER_URL فاضي، الموقع بيشتغل على ردود تجريبية مكتوب عليها [عرض تجريبي].
- الخطط المجانية وشروطها بتتغير وبعضها بينيّم الخدمة لو مفيش استخدام، فجرّبوا الرابط قبل العرض.
