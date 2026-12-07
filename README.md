Jarvis AI
An Arabic-first smart assistant for the web: chat, live voice conversation, camera vision, and file understanding, in a single installable app.

مساعد ذكي بالعربي للويب: محادثة، حوار صوتي مباشر، رؤية بالكاميرا، وفهم للملفات، في تطبيق واحد قابل للتثبيت.

Developed by Saif Islam (سيف إسلام)

English | العربية

<a id="english"></a>

English
Overview
Jarvis AI is a mobile-first, right-to-left web app that gives you a smart assistant you can type to, talk to, or show things to. It runs in the browser, installs to the home screen as a PWA, and keeps your conversations saved per user.

Features
Streaming chat. Replies appear as they are generated.
Live voice mode. Talk naturally: Jarvis listens, answers out loud, then listens again. Tap the orb to interrupt or finish your turn.
Camera vision. Turn on the camera in live mode and a frame is sent with each question.
Attachments. Send images, PDFs, and text or code files (up to 3 per message).
Saved conversations. Chats are stored per user, in the cloud when Firestore is enabled or on the device otherwise.
Accounts. Email and password sign-up, sign-in, optional email verification, and password reset through Firebase Authentication.
Voice settings. Pick Arabic and English voices, pitch, speaking speed, and listening language (Egyptian, Saudi, US, UK).
Installable PWA. Web manifest and service worker included.
Battery friendly. Animations pause when the screen is hidden and reduce on low battery.
Accessible. Respects reduced-motion preferences, with focus outlines and ARIA labels.
How it works
Part	Role
index.html	The whole front end: UI, auth, chat, voice, camera, storage
GET /config.json	Runtime settings for the front end (see below)
POST /chat	Your backend endpoint. Receives the message, recent history, and attachments, and streams back plain text
/manifest.json, /sw.js	PWA files
Firebase Auth	Sign-in via the REST API
Firestore (optional)	Cloud storage for conversations
Configuration
The front end reads /config.json on startup:

{
  "authEnabled": true,
  "apiKey": "<your Firebase web API key>",
  "projectId": "<your Firebase project id>",
  "requireVerified": false
}
authEnabled: turn the login screen on or off.
apiKey, projectId: your Firebase project values.
requireVerified: send a verification email on sign-up.
Request format
POST /chat with Authorization: Bearer <Firebase ID token> and a JSON body:

{
  "sid": "session id",
  "text": "user message",
  "history": [{ "role": "user", "text": "..." }, { "role": "model", "text": "..." }],
  "voice": false,
  "attachments": [{ "type": "image | pdf | text", "name": "file name", "data": "base64 or text" }]
}
The response is streamed as plain text. A response that fails mid-stream is marked with an invisible error marker the app recognises.

Running it
Create a Firebase project and enable Email/Password sign-in. Enable Firestore if you want cloud-saved chats.
Serve the front end with your backend so that /config.json, /chat, /manifest.json, and /sw.js are available on the same origin.
Fill in config.json as shown above.
Open the site in Chrome for the best voice recognition support.
Fill in the exact install and run commands for your backend here (<your-run-command>).

Security notes for deployers
Verify the Firebase ID token on every /chat request on the server.
Reject unverified accounts server-side if you use requireVerified.
Limit attachment size and request rate on the server.
Write Firestore rules so each user can only read and write their own chats.
Make sure the service worker does not cache /chat responses.
Browser support
Best on Chrome for Android and desktop. Voice recognition and speech synthesis depend on the browser and the voices installed on the device.

Author
Built by Saif Islam (سيف إسلام).

<a id="arabic"></a>

<div dir="rtl">

العربية
نظرة عامة
جارفيس مساعد ذكي بالعربي للويب، مصمم للموبايل أولاً وبالاتجاه من اليمين لليسار. تقدر تكتبله، تتكلم معاه، أو تورّيه حاجة بالكاميرا. بيشتغل من المتصفح، وبيتثبّت على الشاشة الرئيسية كتطبيق (PWA)، وبيحفظ محادثات كل مستخدم.

المميزات
شات مباشر: الردود بتظهر وهي بتتكتب.
وضع الصوت المباشر: اتكلم عادي، جارفيس بيسمعك ويرد بصوت عالي وبعدين يسمعك تاني. اضغط على الكرة عشان توقفه أو تخلّص كلامك.
رؤية بالكاميرا: شغّل الكاميرا في الوضع المباشر وهتتبعت لقطة مع كل سؤال.
المرفقات: ابعت صور وملفات PDF وملفات نص أو كود (لحد 3 في الرسالة).
محادثات محفوظة: المحادثات بتتحفظ لكل مستخدم، على السحابة لو Firestore متفعّل أو على الجهاز.
الحسابات: تسجيل بالإيميل وكلمة السر، تفعيل الإيميل (اختياري)، واستعادة كلمة السر عن طريق Firebase Authentication.
إعدادات الصوت: اختيار صوت عربي وإنجليزي، النبرة، سرعة الكلام، ولغة الاستماع (مصري، سعودي، US، UK).
تطبيق قابل للتثبيت: ملف manifest وservice worker متضمنين.
توفير البطارية: الحركة بتقف لما الشاشة تتخبى وبتقل لما البطارية تضعف.
إتاحة للجميع: بيحترم إعداد تقليل الحركة، وفيه حدود تركيز وعناوين ARIA.
إزاي بيشتغل
الجزء	دوره
index.html	الواجهة كلها: الشكل، الدخول، الشات، الصوت، الكاميرا، التخزين
GET /config.json	إعدادات التشغيل للواجهة (تحت)
POST /chat	نقطة السيرفر عندك. بتستقبل الرسالة وآخر المحادثة والمرفقات وبترجع نص على دفعات
/manifest.json و /sw.js	ملفات التطبيق
Firebase Auth	تسجيل الدخول عن طريق REST API
Firestore (اختياري)	تخزين المحادثات على السحابة
الإعداد
الواجهة بتقرا /config.json أول ما تفتح:

{
  "authEnabled": true,
  "apiKey": "<مفتاح Firebase للويب>",
  "projectId": "<معرّف مشروع Firebase>",
  "requireVerified": false
}
authEnabled: تشغيل أو إيقاف شاشة الدخول.
apiKey و projectId: بيانات مشروع Firebase بتاعك.
requireVerified: إرسال إيميل تفعيل عند التسجيل.
شكل الطلب
POST /chat مع الهيدر Authorization: Bearer <Firebase ID token> وجسم JSON:

{
  "sid": "معرّف الجلسة",
  "text": "رسالة المستخدم",
  "history": [{ "role": "user", "text": "..." }, { "role": "model", "text": "..." }],
  "voice": false,
  "attachments": [{ "type": "image | pdf | text", "name": "اسم الملف", "data": "base64 أو نص" }]
}
الرد بيرجع كنص على دفعات. لو حصل خطأ في النص بيتحط علامة خطأ مخفية بيعرفها التطبيق.

التشغيل
اعمل مشروع Firebase وفعّل تسجيل Email/Password. فعّل Firestore لو عايز المحادثات تتحفظ على السحابة.
شغّل الواجهة مع السيرفر بحيث /config.json و/chat و/manifest.json و/sw.js يكونوا على نفس الدومين.
املا ملف config.json زي المثال فوق.
افتح الموقع من Chrome عشان التعرف على الصوت يشتغل أحسن.
اكتب هنا أوامر التثبيت والتشغيل الخاصة بالسيرفر عندك (<أمر-التشغيل>).

ملاحظات أمان للنشر
اتحقق من Firebase ID token في كل طلب /chat على السيرفر.
ارفض الحسابات غير المفعّلة من السيرفر لو بتستخدم requireVerified.
حدّد حجم المرفقات وعدد الطلبات على السيرفر.
اكتب قواعد Firestore بحيث كل مستخدم يقرا ويكتب محادثاته بس.
اتأكد إن الـ service worker مش بيخزّن ردود /chat.
المتصفحات المدعومة
الأفضل Chrome على أندرويد والكمبيوتر. التعرف على الصوت والنطق بيعتمدوا على المتصفح والأصوات المتاحة على الجهاز.

المطوّر
تطوير سيف إسلام.

</div>
