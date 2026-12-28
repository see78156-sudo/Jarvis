// اختيار المتكلّم. يتحط بعد السكريبت الأساسي، قبل </body>
(() => {
  const P = {
    jarvis:  { name: "جارفيس", desc: "رسمي وهادي", pitch: 0.82, rate: 0.95, play: 1,    hi: "أهلاً بك يا سيدي، جارفيس في خدمتك." },
    michael: { name: "مايكل",  desc: "واثق وعميق", pitch: 0.7,  rate: 0.95, play: 0.93, hi: "أهلاً، معاك مايكل. قول لي محتاج إيه." },
    jimmy:   { name: "جيمي",   desc: "مرح وسريع",  pitch: 1.15, rate: 1.08, play: 1.08, hi: "إيه الأخبار! أنا جيمي، يلا بينا." },
    freddy:  { name: "فريدي",  desc: "ودود ورايق", pitch: 0.95, rate: 0.9,  play: 0.97, hi: "أهلاً يا صاحبي، أنا فريدي. على مهلك واحكي لي." }
  };
  const id = () => (P[vs.who] ? vs.who : "jarvis");

  // نبعت اسم الشخصية للسيرفر مع الكلام والصوت
  const realFetch = window.fetch.bind(window);
  window.fetch = (url, o) => {
    if ((url === "/chat" || url === "/tts") && o && o.body) {
      o = Object.assign({}, o, { body: JSON.stringify(Object.assign(JSON.parse(o.body), { persona: id() })) });
    }
    return realFetch(url, o);
  };

  // التحية باسم الشخصية، ومن غير قراءة الأكواد
  const realSpeak = speak;
  speak = text => realSpeak(text === GREET ? P[id()].hi : String(text).replace(/```[\s\S]*?(```|$)/g, " الكود مكتوب قدامك. "));

  const realSetLive = setLive;
  setLive = (state, label) => realSetLive(state, label.replace("جارفيس", P[id()].name));

  // تغيير طبقة صوت السيرفر حسب الشخصية
  playUrl = url => new Promise(res => {
    const a = new Audio(url); curAudio = a;
    a.preservesPitch = a.webkitPreservesPitch = false;
    a.playbackRate = P[id()].play;
    const iv = setInterval(() => { bump = Math.min(0.55, bump + 0.3); }, 180);
    const done = () => {
      clearInterval(iv); URL.revokeObjectURL(url);
      if (curAudio === a) curAudio = null;
      if (curDone === done) curDone = null;
      res();
    };
    curDone = done; a.onended = done; a.onerror = done;
    a.play().catch(done);
  });

  // أزرار الاختيار جوه إعدادات الصوت
  const box = document.createElement("div");
  box.setAttribute("role", "group");
  box.setAttribute("aria-label", "مين يكلمك؟");
  box.style.cssText = "display:grid;grid-template-columns:1fr 1fr;gap:8px";
  const paint = () => box.querySelectorAll("button").forEach(b => {
    const on = b.dataset.who === id();
    b.className = on ? "" : "ghost";
    b.setAttribute("aria-pressed", on);
  });
  Object.entries(P).forEach(([key, p]) => {
    const b = document.createElement("button");
    b.type = "button"; b.dataset.who = key;
    b.textContent = p.name + " · " + p.desc;
    b.onclick = () => {
      Object.assign(vs, { who: key, pitch: p.pitch, rate: p.rate });
      saveVs(); $("vPitch").value = p.pitch; $("vRate").value = p.rate;
      paint(); speak(p.hi);
    };
    box.appendChild(b);
  });
  document.querySelector(".vcard h3").after(box);
  paint();
  $("vTest").onclick = () => speak(P[id()].hi);
})();
