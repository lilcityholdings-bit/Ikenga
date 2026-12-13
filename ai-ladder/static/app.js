"use strict";
// AI Ladder front end. Plain JavaScript, no build step, no third-party code,
// so it runs on locked-down school Chromebooks and old iPads alike.

const app = document.getElementById("app");
const nav = document.getElementById("nav");
let CUR = null; // curriculum: grade bands, courses (each with its own level names and skills)
let COURSE = "ai"; // the course of the student or class on screen

// ── tiny helpers ──
function h(tag, attrs, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === null || v === undefined || v === false) continue;
    if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (k === "class") el.className = v;
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const kid of kids.flat()) {
    if (kid === null || kid === undefined || kid === false) continue;
    el.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
  }
  return el;
}
function show(...nodes) { app.replaceChildren(...nodes); app.focus({ preventScroll: true }); window.scrollTo(0, 0); }
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} },
};

async function api(method, path, body, auth) {
  const headers = {};
  if (body !== undefined) headers["Content-Type"] = "application/json";
  if (auth === "student") headers["X-Student-Code"] = store.get("studentCode") || "";
  if (auth === "teacher") headers["X-Teacher-Key"] = store.get("teacherKey") || "";
  const res = await fetch(path, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
  const isJson = (res.headers.get("Content-Type") || "").includes("json");
  const data = isJson ? await res.json() : await res.text();
  if (!res.ok) { const e = new Error((data && data.error) || "Something went wrong"); e.status = res.status; throw e; }
  return data;
}

// Read-aloud for early readers, using the browser's built-in voice.
function sayBtn(text) {
  if (!("speechSynthesis" in window)) return null;
  return h("button", { class: "say", type: "button", "aria-label": "Read aloud", title: "Read aloud",
    onclick: () => { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.rate = .9; speechSynthesis.speak(u); } }, "🔊");
}
const course = () => CUR.courses[COURSE];
const skills = () => course().skills;
const levelName = (i) => course().level_names[i];
const skillById = (id) => Object.values(CUR.courses).flatMap((c) => c.skills).find((s) => s.id === id);
function useCourse(id) {
  COURSE = CUR.courses[id] ? id : CUR.default_course;
  document.body.classList.toggle("money", COURSE === "money");
}
function bandOptions() {
  return CUR.levels.map((lv, i) => h("option", { value: i }, lv.grades));
}
function courseSelect() {
  return h("select", { "aria-label": "Course" }, Object.values(CUR.courses).map((c) => h("option", { value: c.id }, `${c.icon} ${c.name}`)));
}
// Shown wherever money content appears.
const MONEY_NOTE = "Education, not legal, tax, or financial advice. Rules change and vary by state — check official sources (IRS.gov, your Secretary of State) before you file anything.";
function levelTag(i) { return h("span", { class: `tag lv${i}` }, `${levelName(i)} · ${CUR.levels[i].grades}`); }
function bar(frac) { const s = h("span"); s.style.width = `${Math.round(Math.max(0, Math.min(1, frac)) * 100)}%`; return h("div", { class: "bar" }, s); }
function ladder(level) {
  return h("div", { class: "ladder", "aria-label": `Level ${level + 1} of 6: ${levelName(level)}` },
    course().level_names.map((name, i) => h("div", { class: `lv${i} ${i <= level ? "on" : ""} ${i === level ? "here" : ""}` }, name)));
}
function setNav(items) { nav.replaceChildren(...items.map(([label, fn]) => h("button", { class: "link", onclick: fn }, label))); }
function errBox() { return h("p", { class: "error", role: "alert" }); }

// ─────────────────────────── fun layer ───────────────────────────
// Buddy, sounds, confetti, rounds, stickers, and lessons. All local: nothing
// here is sent to the server, and every effect has a quiet fallback.
const pick = (a) => a[Math.floor(Math.random() * a.length)];
const calm = () => window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
const starCount = (score) => (score >= 0.999 ? 3 : score >= 0.66 ? 2 : score > 0 ? 1 : 0);
const BUDDIES = { ai: ["🤖", "Bolt"], money: ["🐷", "Penny"] };
const buddyOf = () => BUDDIES[COURSE] || BUDDIES.ai;
const LINES = {
  hi: ["Ready to climb? Let's go!", "I saved you a spot on the ladder!", "Let's learn something awesome today!", "Your brain is getting stronger every game!"],
  good: ["Yes! That's it!", "Big brain move!", "You make it look easy!", "Woo-hoo! Nailed it!"],
  ok: ["So close! You got most of it.", "Nice thinking — almost there!", "Good try! Read why, then keep going."],
  bad: ["Oops! Mistakes help your brain grow 🌱", "Tricky one! Now you know the secret.", "Every expert missed this once. Read why!"],
};
function buddy(text) {
  const [face, name] = buddyOf();
  return h("div", { class: "buddy" }, h("span", { class: "buddy-face", "aria-hidden": "true" }, face),
    h("p", { class: "bubble" }, h("strong", {}, `${name}: `), text));
}

let AC = null;
function sfx(kind) {
  if (store.get("sound") === "off") return;
  try {
    AC = AC || new (window.AudioContext || window.webkitAudioContext)();
    const notes = { tap: [[660, .05]], good: [[659, .09], [988, .16]], ok: [[523, .1], [659, .14]],
      bad: [[392, .12], [330, .18]], levelup: [[523, .1], [659, .1], [784, .1], [1047, .3]] }[kind];
    let t = AC.currentTime;
    for (const [f, d] of notes) {
      const o = AC.createOscillator(), g = AC.createGain();
      o.type = "triangle"; o.frequency.value = f;
      g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.15, t + .015); g.gain.exponentialRampToValueAtTime(.0001, t + d);
      o.connect(g).connect(AC.destination); o.start(t); o.stop(t + d + .02); t += d * .9;
    }
  } catch { /* no audio: fine */ }
}
const soundLabel = () => (store.get("sound") === "off" ? "🔇" : "🔊");
const soundNav = [soundLabel(), (e) => { store.set("sound", store.get("sound") === "off" ? null : "off"); e.target.textContent = soundLabel(); sfx("tap"); }];
function studentNav(...items) {
  soundNav[0] = soundLabel(); setNav([...items, soundNav]);
  const b = nav.lastElementChild; b.setAttribute("aria-label", "Sound on or off"); b.title = "Sound on or off"; b.classList.add("soundbtn");
}

function confetti(n = 30) {
  if (calm()) return;
  const layer = h("div", { class: "confetti", "aria-hidden": "true" });
  const bits = COURSE === "money" ? ["⭐", "💰", "🪙", "✨", "💵", "🎉"] : ["⭐", "🎉", "✨", "💡", "🤖", "🌟"];
  for (let i = 0; i < n; i++) {
    const b = h("span", {}, bits[i % bits.length]);
    b.style.left = `${Math.random() * 100}%`;
    b.style.animationDelay = `${Math.random() * .4}s`;
    b.style.animationDuration = `${1.3 + Math.random()}s`;
    b.style.setProperty("--drift", `${Math.round((Math.random() - .5) * 160)}px`);
    b.style.setProperty("--spin", `${Math.round((Math.random() - .5) * 720)}deg`);
    layer.append(b);
  }
  document.body.append(layer);
  setTimeout(() => layer.remove(), 2800);
}

// Rounds of five keep sessions short and give a finish line to celebrate.
const ROUND = 5;
const roundKey = () => `round:${store.get("studentCode") || ""}`;
function roundGet() { try { return JSON.parse(store.get(roundKey())) || { n: 0, stars: 0 }; } catch { return { n: 0, stars: 0 }; } }
function roundSet(r) { store.set(roundKey(), r ? JSON.stringify(r) : null); }
function roundDots(done) {
  return h("div", { class: "dots", "aria-label": `Challenge ${Math.min(done + 1, ROUND)} of ${ROUND} in this round` },
    Array.from({ length: ROUND }, (_, i) => h("span", { class: i < done ? "on" : i === done ? "now" : "" })));
}
function roundDone() {
  const r = roundGet(); roundSet(null);
  const frac = r.stars / (ROUND * 3);
  sfx("levelup"); confetti(80);
  studentNav(["← My progress", studentHome]);
  show(h("div", { class: "card hero" },
    h("h1", { class: "pop" }, "🏁 Round complete!"),
    h("p", { class: "big-num pop" }, `⭐ ${r.stars}`), h("p", { class: "muted" }, `out of ${ROUND * 3} stars`),
    buddy(frac >= .8 ? "WOW. That was a superstar round! 🌟" : frac >= .5 ? "Great round! You're climbing fast." : "You finished! Every round makes you stronger 💪"),
    h("button", { class: "primary big", onclick: playNext }, "Play another round ▶"), h("p", {}),
    h("button", { class: "choice", onclick: studentHome }, "See my progress & stickers")));
}

function stickers(me) {
  const lessonsRead = seenLessons().size;
  const all = [
    ["🌟", "First star", me.stars >= 1], ["✨", "10 stars", me.stars >= 10], ["🏅", "50 stars", me.stars >= 50],
    ["🏆", "150 stars", me.stars >= 150], ["👑", "500 stars", me.stars >= 500],
    ["🔥", "3 in a row", me.best_streak >= 3], ["☄️", "5 in a row", me.best_streak >= 5], ["🚀", "10 in a row", me.best_streak >= 10],
    ["🪜", "Climbed a level", me.level > me.band], ["📖", "Read 3 lessons", lessonsRead >= 3],
    ...skills().map((sk) => [sk.icon, `${sk.name}: 5 tries`, me.skills[sk.id].n >= 5]),
  ];
  const got = all.filter((x) => x[2]), next = all.filter((x) => !x[2]);
  const card = ([icon, name, ok]) => h("div", { class: `sticker ${ok ? "" : "locked"}`, title: name },
    h("span", { class: "sicon", "aria-hidden": "true" }, ok ? icon : "❔"), h("span", { class: "small" }, ok ? name : `Next: ${name}`));
  return h("div", {}, h("p", { class: "small muted" }, `${got.length} of ${all.length} stickers collected`),
    h("div", { class: "stickers" }, [...got, ...next.slice(0, 3)].map(card)),
    next.length > 3 ? h("p", { class: "small muted" }, `+ ${next.length - 3} secret stickers to discover 🤫`) : null);
}

// Lessons: picture-book explainers, one idea per slide.
const lessonKey = () => `lessons:${store.get("studentCode") || ""}`;
const seenLessons = () => new Set((store.get(lessonKey()) || "").split(",").filter(Boolean));
function markSeen(id) { const s = seenLessons(); s.add(id); store.set(lessonKey(), [...s].join(",")); }
function lessonFor(skill, level) {
  return (course().lessons || []).filter((l) => l.skill === skill && l.level <= level).sort((a, b) => b.level - a.level)[0] || null;
}
function lessonView(lesson, back) {
  let i = 0;
  const box = h("div");
  function draw() {
    const t = lesson.slides[i];
    const m = t.match(/^(\S+)\s+([\s\S]*)$/);
    const art = m && !/[A-Za-z]/.test(m[1]) ? m[1] : null;
    const last = i === lesson.slides.length - 1;
    box.replaceChildren(h("div", { class: "card lesson" },
      h("p", { class: "small muted" }, `${lesson.icon} ${lesson.title} · ${i + 1} of ${lesson.slides.length}`),
      art ? h("div", { class: "slide-art pop", "aria-hidden": "true" }, art) : null,
      h("p", { class: "slide" }, art ? m[2] : t, sayBtn(art ? m[2] : t)),
      h("div", { class: "dots" }, lesson.slides.map((_, j) => h("span", { class: j < i ? "on" : j === i ? "now" : "" }))),
      h("div", { class: "row lessonnav" },
        i > 0 ? h("button", { onclick: () => { i--; sfx("tap"); draw(); } }, "◀ Back") : null,
        last ? h("button", { class: "primary", onclick: () => { markSeen(lesson.id); sfx("good"); confetti(25); back(); } }, "Got it! ✅")
             : h("button", { class: "primary", onclick: () => { i++; sfx("tap"); draw(); } }, "Next ▶"))),
      COURSE === "money" ? h("p", { class: "small muted" }, MONEY_NOTE) : null);
  }
  draw();
  studentNav(["← Back", back]);
  show(box);
}
function lessonList(me) {
  const top = Math.max(me.band, me.level) + 1;
  const list = (course().lessons || []).filter((l) => l.level <= top);
  if (!list.length) return null;
  const seen = seenLessons();
  return h("div", {}, h("h2", {}, "📖 Quick lessons"),
    h("div", { class: "grid lessons" }, list.map((l) => h("button", { class: "choice lessoncard", onclick: () => lessonView(l, studentHome) },
      h("span", { class: "sicon", "aria-hidden": "true" }, l.icon),
      h("span", { class: "ltext" }, h("strong", {}, l.title, seen.has(l.id) ? " ✅" : ""), h("br"),
        h("span", { class: `tag lv${l.level}` }, levelName(l.level)))))));
}

// ────────────────────────────── home ──────────────────────────────
function home() {
  document.body.classList.remove("young", "money");
  setNav([]);
  show(
    h("div", { class: "hero" },
      h("h1", {}, "Learn the skills school skips 🪜"),
      h("p", { class: "muted" }, "Games and challenges from kindergarten to a bachelor's degree. Climb the ladder one skill at a time.")),
    h("div", { class: "grid" },
      h("div", { class: "card" }, h("h2", {}, "🎒 I'm a student"),
        h("p", {}, "Join your class with the code your teacher gives you."),
        h("button", { class: "primary big", onclick: studentJoin }, "Join my class"),
        h("p", {}), h("button", { class: "choice", onclick: studentLogin }, "I already have a login code"),
        h("button", { class: "choice", onclick: soloStart }, "Practice on my own")),
      h("div", { class: "card" }, h("h2", {}, "🍎 I'm a teacher"),
        h("p", {}, "Make a class in 30 seconds. See every student's skills on one screen."),
        h("button", { class: "primary big", onclick: teacherCreate }, "Create a class"),
        h("p", {}), h("button", { class: "choice", onclick: teacherOpen }, "Open my class with my teacher key"))),
    h("h2", {}, "Courses"),
    ...Object.values(CUR.courses).map((c) => h("div", { class: "card" },
      h("h2", {}, `${c.icon} ${c.name}`), h("p", { class: "muted" }, c.blurb),
      h("div", { class: "ladder" }, c.level_names.map((name, i) => h("div", { class: `lv${i} on`, title: CUR.levels[i].grades }, name))),
      h("p", { class: "small muted" }, `${Object.values(CUR.counts[c.id]).reduce((a, b) => a + b, 0)} challenges across 6 levels, from ${CUR.levels[0].grades} to ${CUR.levels[5].grades}`),
      h("div", { class: "grid" }, c.skills.map((s) =>
        h("div", {}, h("strong", {}, `${s.icon} ${s.name}`), h("p", { class: "muted small" }, s.blurb)))))),
  );
}

// ─────────────────────────── students ────────────────────────────
function studentJoin() {
  const code = h("input", { class: "code", autocomplete: "off", maxlength: 6, placeholder: "ABC234", "aria-label": "Class code" });
  const nick = h("input", { maxlength: 24, autocomplete: "off", placeholder: "e.g. Rocket Maya", "aria-label": "Nickname" });
  const err = errBox();
  const go = async () => {
    err.textContent = "";
    try {
      const me = await api("POST", "/api/join", { join_code: code.value, nickname: nick.value });
      store.set("studentCode", me.login_code);
      welcome(me);
    } catch (e) { err.textContent = e.message; }
  };
  setNav([["← Home", home]]);
  show(h("div", { class: "card" }, h("h1", {}, "Join your class"),
    h("label", {}, "Class code"), code,
    h("label", {}, "Pick a nickname ", h("span", { class: "muted small" }, "(don't use your full real name)")), nick,
    err, h("button", { class: "primary big", onclick: go }, "Join")));
  code.focus();
}

function soloStart() {
  const nick = h("input", { maxlength: 24, autocomplete: "off", placeholder: "Nickname", "aria-label": "Nickname" });
  const band = h("select", { "aria-label": "Grade band" }, bandOptions());
  const pick = courseSelect();
  const err = errBox();
  const go = async () => {
    try {
      const me = await api("POST", "/api/join", { nickname: nick.value, band: Number(band.value), course: pick.value });
      store.set("studentCode", me.login_code);
      welcome(me);
    } catch (e) { err.textContent = e.message; }
  };
  setNav([["← Home", home]]);
  show(h("div", { class: "card" }, h("h1", {}, "Practice on your own"),
    h("label", {}, "Nickname"), nick, h("label", {}, "What do you want to learn?"), pick,
    h("label", {}, "Where are you in school?"), band, err,
    h("button", { class: "primary big", onclick: go }, "Start")));
}

function studentLogin() {
  const code = h("input", { class: "code", autocomplete: "off", maxlength: 9, placeholder: "ABCD-2345", "aria-label": "Login code" });
  const err = errBox();
  const go = async () => {
    try {
      const me = await api("POST", "/api/login", { code: code.value });
      store.set("studentCode", me.login_code);
      studentHome();
    } catch (e) { err.textContent = e.message; }
  };
  setNav([["← Home", home]]);
  show(h("div", { class: "card" }, h("h1", {}, "Welcome back!"), h("label", {}, "Your login code"), code, err,
    h("button", { class: "primary big", onclick: go }, "Log in")));
  code.focus();
}

function welcome(me) {
  useCourse(me.course);
  show(h("div", { class: "card hero" }, h("h1", {}, `Welcome, ${me.nickname}! 🎉`),
    h("p", {}, "This is your login code. Write it down or ask your teacher to print it — you'll need it on a new computer."),
    h("p", { class: "joincode" }, me.login_code),
    buddy("Hi! I'm your learning buddy. Answer challenges, earn ⭐ stars, and collect stickers!"),
    h("button", { class: "primary big", onclick: () => { sfx("good"); studentHome(); } }, "Let's go!")));
}

async function studentHome() {
  let me;
  try { me = await api("GET", "/api/me", undefined, "student"); }
  catch (e) { if (e.status === 401) { store.set("studentCode", null); return home(); } throw e; }
  useCourse(me.course);
  document.body.classList.toggle("young", me.band <= 1);
  const young = me.band <= 1;
  studentNav(["Log out", () => { store.set("studentCode", null); home(); }]);
  const lvl = me.level;
  const rd = roundGet();
  const nextName = lvl < 5 ? levelName(lvl + 1) : "mastery";
  const boardSlot = h("div");
  show(
    h("div", { class: "card" },
      h("div", { class: "row" }, h("h1", {}, `Hi, ${me.nickname}!`), h("span", { class: "tag" }, `${course().icon} ${course().name}`)),
      h("div", { class: "row" }, h("span", { class: "chip" }, `⭐ ${me.stars} stars`),
        me.streak >= 2 ? h("span", { class: "chip hot" }, `🔥 ${me.streak} in a row`) : null,
        me.best_streak ? h("span", { class: "chip" }, `Best streak: ${me.best_streak}`) : null),
      buddy(me.attempts ? pick(LINES.hi) : "Welcome! Tap the big button to play your first round."),
      h("p", {}, "Your estimated level: ", levelTag(lvl)),
      ladder(lvl),
      h("p", { class: "small muted" }, `${Math.round(me.level_progress * 100)}% of the way to ${nextName}`), bar(me.level_progress),
      h("p", {}),
      h("button", { class: "primary big", onclick: playNext }, rd.n ? `Keep playing (${rd.n}/${ROUND}) ▶` : me.attempts ? "Play a round ▶" : "Start my first round ▶"),
      h("p", { class: "small muted" }, `${me.attempts} challenges done`, young ? "" : ` · rating ${me.overall}`,
        me.growth && !young ? ` · ${me.growth > 0 ? "+" : ""}${me.growth} since you started` : "",
        me.class ? ` · class: ${me.class.name}` : "")),
    h("h2", {}, "My skills"),
    h("div", { class: "grid" }, skills().map((s) => {
      const k = me.skills[s.id];
      return h("div", { class: "card skill" }, h("strong", {}, `${s.icon} ${s.name}`), h("span", { class: `tag lv${k.level}` }, levelName(k.level)),
        bar(k.progress), h("span", { class: "small muted" }, k.n ? (young ? `${k.n} tried` : `${k.n} tried · rating ${k.rating}`) : "not tried yet"));
    })),
    lessonList(me),
    h("h2", {}, "🏷️ My sticker book"),
    stickers(me),
    boardSlot,
    h("p", { class: "small muted" }, "Levels are early estimates. They get more accurate the more you play."),
    COURSE === "money" ? h("p", { class: "small muted" }, MONEY_NOTE) : null,
    h("p", { class: "small muted" }, `Your login code: ${me.login_code} · `,
      h("button", { class: "link small", onclick: exportRecord }, "⬇ Download my learning record")));
  if (me.class && me.class.leaderboard) {
    try {
      const board = await api("GET", "/api/leaderboard", undefined, "student");
      boardSlot.replaceChildren(h("h2", {}, "🌱 Most growth in my class"), h("div", { class: "card tablewrap" },
        h("table", {}, h("thead", {}, h("tr", {}, ["#", "Nickname", "Growth", "Challenges"].map((t) => h("th", {}, t)))),
          h("tbody", {}, board.map((r, i) => h("tr", {},
            h("td", {}, i + 1), h("td", {}, r.nickname === me.nickname ? h("strong", {}, `${r.nickname} (you)`) : r.nickname),
            h("td", {}, `${r.growth > 0 ? "+" : ""}${r.growth}`), h("td", {}, r.attempts)))))));
    } catch { /* leaderboard turned off meanwhile */ }
  }
}

async function exportRecord() {
  const res = await fetch("/api/me/export", { headers: { "X-Student-Code": store.get("studentCode") || "" } });
  if (!res.ok) return;
  const url = URL.createObjectURL(await res.blob());
  const a = h("a", { href: url, download: "my-ai-ladder-record.json" }); document.body.append(a); a.click(); a.remove(); URL.revokeObjectURL(url);
}

// ─────────────────────────── challenges ──────────────────────────
async function playNext() {
  const item = await api("GET", "/api/next", undefined, "student");
  const skill = skillById(item.skill);
  const err = errBox();
  const checkBtn = h("button", { class: "primary big", disabled: true }, "Check my answer");
  const after = h("div");
  const r = RENDER[item.type](item, (ready) => { checkBtn.disabled = !ready; }, () => checkBtn.click());
  let inflight = false;
  checkBtn.addEventListener("click", async () => {
    if (inflight) return;
    inflight = true; checkBtn.disabled = true; err.textContent = "";
    let res;
    try { res = await api("POST", "/api/answer", { item_id: item.id, response: r.value() }, "student"); }
    catch (e) { err.textContent = e.message; checkBtn.disabled = false; inflight = false; return; }
    if (res.checkin) return checkinSaved(res);
    r.lock(res.feedback);
    checkBtn.remove();
    after.replaceChildren(result(res, item));
    after.scrollIntoView({ behavior: "smooth", block: "start" });
  });
  studentNav(["← My progress", studentHome]);
  const lesson = item.checkin ? null : lessonFor(item.skill, item.level);
  show(item.checkin ? h("div", { class: "card feedback" }, h("strong", {}, `📋 Check-in ${item.checkin.n} of ${item.checkin.total}`),
      h("p", { class: "small" }, "Just do your best! This doesn't change your level, and you won't see the answer. It helps your teacher see how much the class has learned.")) : "",
    h("div", { class: "card" },
    item.checkin ? null : roundDots(roundGet().n),
    h("div", { class: "row" }, levelTag(item.level), h("span", { class: "tag" }, `${skill.icon} ${skill.name}`),
      lesson ? h("button", { class: "link small", onclick: () => lessonView(lesson, playNext) }, `📖 Quick lesson: ${lesson.title}`) : null),
    h("p", { class: "prompt" }, item.prompt, sayBtn(item.prompt)),
    r.node, err, r.hideCheck ? null : checkBtn,
    COURSE === "money" ? h("p", { class: "small muted" }, MONEY_NOTE) : null), after);
}

function checkinSaved(res) {
  show(h("div", { class: "card hero" }, h("h1", {}, res.remaining ? "✅ Saved!" : "🎉 Check-in done!"),
    h("p", {}, res.remaining ? `${res.remaining} check-in question${res.remaining > 1 ? "s" : ""} left.` : "Thanks! Now back to your challenges."),
    h("button", { class: "primary big", onclick: playNext }, "Next ▶")));
}

function reportBox(item) {
  const box = h("div", {});
  const btn = h("button", { class: "link small", onclick: () => {
    box.replaceChildren(h("p", { class: "small" }, "What's wrong with this question?"),
      h("div", { class: "row" }, Object.entries(CUR.report_reasons).map(([k, label]) => h("button", { class: "small", onclick: async () => {
        try { await api("POST", "/api/report", { item_id: item.id, reason: k }, "student"); box.replaceChildren(h("p", { class: "small muted" }, "Thanks! Your teacher will see this.")); }
        catch (e) { box.replaceChildren(h("p", { class: "error" }, e.message)); }
      } }, label))));
  } }, "🚩 Something wrong with this question?");
  box.append(btn);
  return box;
}

function result(res, item) {
  const young = document.body.classList.contains("young");
  const pct = Math.round(res.score * 100);
  const good = res.correct, ok = res.score >= 0.5;
  const d = res.rating_after - res.rating_before;
  const n = starCount(res.score);
  const rd = roundGet(); rd.n += 1; rd.stars += n; roundSet(rd);
  const finished = rd.n >= ROUND;
  const levelUp = res.level_after > res.level_before;
  if (levelUp) { sfx("levelup"); confetti(90); }
  else if (good) { sfx("good"); confetti(res.streak >= 3 ? 60 : 30); }
  else sfx(ok ? "ok" : "bad");
  const lesson = good ? null : lessonFor(item.skill, item.level);
  const title = good ? pick(["Correct!", "You got it!", "Awesome!", "Nailed it!"])
    : ok ? (young ? "So close!" : `So close — ${pct}%`) : (young ? "Not quite — let's learn why!" : `Not quite — ${pct}%`);
  return h("div", {},
    levelUp ? h("div", { class: "card celebrate pop" }, `🎉 Level up! You reached ${levelName(res.level_after)}!`) : null,
    h("div", { class: `card feedback ${good ? "good" : ok ? "" : "bad shake"}` },
      h("h2", { class: good ? "pop" : "" }, title, " ",
        h("span", { class: "stars", "aria-label": `${n} of 3 stars` }, [0, 1, 2].map((i) => h("span", { class: i < n ? "won" : "" }, "⭐")))),
      res.streak >= 2 ? h("p", { class: "chip hot pop" }, `🔥 ${res.streak} in a row!`) : null,
      h("p", {}, res.why, sayBtn(res.why)),
      buddy(res.streak >= 3 ? `${res.streak} in a row! Can you make it ${res.streak + 1}?` : pick(LINES[good ? "good" : ok ? "ok" : "bad"])),
      lesson ? h("button", { class: "choice", onclick: () => lessonView(lesson, () => after()) }, `📖 Learn it: ${lesson.title}`) : null,
      young ? null : h("p", { class: "small" }, `${skillById(res.skill).name}: ${res.rating_before} → ${res.rating_after} `,
        h("span", { class: d >= 0 ? "delta-up" : "delta-down" }, `(${d >= 0 ? "+" : ""}${d})`))),
    finished ? h("button", { class: "primary big", onclick: roundDone }, "Finish round 🏁")
             : h("button", { class: "primary big", onclick: playNext }, `Next challenge ▶ (${rd.n}/${ROUND})`),
    h("p", {}), h("button", { class: "choice", onclick: studentHome }, "See my progress"),
    reportBox(item));
  function after() { finished ? roundDone() : playNext(); }
}

// Each renderer returns { node, value(), lock(feedback) }. onReady(bool) enables Check.
const RENDER = {
  mc(item, onReady, submit) {
    let pick = null;
    const btns = item.choices.map((c, i) => h("button", { class: "choice", onclick: () => {
      pick = i; btns.forEach((b, j) => b.classList.toggle("selected", j === i)); onReady(true); submit();
    } }, c));
    return {
      node: h("div", {}, btns), hideCheck: true, value: () => pick,
      lock(fb) { btns.forEach((b, i) => { b.disabled = true; if (i === fb.correct_choice) b.classList.add("right"); else if (i === pick) b.classList.add("wrong"); }); },
    };
  },

  sort(item, onReady) {
    const picks = item.cards.map(() => null);
    const rows = item.cards.map((text, ci) => {
      const bs = item.bins.map((bin, bi) => h("button", { type: "button", onclick: () => {
        picks[ci] = bi; bs.forEach((b, j) => b.classList.toggle("selected", j === bi)); onReady(picks.every((p) => p !== null));
      } }, bin));
      const card = h("div", { class: "sortcard" }, h("div", {}, h("strong", {}, text)), h("div", { class: "row" }, bs));
      card._bs = bs;
      return card;
    });
    return {
      node: h("div", {}, rows), value: () => picks,
      lock(fb) { rows.forEach((row, i) => { row._bs.forEach((b) => (b.disabled = true)); row.classList.add(fb.right[i] ? "right" : "wrong");
        if (!fb.right[i]) row.append(h("p", { class: "small" }, `Answer: ${item.bins[fb.truth[i]]}`)); }); },
    };
  },

  order(item, onReady) {
    const chosen = [];
    const pool = h("div", { class: "chips" });
    const list = h("ol", { class: "orderlist" });
    let locked = false;
    const draw = () => {
      pool.replaceChildren(...item.steps.map((s, i) => chosen.includes(i) ? null :
        h("button", { onclick: () => { if (!locked) { chosen.push(i); draw(); } } }, s)).filter(Boolean));
      list.replaceChildren(...chosen.map((i, k) => h("li", {}, h("button", { class: "selected", disabled: locked,
        onclick: () => { chosen.splice(k, 1); draw(); } }, item.steps[i]))));
      onReady(chosen.length === item.steps.length);
    };
    draw();
    return {
      node: h("div", {}, h("p", { class: "small muted" }, "Tap the steps in order. Tap a placed step to take it back."),
        h("strong", {}, "Your order:"), list, h("p", {}), pool),
      value: () => chosen,
      lock(fb) {
        locked = true; draw();
        list.after(h("div", { class: "card" }, h("strong", {}, "Correct order:"),
          h("ol", {}, fb.correct_order.map((i) => h("li", {}, item.steps[i])))));
      },
    };
  },

  spot(item, onReady) {
    const marked = new Set();
    const btns = item.sentences.map((s, i) => h("button", { class: "choice", "aria-pressed": "false", onclick: (e) => {
      marked.has(i) ? marked.delete(i) : marked.add(i);
      e.currentTarget.classList.toggle("selected", marked.has(i));
      e.currentTarget.setAttribute("aria-pressed", String(marked.has(i)));
      e.currentTarget.firstChild.textContent = marked.has(i) ? "❌ " : "";
    } }, h("span", {}), s));
    onReady(true);
    return {
      node: h("div", {}, h("p", { class: "small muted" }, "Tap a sentence to mark it false ❌. Tap again to unmark."), btns),
      value: () => [...marked],
      lock(fb) { btns.forEach((b, i) => { b.disabled = true; b.classList.remove("selected"); b.classList.add(fb.right[i] ? "right" : "wrong");
        b.append(h("span", { class: "small" }, fb.false_sentences.includes(i) ? "  — FALSE" : "  — true")); }); },
    };
  },

  prompt(item, onReady) {
    const picks = item.slots.map(() => null);
    const preview = h("div", { class: "promptpreview", "aria-live": "polite" });
    const upd = () => {
      preview.textContent = picks.map((p, i) => p === null ? "…" : item.slots[i].options[p]).filter((t) => !/^\(skip/.test(t)).join(" ");
      onReady(picks.every((p) => p !== null));
    };
    const groups = item.slots.map((slot, si) => {
      const bs = slot.options.map((o, oi) => h("button", { onclick: () => { picks[si] = oi; bs.forEach((b, j) => b.classList.toggle("selected", j === oi)); upd(); } }, o));
      const g = h("div", { class: "sortcard" }, h("strong", {}, slot.label), h("div", { class: "chips" }, bs));
      g._bs = bs;
      return g;
    });
    upd();
    return {
      node: h("div", {}, groups, h("strong", {}, `${item.preview}:`), preview),
      value: () => picks,
      lock(fb) {
        groups.forEach((g, i) => { g._bs.forEach((b) => (b.disabled = true)); const t = fb.slots[i];
          g.classList.add(t.pts === 2 ? "right" : "wrong");
          if (t.pts < 2) g.append(h("p", { class: "small" }, `Stronger: “${t.best}”`)); });
      },
    };
  },

  teach(item, onReady) {
    const labels = item.train.map(() => null);
    const rows = item.train.map((text, ti) => {
      const bs = item.classes.map((c, ci) => h("button", { onclick: () => {
        labels[ti] = ci; bs.forEach((b, j) => b.classList.toggle("selected", j === ci)); onReady(labels.every((l) => l !== null));
      } }, c));
      const r = h("div", { class: "sortcard" }, h("strong", {}, text), h("div", { class: "row" }, bs));
      r._bs = bs;
      return r;
    });
    const test = h("div", { class: "card" }, h("strong", {}, "🤖 After training, the robot will be tested on:"),
      h("ul", {}, item.test.map((t) => h("li", {}, t))));
    return {
      node: h("div", {}, h("p", { class: "small muted" }, "Step 1: Label every training example."), rows, test),
      value: () => labels,
      lock(fb) {
        rows.forEach((r, i) => { r._bs.forEach((b) => (b.disabled = true)); if (!fb.labels_right[i]) r.classList.add("wrong"); });
        test.replaceChildren(h("strong", {}, `🤖 Test results: the robot got ${fb.right.filter(Boolean).length} of ${fb.right.length} right`),
          h("ul", {}, item.test.map((t, i) => h("li", {}, `${t} → robot said ${item.classes[fb.predictions[i]]} `, fb.right[i] ? "✅" : `❌ (it's ${item.classes[fb.truth[i]]})`))));
        if (fb.labels_right.some((x) => !x)) test.append(h("p", { class: "small" }, "Some training labels were wrong (marked in red) — the robot learned your mistakes!"));
      },
    };
  },

  number(item, onReady, submit) {
    const input = h("input", { type: "number", inputmode: "decimal", step: "any", "aria-label": "Your answer", class: "numin",
      oninput: () => onReady(input.value.trim() !== "" && Number.isFinite(Number(input.value))),
      onkeydown: (e) => { if (e.key === "Enter" && input.value.trim() !== "") submit(); } });
    const out = h("p", {});
    setTimeout(() => input.focus(), 0);
    return {
      node: h("div", {}, h("div", { class: "row numrow" }, item.prefix ? h("strong", { class: "numaffix" }, item.prefix) : null, input,
        item.unit ? h("strong", { class: "numaffix" }, item.unit) : null), out),
      value: () => Number(input.value),
      lock(fb) {
        input.disabled = true;
        const fmt = (v) => `${item.prefix}${Number(v).toLocaleString("en-US", { maximumFractionDigits: 2 })}${item.unit === "%" ? "%" : item.unit ? " " + item.unit : ""}`;
        out.replaceChildren(h("strong", {}, `Answer: ${fmt(fb.answer)}`));
      },
    };
  },

  tune(item, onReady) {
    const out = h("strong", {}, "0.10");
    const slider = h("input", { type: "range", min: item.lr_min, max: item.lr_max, step: "0.01", value: "0.10", "aria-label": "Learning rate",
      oninput: () => { out.textContent = Number(slider.value).toFixed(2); } });
    const canvas = h("canvas", { width: 640, height: 260, "aria-label": "Loss curve" });
    onReady(true);
    return {
      node: h("div", {}, h("p", {}, `Start: w = ${item.start} · Goal: w = ${item.target} · Steps: ${item.steps}`),
        h("label", {}, "Learning rate: ", out), slider,
        h("p", { class: "small muted" }, "Tip: each step moves w by −(learning rate) × 2 × (w − 3).")),
      value: () => Number(slider.value),
      lock(fb) { slider.disabled = true; slider.after(canvas, h("p", {}, `Final w = ${fb.path[fb.path.length - 1].toPrecision(4)}, loss = ${fb.final_loss.toPrecision(3)}`)); drawLoss(canvas, fb.path, item.target); },
    };
  },
};

function drawLoss(canvas, path, target) {
  const ctx = canvas.getContext("2d");
  const W = canvas.width, H = canvas.height, pad = 36;
  const css = getComputedStyle(document.documentElement);
  const ink = css.getPropertyValue("--ink").trim(), acc = css.getPropertyValue("--accent").trim(), line = css.getPropertyValue("--line").trim();
  const loss = path.map((w) => Math.log10(1 + (w - target) ** 2));
  const maxL = Math.max(...loss, 1);
  ctx.clearRect(0, 0, W, H);
  ctx.strokeStyle = line; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(pad, pad / 2); ctx.lineTo(pad, H - pad); ctx.lineTo(W - pad / 2, H - pad); ctx.stroke();
  ctx.fillStyle = ink; ctx.font = "13px system-ui, sans-serif";
  ctx.fillText("loss (log scale)", pad + 4, pad / 2 + 10); ctx.fillText("step", W - pad - 10, H - 10);
  const x = (i) => pad + (i / Math.max(1, path.length - 1)) * (W - pad * 1.5);
  const y = (l) => H - pad - (l / maxL) * (H - pad * 1.5);
  ctx.strokeStyle = acc; ctx.lineWidth = 3; ctx.beginPath();
  loss.forEach((l, i) => (i ? ctx.lineTo(x(i), y(l)) : ctx.moveTo(x(i), y(l)))); ctx.stroke();
  ctx.fillStyle = acc; loss.forEach((l, i) => { ctx.beginPath(); ctx.arc(x(i), y(l), 4, 0, 7); ctx.fill(); });
}

// ─────────────────────────── teachers ────────────────────────────
function teacherCreate() {
  const name = h("input", { maxlength: 60, placeholder: "e.g. Ms. Rivera — 3rd period", "aria-label": "Class name" });
  const band = h("select", { "aria-label": "Grade band" }, bandOptions());
  const pick = courseSelect();
  const lb = h("input", { type: "checkbox" });
  const syncLb = () => { lb.checked = Number(band.value) >= 2; };
  band.addEventListener("change", syncLb); syncLb();
  const err = errBox();
  const go = async () => {
    try {
      const r = await api("POST", "/api/classes", { name: name.value, band: Number(band.value), course: pick.value, leaderboard: lb.checked });
      store.set("teacherKey", r.teacher_key);
      setNav([["← Home", home]]);
      show(h("div", { class: "card" }, h("h1", {}, "Your class is ready ✅"),
        h("p", {}, "Students join with this code:"), h("p", { class: "joincode" }, r.join_code),
        h("h2", {}, "⚠️ Save your teacher key"),
        h("p", {}, "This is the only way to open your dashboard from another computer. Keep it private — anyone with it can see your class."),
        h("p", { class: "keybox" }, r.teacher_key),
        h("button", { class: "primary big", onclick: teacherDash }, "Go to my dashboard")));
    } catch (e) { err.textContent = e.message; }
  };
  setNav([["← Home", home]]);
  show(h("div", { class: "card" }, h("h1", {}, "Create a class"),
    h("label", {}, "Class name"), name, h("label", {}, "Course"), pick, h("label", {}, "Grade band"), band,
    h("p", { class: "small muted" }, "Challenges adapt to each student, from one level below this band to two above."),
    h("label", { class: "check" }, lb, "Show students a class leaderboard"),
    h("p", { class: "small muted" }, "Off by default for grades K-5. Growth is shown next to rank so improvement counts, not just raw score."),
    err, h("button", { class: "primary big", onclick: go }, "Create class")));
  name.focus();
}

function teacherOpen() {
  const key = h("input", { autocomplete: "off", placeholder: "T-…", "aria-label": "Teacher key" });
  const err = errBox();
  const go = async () => {
    store.set("teacherKey", key.value.trim());
    try { await api("GET", "/api/teacher/class", undefined, "teacher"); teacherDash(); }
    catch (e) { store.set("teacherKey", null); err.textContent = e.message; }
  };
  setNav([["← Home", home]]);
  show(h("div", { class: "card" }, h("h1", {}, "Open my class"), h("label", {}, "Teacher key"), key, err,
    h("button", { class: "primary big", onclick: go }, "Open dashboard")));
}

async function teacherDash() {
  let c;
  try { c = await api("GET", "/api/teacher/class", undefined, "teacher"); }
  catch (e) { if (e.status === 401) { store.set("teacherKey", null); return home(); } throw e; }
  document.body.classList.remove("young");
  useCourse(c.course);
  setNav([["↻ Refresh", teacherDash], ["Sign out", () => { store.set("teacherKey", null); home(); }]]);
  const lb = h("input", { type: "checkbox", checked: c.leaderboard, onchange: async () => {
    await api("PATCH", "/api/teacher/class", { leaderboard: lb.checked }, "teacher");
  } });
  const exportCsv = async () => {
    const res = await fetch("/api/teacher/export.csv", { headers: { "X-Teacher-Key": store.get("teacherKey") } });
    const url = URL.createObjectURL(await res.blob());
    const a = h("a", { href: url, download: "ai-ladder-class.csv" }); document.body.append(a); a.click(); a.remove(); URL.revokeObjectURL(url);
  };
  const s = c.students;
  const avg = s.length ? Math.round(s.reduce((t, p) => t + p.overall, 0) / s.length) : null;
  const weakest = s.length ? skills().map((sk) => [sk, s.reduce((t, p) => t + p.skills[sk.id].rating, 0) / s.length]).sort((a, b) => a[1] - b[1])[0][0] : null;
  const weekAgo = Date.now() / 1000 - 7 * 86400;
  const activeWeek = s.filter((p) => p.attempts > 0 && p.last_active >= weekAgo).length;
  const focus = h("select", { "aria-label": "Today's focus", onchange: async () => {
    await api("PATCH", "/api/teacher/class", { focus: focus.value || null }, "teacher");
  } }, h("option", { value: "" }, "Any skill (students get their weakest skills)"),
    skills().map((sk) => h("option", { value: sk.id, selected: c.focus === sk.id }, `${sk.icon} ${sk.name}`)));
  const cards = h("div", { class: "cards" }, s.map((p) => h("div", { class: "lc" },
    h("strong", {}, "AI Ladder login"), h("p", {}, p.nickname), h("p", { class: "joincode" }, p.login_code), h("p", { class: "small" }, c.name))));
  show(
    h("div", { class: "card" }, h("h1", {}, c.name), h("p", {}, h("span", { class: "tag" }, `${course().icon} ${course().name}`), " · Grade band: ", levelTag(c.band)),
      h("p", { class: "muted" }, "Class code for students:"), h("p", { class: "joincode" }, c.join_code),
      h("label", { class: "check" }, lb, "Students can see the class growth board (ranks by improvement, not score)"),
      h("label", {}, "Practice focus"), focus,
      h("p", { class: "small muted" }, "Just taught a lesson on one topic? Set it here and the next practice session sticks to that skill.")),
    h("div", { class: "grid" },
      h("div", { class: "card" }, h("p", { class: "muted small" }, "Active this week"), h("p", { class: "joincode" }, `${activeWeek}/${s.length}`)),
      h("div", { class: "card" }, h("p", { class: "muted small" }, "Class average"),
        avg === null ? h("p", {}, "—") : h("p", {}, levelTag(CUR.level_floor.filter((f) => avg >= f).length - 1), ` rating ${avg}`)),
      h("div", { class: "card" }, h("p", { class: "muted small" }, "Class's weakest skill"),
        weakest ? h("p", {}, h("strong", {}, `${weakest.icon} ${weakest.name}`), h("br"), h("span", { class: "small muted" }, weakest.blurb)) : h("p", {}, "—"))),
    h("div", { class: "row" },
      h("button", { onclick: exportCsv, disabled: !s.length }, "⬇ Download CSV (gradebook)"),
      h("button", { onclick: () => window.print(), disabled: !s.length }, "🖨 Print login cards")),
    h("h2", {}, "Students"),
    s.length === 0 ? h("div", { class: "card" }, h("p", {}, `No students yet. Put the code ${c.join_code} on the board and have students choose “Join my class.”`)) :
    h("div", { class: "card tablewrap" }, h("table", {},
      h("thead", {}, h("tr", {}, ["Nickname", "Login", "Level", "Rating", "Growth", "Done", "Avg"].map((t) => h("th", {}, t)),
        skills().map((sk) => h("th", { title: sk.name }, sk.icon)), h("th", {}, ""))),
      h("tbody", {}, s.map((p) => h("tr", {},
        h("td", {}, h("strong", {}, p.nickname)), h("td", {}, p.login_code),
        h("td", {}, h("span", { class: `tag lv${p.level}` }, levelName(p.level))), h("td", {}, p.overall),
        h("td", {}, `${p.growth > 0 ? "+" : ""}${p.growth}`), h("td", {}, p.attempts), h("td", {}, `${Math.round(p.avg_score * 100)}%`),
        skills().map((sk) => { const k = p.skills[sk.id];
          return h("td", { class: `cell lv${k.level}`, title: `${sk.name}: ${levelName(k.level)}, rating ${k.rating}, ${k.n} tried` }, k.rating); }),
        h("td", {}, h("button", { class: "link danger", onclick: async () => {
          if (!confirm(`Permanently delete ${p.nickname} and all their data?`)) return;
          await api("DELETE", `/api/teacher/students/${p.id}`, undefined, "teacher"); teacherDash();
        } }, "Delete"))))))),
    h("p", { class: "small muted" }, "Cell color = estimated level for that skill. Hover a cell for details. Levels are early estimates: use them as feedback, not grades, until your class has played for a few weeks."),
    checkinSection(c, s),
    reportSection(c.reports),
    cards);
}

function checkinSection(c, s) {
  const open = c.checkins.find((k) => !k.closed);
  const label = h("input", { maxlength: 40, placeholder: "e.g. Start of unit", "aria-label": "Check-in name" });
  const pct = (v) => v === null || v === undefined ? "—" : `${Math.round(v * 100)}%`;
  const closed = c.checkins.filter((k) => k.closed);
  const first = closed[0], last = closed.length > 1 ? closed[closed.length - 1] : null;
  return h("div", {},
    h("h2", {}, "📋 Before / after check-ins"),
    h("div", { class: "card" },
      h("p", { class: "small" }, "A check-in gives every student the same short set of questions (one per skill). It doesn't change their level and doesn't show answers. Run one before a unit and one after to see what your class really learned."),
      open ? h("div", {}, h("p", {}, h("strong", {}, `“${open.label}” is open`), ` — ${open.completed} of ${s.length} students finished.`),
        h("button", { onclick: async () => { await api("POST", "/api/teacher/checkins/close", {}, "teacher"); teacherDash(); } }, "Close check-in"))
        : h("div", { class: "row" }, label, h("button", { onclick: async () => {
          await api("POST", "/api/teacher/checkins", { label: label.value }, "teacher"); teacherDash(); } }, "Open a check-in")),
      c.checkins.length ? h("div", { class: "tablewrap" }, h("table", {},
        h("thead", {}, h("tr", {}, h("th", {}, "Student"), c.checkins.map((k) => h("th", {}, k.label)), last ? h("th", {}, "Change") : null)),
        h("tbody", {},
          s.map((p) => {
            const cell = (k) => { const v = k.students[p.id]; return v ? (v.answered === k.total ? pct(v.score) : `${v.answered}/${k.total}`) : "—"; };
            const a = first && first.students[p.id], b = last && last.students[p.id];
            const both = a && b && a.answered === first.total && b.answered === last.total;
            return h("tr", {}, h("td", {}, p.nickname), c.checkins.map((k) => h("td", {}, cell(k))),
              last ? h("td", {}, both ? `${b.score >= a.score ? "+" : ""}${Math.round((b.score - a.score) * 100)} pts` : "—") : null);
          }),
          h("tr", {}, h("td", {}, h("strong", {}, "Class average")), c.checkins.map((k) => h("td", {}, h("strong", {}, pct(k.class_avg)))), last ? h("td", {}) : null)))) : null));
}

function reportSection(reports) {
  if (!reports.length) return "";
  return h("div", {}, h("h2", {}, "🚩 Questions students flagged"),
    h("div", { class: "card" }, h("p", { class: "small muted" }, "Students can flag a question after answering it. Please pass real problems on so the question gets fixed for everyone."),
      h("ul", {}, reports.map((r) => h("li", {}, h("strong", {}, r.prompt), " ",
        h("span", { class: "small muted" }, Object.entries(r.reasons).map(([k, n]) => `${CUR.report_reasons[k]} ×${n}`).join(" · ")))))));
}

// ── boot ──
(async function boot() {
  try { CUR = await api("GET", "/api/curriculum"); }
  catch { app.textContent = "Can't reach the AI Ladder server. Check your connection and reload."; return; }
  document.getElementById("brand").addEventListener("click", (e) => { e.preventDefault(); home(); });
  if (store.get("studentCode")) studentHome();
  else if (store.get("teacherKey")) teacherDash();
  else home();
})();
window.addEventListener("unhandledrejection", (e) => { const m = document.querySelector(".error"); if (m) m.textContent = (e.reason && e.reason.message) || "Something went wrong"; });
