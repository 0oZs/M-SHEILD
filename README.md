# Z-SHIELD 🛡️

برنامج بسيط وقوي كتبته بلغة بايثون لمراقبة العمليات (Processes) اللي تشتغل في الخلفية بشكل حي. الهدف الأساسي منه هو كشف البرامج المشبوهة اللي تحاول تشتغل من مسارات مخفية مثل الـ Temp أو AppData وتنبيهك عنها فوراً.

<div align="center">
  <img src="https://img.shields.io/badge/Main_Language-Python-00FFD4?style=flat-square" />
  <img src="https://img.shields.io/badge/GUI-PyQt6-blue?style=flat-square" />
</div>

## ليه سويت هذا المشروع؟ 💡
كثير من الفيروسات والـ Malware تحاول تخفي نفسها في مسارات النظام المؤقتة. حبيت أسوي أداة خفيفة (Minimalist) تعطيني تقرير مباشر عن أي شي جديد يشتغل وتسمح لي أسوي له Terminate بضغطة زر وحدة قبل ما يضرر الجهاز.

## المميزات اللي أضفتها:
- **Live Monitoring:** مراقبة لحظية لأي Process جديد.
- **Risk Detection:** نظام يحلل المسار (Path) ويعطيك إذا كان المكان مشبوه أو لا.
- **Fast Action:** زر إنهاء فوري لأي عملية بدون ما تفتح الـ Task Manager.
- **Modern UI:** واجهة مريحة للعين وثيم أسود ونيون.

## المتطلبات وتشغيل الأداة:
تحتاج يكون عندك بايثون مثبت، وبعدها ثبت المكتبات هذي:
```bash
pip install psutil PyQt6
بعدها شغل الملف الأساسي:


python z_shield.py
ملاحظة تقنية:
الأداة تستخدم psutil عشان تجيب معلومات الـ Kernel والعمليات، وتعتمد على واجهة PyQt6 لضمان سرعة الاستجابة وشكل مودرن.

Simplicity is the soul of efficiency.
