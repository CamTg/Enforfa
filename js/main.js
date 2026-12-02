// Điểm vào của app: trang chính, ôn thẻ từ, trang giới thiệu, và chuyển trang.

import { h, icon, sayChip } from "./ui.js";
import { store } from "./store.js";
import { dueCards, grade } from "./srs.js";
import { play, stop, audioUrl } from "./audio.js";
import { cancelRecording } from "./recorder.js";
import { renderLesson } from "./lesson.js";
import { stopStep, exportData } from "./timing.js";
import { renderMap } from "./map.js";
import { account, accountEnabled, explain } from "./account.js";
import { chime, markActive, streak, soundOn, setSoundOn, hasStamp, addStamp, stampCount } from "./fun.js";

const root = document.getElementById("app");
let course = null;
const lessonCache = new Map();

async function loadJSON(url) {
  const res = await fetch(url, { cache: "no-cache" });
  if (!res.ok) throw new Error(`${url}: ${res.status}`);
  return res.json();
}

async function getLesson(meta) {
  if (!lessonCache.has(meta.id)) lessonCache.set(meta.id, await loadJSON(meta.file));
  return lessonCache.get(meta.id);
}

function allLessons() {
  return course.weeks.flatMap((w) => w.lessons);
}

function lessonState(meta) {
  if (!meta.file) return "coming";
  const p = store.get("progress", meta.id);
  if (p?.done) return "done";
  if (p && p.step > 0) return "started";
  return "new";
}

// Tuần đang học: tuần đầu tiên còn bài chưa học xong.
function progressPosition() {
  const current = course.weeks.find((w) => w.lessons.some((l) => lessonState(l) !== "done")) || course.weeks.at(-1);
  const number = current?.number || 1;
  const stage = course.stages.find((st) => number >= st.from && number <= st.to) || course.stages[0];
  return { number, stage };
}

function weekState(n) {
  const { number } = progressPosition();
  if (n < number) return "done";
  if (n === number) return "current";
  return "future";
}

// Tuần nào có ít nhất một con dấu Thử ngoài đời.
function stampedWeeks() {
  const set = new Set();
  for (const w of course.weeks) if (w.lessons.some((l) => hasStamp(l.id))) set.add(w.number);
  return set;
}

function renderMapPage() {
  document.title = "Lộ trình · Enforfa";
  const { number } = progressPosition();
  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h("div", { class: "lesson-head-row" }, h("a", { class: "btn-back", href: "#/", "aria-label": "Về trang chính" }, icon("back")), h("p", { class: "lesson-title" }, "Lộ trình"))
    ),
    h("main", { class: "map-page", id: "main" }, renderMap(course, number, weekState, stampedWeeks(), weekSection))
  );
  const here = root.querySelector(".map-week.is-current");
  if (here) here.scrollIntoView({ block: "center" });
}

// Danh sách bài của một tuần, hiện dưới bản đồ khi người học bấm vào tuần ấy.
function weekSection(n) {
  const week = course.weeks.find((w) => w.number === n);
  if (!week) {
    return h(
      "section",
      { class: "week" },
      h("h2", {}, `Tuần ${n}`),
      h("p", { class: "hint" }, "Các bài của tuần này đang được soạn.")
    );
  }
  const ready = week.lessons.filter((l) => l.file).length;
  return h(
    "section",
    { class: "week" },
    h("h2", {}, week.title),
    week.goal && h("p", { class: "week-goal" }, week.goal),
    h(
      "ol",
      { class: "lesson-list" },
      ...week.lessons.map((l, i) => {
        const state = lessonState(l);
        const num = h("span", { class: "lesson-num" }, String(i + 1));
        const name = h("span", { class: "lesson-name" }, l.title);
        if (!l.file) return h("li", {}, h("div", { class: "lesson-item is-coming" }, num, name));
        const label = { done: "Đã học", started: "Đang học", new: "Chưa học" }[state];
        return h("li", {}, h("a", { class: `lesson-item is-${state}`, href: `#/bai/${l.id}` }, num, name, h("span", { class: `badge badge-${state}` }, label)));
      })
    ),
    ready < week.lessons.length &&
      h("p", { class: "hint week-note" }, `Đã có ${ready} trên ${week.lessons.length} bài của tuần. Các bài còn lại đang được soạn.`)
  );
}

// ---- Chào người mới ----

function isInstalled() {
  return window.matchMedia?.("(display-mode: standalone)").matches || navigator.standalone === true;
}

function renderWelcome() {
  document.title = "Chào bạn · Enforfa";
  const first = allLessons().find((l) => l.file);
  const screens = [
    () => [
      h("h1", {}, "Chào bạn đến với Enforfa"),
      h("p", {}, "Enforfa giúp bạn học tiếng Anh từ con số không."),
      h("p", {}, `Phần 1 của chương trình dài ${course.totalWeeks} tuần, nhắm đưa bạn tới trình độ tự lo được việc thường ngày bằng tiếng Anh. App miễn phí và không cần tài khoản.`),
    ],
    () => [
      h("h1", {}, "Cách học"),
      h("p", {}, "Mỗi bài có năm phần nối nhau: Nghe, Học, Luyện, Nói và Viết."),
      h("p", {}, "Cụm tiếng Anh nào được tô màu vàng thì bấm vào là nghe. Bạn thử bấm vào cụm dưới đây:"),
      sayChip("Hello", (btn) => play(audioUrl(first.id, "hello"), btn), "say-big", "Xin chào"),
      h("p", {}, "Mỗi ngày, trước khi học bài mới, bạn ôn các thẻ từ đến hạn ở trang chính. Bạn dừng được ở bất cứ bước nào, và lần sau mở app, bài tiếp tục từ chỗ đó."),
    ],
    () => [
      h("h1", {}, "Nghe trước rồi mới đọc"),
      h("p", {}, "Nhiều từ tiếng Anh không đọc theo mặt chữ như tiếng Việt, nên nhìn chữ viết bạn chưa chắc đoán được cách đọc. Gặp từ nào, bạn cũng bấm nghe trước rồi mới đọc theo."),
      h("p", {}, "Bạn đừng ghi cách đọc bằng chữ Việt, như \"hê-lô\" cho hello: quen ghi như vậy thì dần dần bạn sẽ đọc tiếng Anh theo âm tiếng Việt, và người nói tiếng Anh khó nghe ra."),
    ],
    () => [
      h("h1", {}, "Gõ tiếng Anh trên điện thoại"),
      h("p", {}, "Ở phần Viết, bạn gõ câu tiếng Anh trên bàn phím điện thoại. Trước khi gõ, bạn chuyển sang bàn phím tiếng Anh, vì bàn phím tiếng Việt kiểu Telex sẽ tự đổi chữ tiếng Anh, như \"too\" thành \"tô\" hay \"meet\" thành \"mêt\"."),
      h("p", {}, "Trên iPhone, bạn bấm nút quả địa cầu ở góc dưới bàn phím cho tới khi bàn phím hiện chữ English. Trên điện thoại Android, cách đổi tùy loại bàn phím; thường là bấm nút quả địa cầu hoặc giữ phím cách."),
    ],
    () => {
      const ios = /iPhone|iPad|iPod/.test(navigator.userAgent);
      const parts = [h("h1", {}, "Đưa Enforfa ra màn hình chính")];
      parts.push(h("p", {}, "Khi Enforfa nằm trên màn hình chính, bạn mở app như mọi ứng dụng khác, không phải gõ địa chỉ. Những bài đã mở trước đó vẫn học được khi không có mạng."));
      if (installPrompt) {
        const btn = h("button", { class: "btn btn-secondary btn-wide", type: "button" }, "Thêm vào màn hình chính");
        btn.addEventListener("click", async () => {
          installPrompt.prompt();
          await installPrompt.userChoice.catch(() => {});
          installPrompt = null;
          btn.replaceWith(h("p", { class: "hint" }, "Xong. Từ nay bạn mở Enforfa từ màn hình chính."));
        });
        parts.push(btn);
      } else if (ios) {
        parts.push(h("p", {}, "Trên iPhone, bạn mở trang này bằng Safari, bấm nút Chia sẻ (hình vuông có mũi tên chỉ lên) ở thanh dưới, rồi chọn Thêm vào màn hình chính."));
      } else {
        parts.push(h("p", {}, "Bạn mở menu của trình duyệt (thường là nút ba chấm ở góc trên), rồi chọn Thêm vào màn hình chính hoặc Cài đặt ứng dụng."));
      }
      return parts;
    },
  ];
  // Màn hình cuối (đưa app ra màn hình chính) bỏ đi nếu app đã được cài.
  const order = isInstalled() ? screens.slice(0, -1) : screens;
  let i = 0;
  const body = h("main", { class: "welcome", id: "main", tabindex: "-1" });
  const dots = h("p", { class: "welcome-dots", "aria-hidden": "true" });
  const nextBtn = h("button", { class: "btn btn-primary", type: "button" });
  const skip = h("button", { class: "btn btn-quiet", type: "button" }, "Bỏ qua");
  const finish = () => {
    store.put("settings", "onboarded", { at: Date.now() });
    location.hash = first ? `#/bai/${first.id}` : "#/";
  };
  skip.addEventListener("click", () => {
    store.put("settings", "onboarded", { at: Date.now() });
    // Khi mở lại từ trang giới thiệu, địa chỉ đang là #/chao-mung; đổi về trang chính.
    if (location.hash === "#/" || location.hash === "") route();
    else location.hash = "#/";
  });
  nextBtn.addEventListener("click", () => {
    if (i < order.length - 1) {
      i += 1;
      draw();
    } else finish();
  });
  function draw() {
    body.replaceChildren(...order[i](), dots);
    dots.textContent = order.map((_, k) => (k === i ? "●" : "○")).join(" ");
    nextBtn.textContent = i < order.length - 1 ? "Tiếp tục" : "Bắt đầu bài 1";
    body.focus({ preventScroll: true });
  }
  root.replaceChildren(
    h(
      "header",
      { class: "home-head" },
      h("p", { class: "brand" }, "Enforfa"),
      accountEnabled && !account.user && h("a", { class: "home-head-link", href: "#/cua-ban" }, "Đã có tài khoản? Đăng nhập")
    ),
    body,
    h("footer", { class: "lesson-foot" }, skip, nextBtn)
  );
  draw();
}

// ---- Trang chính ----

function renderHome() {
  document.title = "Enforfa";
  const lessons = allLessons();
  const today = lessons.find((l) => l.file && lessonState(l) !== "done");
  const due = dueCards().length;

  const todayBlock = today
    ? (() => {
        const p = store.get("progress", today.id);
        const started = lessonState(today) === "started";
        const pct = started && p.total ? Math.round((p.step / p.total) * 100) : 0;
        return h(
          "section",
          { class: "today" },
          h("p", { class: "today-label" }, started ? "Học tiếp bài hôm nay" : "Bài hôm nay"),
          h("h2", {}, today.title),
          started && h("div", { class: "meter", role: "img", "aria-label": `Đã học ${pct}% bài` }, h("span", { style: `width:${pct}%` })),
          h("a", { class: "btn btn-primary btn-wide", href: `#/bai/${today.id}` }, started ? "Học tiếp" : "Bắt đầu học")
        );
      })()
    : h(
        "section",
        { class: "today" },
        h("h2", {}, "Bạn đã học hết các bài đang có"),
        h("p", {}, "Bài mới đang được soạn. Trong lúc chờ, bạn ôn thẻ từ mỗi ngày để không quên.")
      );

  const reviewBlock = h(
    "section",
    { class: "review-row" },
    due > 0
      ? h("a", { class: "btn btn-secondary btn-wide", href: "#/on-tu" }, `Ôn từ: ${due} thẻ đến hạn`)
      : h("p", { class: "hint" }, "Hôm nay chưa có thẻ từ nào đến hạn ôn.")
  );

  // Thẻ lộ trình: tuần đang học, mỗi bài của tuần là một ô trên thanh tiến độ.
  const { number: weekNo, stage } = progressPosition();
  const thisWeek = course.weeks.find((w) => w.number === weekNo);
  const weekLessons = thisWeek ? thisWeek.lessons : [];
  const doneInWeek = weekLessons.filter((l) => lessonState(l) === "done").length;
  const roadmap =
    course.stages &&
    h(
      "a",
      { class: "roadmap-card", href: "#/lo-trinh" },
      h("span", { class: "roadmap-label" }, `Lộ trình · Tuần ${weekNo} trên ${course.totalWeeks} · Chặng ${stage.id}`),
      h("span", { class: "roadmap-main" }, thisWeek ? thisWeek.title : stage.title),
      h(
        "span",
        { class: "segments", role: "img", "aria-label": `Đã học ${doneInWeek} trên ${weekLessons.length} bài của tuần` },
        ...weekLessons.map((l) => h("span", { class: `seg is-${lessonState(l)}` }))
      ),
      h("span", { class: "roadmap-count" }, `Đã học ${doneInWeek} trên ${weekLessons.length} bài của tuần`),
      h("span", { class: "roadmap-cta" }, "Xem bản đồ lộ trình")
    );

  // Nhắc thử ngoài đời: bài đã học xong mà chưa nhận con dấu.
  const pendingStamp = lessons.filter((l) => l.file && lessonState(l) === "done" && !hasStamp(l.id)).at(-1);
  const tryBlock =
    pendingStamp &&
    (() => {
      const text = h("p", { class: "real-task" }, "…");
      const btn = h("button", { class: "btn btn-outline", type: "button" }, "Tôi đã thử rồi");
      const box = h("section", { class: "try-card" }, h("p", { class: "today-label" }, `Thử ngoài đời · ${pendingStamp.title}`), text, btn);
      getLesson(pendingStamp).then((l) => {
        if (l.realTask) text.textContent = l.realTask;
        else box.remove();
      }).catch(() => box.remove());
      btn.addEventListener("click", () => {
        addStamp(pendingStamp.id);
        chime();
        route();
      });
      return box;
    })();
  const days = streak();

  root.replaceChildren(
    h(
      "header",
      { class: "home-head" },
      h("p", { class: "brand" }, "Enforfa"),
      h("p", { class: "tagline" }, "Mỗi ngày học một bài tiếng Anh."),
      days > 1 && h("p", { class: "streak" }, h("span", { class: "streak-num" }, String(days)), " ngày học liên tiếp")
    ),
    h(
      "main",
      { class: "home", id: "main" },
      !store.persistent &&
        h("p", { class: "warn" }, "Trình duyệt này đang không cho lưu dữ liệu, nên tiến độ sẽ mất khi đóng trang. Bạn mở app bằng cửa sổ thường, không dùng chế độ ẩn danh."),
      todayBlock,
      reviewBlock,
      tryBlock,
      roadmap
    ),
    h("footer", { class: "home-foot" }, h("a", { href: "#/gioi-thieu" }, "Về Enforfa và quyền riêng tư"))
  );
}

// ---- Ôn thẻ từ ----

async function renderReview() {
  document.title = "Ôn từ · Enforfa";
  const queue = dueCards();
  const metas = new Map(allLessons().map((l) => [l.id, l]));
  const lessons = new Map();
  for (const c of queue) {
    if (!lessons.has(c.lessonId) && metas.get(c.lessonId)?.file) lessons.set(c.lessonId, await getLesson(metas.get(c.lessonId)));
  }
  const items = queue
    .map((c) => {
      const lesson = lessons.get(c.lessonId);
      const card = lesson?.cards.find((x) => x.id === c.cardId);
      return card && { id: c.id, lesson, card };
    })
    .filter(Boolean);

  const body = h("main", { class: "review", id: "main", tabindex: "-1" });
  const counter = h("p", { class: "review-count" });
  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h(
        "div",
        { class: "lesson-head-row" },
        h("a", { class: "btn-back", href: "#/", "aria-label": "Về trang chính" }, icon("back")),
        h("p", { class: "lesson-title" }, "Ôn từ"),
        counter
      )
    ),
    body
  );

  let done = 0;
  const total = items.length;

  function nextCard() {
    counter.textContent = `${done}/${total}`;
    const item = items.shift();
    if (!item) {
      body.replaceChildren(
        h(
          "section",
          { class: "finish" },
          h("div", { class: "finish-mark" }, icon("check")),
          h("h1", {}, "Xong lượt ôn hôm nay"),
          h("a", { class: "btn btn-primary btn-wide", href: "#/" }, "Về trang chính")
        )
      );
      return;
    }
    const speak = (btn) => play(audioUrl(item.lesson.id, item.card.audio), btn);
    const meaning = h("p", { class: "card-meaning", hidden: true }, item.card.vi);
    const answer = h(
      "div",
      { class: "card-grade", hidden: true },
      h("button", { class: "btn btn-secondary", type: "button", onclick: () => {
        grade(item.id, false);
        markActive();
        items.push(item); // Gặp lại ở cuối lượt.
        nextCard();
      } }, "Chưa nhớ"),
      h("button", { class: "btn btn-primary", type: "button", onclick: () => {
        grade(item.id, true);
        markActive();
        chime();
        done += 1;
        nextCard();
      } }, "Nhớ rồi")
    );
    const reveal = h("button", { class: "btn btn-primary btn-wide", type: "button", onclick: () => {
      meaning.hidden = false;
      answer.hidden = false;
      reveal.hidden = true;
    } }, "Xem nghĩa");
    body.replaceChildren(
      h(
        "section",
        { class: "flashcard" },
        h("p", { class: "hint" }, "Nghe từ, đọc to theo, rồi nhớ lại nghĩa trước khi bấm Xem nghĩa."),
        sayChip(item.card.en, speak, "say-big"),
        meaning,
        reveal,
        answer
      )
    );
    speak();
  }
  nextCard();
}

// ---- Giới thiệu và quyền riêng tư ----

function learnerStats() {
  const lessonsDone = store.list("progress").filter((p) => p.done).length;
  const cards = store.list("cards").length;
  const stamps = store.list("stamps").length;
  const days = streak();
  const stat = (n, label, href) =>
    h(
      "li",
      {},
      href
        ? h("a", { class: "stat-link", href }, h("span", { class: "stat-num" }, String(n)), h("span", {}, label), h("span", { class: "stat-more" }, "Xem kho thẻ"))
        : [h("span", { class: "stat-num" }, String(n)), h("span", {}, label)]
    );
  return h(
    "ul",
    { class: "stats" },
    stat(lessonsDone, "bài đã học xong"),
    stat(cards, "thẻ từ trong kho ôn", "#/the-tu"),
    stat(days, "ngày học liên tiếp"),
    stat(stamps, "con dấu Thử ngoài đời")
  );
}

// Bảng IPA: mỗi ký hiệu của tiếng Anh Mỹ kèm hai từ ví dụ bấm nghe được.
// Không phát âm từng âm đứng riêng, vì giọng máy đọc âm đứng riêng không rõ.
let ipaData = null;
async function renderIpa() {
  document.title = "Bảng IPA · Enforfa";
  ipaData = ipaData || (await (await fetch("content/ipa/ipa.json", { cache: "no-cache" })).json());
  const lessonsById = new Map(allLessons().map((l) => [l.id, l]));
  const where = (id) => {
    const meta = lessonsById.get(id);
    if (!meta) return null;
    const [w, l] = id.match(/\d+/g);
    const done = lessonState(meta) === "done";
    return h("span", { class: `ipa-where${done ? " is-done" : ""}` }, done ? `Đã học · tuần ${w}, bài ${l}` : `Tuần ${w}, bài ${l}`);
  };
  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h("div", { class: "lesson-head-row" }, h("a", { class: "btn-back", href: "#/", "aria-label": "Về trang chính" }, icon("back")), h("p", { class: "lesson-title" }, "Bảng IPA"))
    ),
    h(
      "main",
      { class: "archive ipa", id: "main" },
      h("p", {}, "IPA là bảng ký hiệu phiên âm quốc tế. Mỗi ký hiệu ứng với một âm, nên khi đã quen, nhìn ký hiệu trong từ điển là bạn biết từ đọc thế nào. Bảng này là các âm của tiếng Anh Mỹ."),
      h("p", { class: "hint" }, "Bấm vào từ ví dụ để nghe âm ấy trong từ. Dấu hai chấm (ː) sau một ký hiệu nghĩa là âm đọc dài. Ký hiệu nào đã có trong bài ghi số tuần và bài; học xong bài ấy thì ghi \"Đã học\"."),
      ...ipaData.groups.map((group) =>
        h(
          "section",
          { class: "ipa-group" },
          h("h2", {}, group.title),
          h(
            "ul",
            { class: "ipa-grid" },
            ...group.items.map((item) =>
              h(
                "li",
                { class: `ipa-card${item.lesson ? " has-lesson" : ""}` },
                h("span", { class: "ipa-symbol", lang: "en" }, `/${item.symbol}/`),
                h(
                  "span",
                  { class: "ipa-examples" },
                  ...item.examples.map((ex) => sayChip(ex.word, (btn) => play(audioUrl("ipa", ex.audio), btn), "say-small"))
                ),
                item.note && h("span", { class: "ipa-note" }, item.note),
                item.lesson && where(item.lesson)
              )
            )
          )
        )
      )
    )
  );
}

// Kho thẻ từ: mọi thẻ người học đã có, xếp theo bài, kèm ngày ôn lại.
async function renderCardArchive() {
  document.title = "Kho thẻ từ · Enforfa";
  const all = store.list("cards");
  const metas = allLessons().filter((l) => l.file);
  const groups = [];
  for (const meta of metas) {
    const mine = all.filter((c) => c.lessonId === meta.id);
    if (!mine.length) continue;
    const lesson = await getLesson(meta);
    const byId = new Map(mine.map((c) => [c.cardId, c]));
    const items = lesson.cards.filter((c) => byId.has(c.id)).map((card) => ({ card, state: byId.get(card.id) }));
    groups.push({ meta, lesson, items });
  }
  const today = new Date();
  today.setHours(23, 59, 59, 999);
  const when = (due) => {
    if (due <= today.getTime()) return "Ôn hôm nay";
    const d = new Date(due);
    return `Ôn lại ngày ${d.getDate()}/${d.getMonth() + 1}`;
  };
  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h("div", { class: "lesson-head-row" }, h("a", { class: "btn-back", href: "#/cua-ban", "aria-label": "Về trang Của bạn" }, icon("back")), h("p", { class: "lesson-title" }, "Kho thẻ từ"))
    ),
    h(
      "main",
      { class: "archive", id: "main" },
      h("p", { class: "hint" }, `${all.length} thẻ từ. Thẻ nào bạn nhớ lâu thì ngày ôn lại cách xa hơn. Bấm vào thẻ để nghe.`),
      !groups.length && h("p", {}, "Kho còn trống. Học xong một bài, thẻ từ của bài ấy sẽ vào đây."),
      ...groups.map(({ meta, lesson, items }) =>
        h(
          "section",
          { class: "archive-group" },
          h("h2", {}, lesson.title),
          h(
            "ul",
            { class: "archive-list" },
            ...items.map(({ card, state }) =>
              h(
                "li",
                {},
                sayChip(card.en, (btn) => play(audioUrl(meta.id, card.audio), btn), "", card.vi),
                h("span", { class: "archive-due" }, when(state.due))
              )
            )
          )
        )
      )
    )
  );
}

function renderLearner() {
  document.title = "Của bạn · Enforfa";
  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h("div", { class: "lesson-head-row" }, h("a", { class: "btn-back", href: "#/", "aria-label": "Về trang chính" }, icon("back")), h("p", { class: "lesson-title" }, "Của bạn"))
    ),
    h(
      "main",
      { class: "about", id: "main" },
      h("h1", {}, "Việc học của bạn"),
      learnerStats(),
      accountEnabled && h("h2", {}, "Tài khoản"),
      accountEnabled && accountBlock(),
      h("h2", {}, "Cài đặt"),
      soundToggle(),
      h("h2", {}, "Số liệu học thử"),
      h("p", {}, "Trong giai đoạn thử, app ghi lại bạn ở mỗi bước bao lâu, chọn sai bao nhiêu lần và tự đánh giá phần Nói ra sao, để người soạn bài biết chỗ nào cần sửa. Số liệu này chỉ nằm trên máy, không gồm ghi chú hay bản thu của bạn, và chỉ được gửi đi khi bạn bấm nút dưới đây."),
      exportBlock(),
      h("ul", { class: "link-list" },
        h("li", {}, h("a", { href: "#/chao-mung" }, "Xem lại hướng dẫn cách học")),
        h("li", {}, h("a", { href: "#/gioi-thieu" }, "Về Enforfa và quyền riêng tư")))
    )
  );
}

function renderAbout() {
  document.title = "Về Enforfa · Enforfa";
  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h("div", { class: "lesson-head-row" }, h("a", { class: "btn-back", href: "#/cua-ban", "aria-label": "Về trang Của bạn" }, icon("back")), h("p", { class: "lesson-title" }, "Về Enforfa"))
    ),
    h(
      "main",
      { class: "about", id: "main" },
      h("h1", {}, "Enforfa là gì"),
      h("p", {}, "Enforfa là chương trình tự học tiếng Anh miễn phí, phi lợi nhuận, dành cho người lớn nói tiếng Việt. Chương trình giúp bạn nghe, nói, đọc, viết đủ để giao tiếp và làm việc với người nói tiếng Anh: từ chào hỏi, đánh vần tên, tới đi khám, làm giấy tờ và đi làm."),
      h("h2", {}, "Dữ liệu và quyền riêng tư"),
      h("p", {}, "Tiến độ, thẻ từ và ghi chú được lưu ngay trên điện thoại hay máy tính bạn đang dùng. Khi chưa đăng nhập, đổi máy hoặc xóa dữ liệu trình duyệt thì những thứ này sẽ mất."),
      accountEnabled &&
        h("p", {}, "Khi bạn tạo tài khoản và đăng nhập ở trang Của bạn, tiến độ, thẻ từ, ghi chú, mục tiêu và kết quả các bài kiểm tra được gửi lên máy chủ của Supabase, gắn với địa chỉ email của bạn, để bạn mở lại được trên máy khác. Chỉ bạn đọc được những dữ liệu này qua app; người quản trị chương trình xem được chúng trong trang quản trị. Muốn xóa tài khoản và dữ liệu, bạn báo cho người phụ trách lớp."),
      h("p", {}, "Bản thu giọng của bạn chỉ nằm trên máy này. App không gửi bản thu đi đâu."),
      h("p", {}, "Ở phần Nói, nút Cho máy nghe thử dùng bộ nhận dạng giọng nói của trình duyệt để đổi câu bạn nói thành chữ. Để làm việc này, câu bạn nói được gửi tới dịch vụ nhận dạng của Google hoặc Apple, nên app hỏi ý bạn trước lần dùng đầu tiên. Nút này không bắt buộc, và app không lưu câu ấy."),
      h("p", {}, "Số liệu học thử (thời gian ở mỗi bước, số lần chọn sai) cũng chỉ nằm trên máy, và chỉ được gửi đi khi bạn tự bấm nút Xuất số liệu học thử ở trang Của bạn."),
      h("h2", {}, "Nguồn và ghi công"),
      h("p", {}, "Giọng đọc mẫu được tạo bằng Kokoro, một công cụ chuyển văn bản thành giọng nói mã nguồn mở. Nội dung bài học phát hành theo giấy phép CC BY 4.0, mã nguồn theo giấy phép MIT."),
      h("p", {}, "Một số hội thoại và ý tưởng bài học được phỏng theo các tài liệu sau:"),
      h(
        "ul",
        { class: "credits" },
        h("li", {}, "Cách học ba lượt nghe của Latinum Institute (EFL Vietnamese)."),
        h("li", {}, "Let's Learn English, Level 1, của Voice of America (VOA) Learning English. Nội dung do VOA sản xuất thuộc phạm vi công cộng."),
        h("li", {}, "English Language Proficiency Standards for Adult Education (2016), của Bộ Giáo dục Hoa Kỳ."),
        h("li", {}, "Teaching English as a Foreign Language to Large, Multilevel Classes (1992), của Peace Corps.")
      ),
      h("p", {}, h("a", { href: "https://github.com/CamTg/Enforfa" }, "Mã nguồn của Enforfa trên GitHub"))
    )
  );
}

// Khối tài khoản ở trang Của bạn: đăng nhập, tạo tài khoản, xem trạng thái
// đồng bộ, đổi mật khẩu và đăng xuất.
function accountBlock() {
  const box = h("div", { class: "account" });
  const field = (label, input) => h("label", { class: "form-field" }, h("span", { class: "form-label", lang: "vi" }, label), input);
  const when = (ms) => new Date(ms).toLocaleTimeString("vi-VN", { hour: "2-digit", minute: "2-digit" });

  function signedOut(note) {
    const email = h("input", { class: "write-input", type: "email", autocomplete: "email", autocapitalize: "none", spellcheck: "false", inputmode: "email" });
    const password = h("input", { class: "write-input", type: "password", autocomplete: "current-password", minlength: "8" });
    const status = h("p", { class: "hint", role: "status" }, note || "");
    const signIn = h("button", { class: "btn btn-primary btn-wide", type: "submit" }, "Đăng nhập");
    const signUp = h("button", { class: "btn btn-secondary btn-wide", type: "button" }, "Tạo tài khoản mới");
    const busy = (on) => [signIn, signUp].forEach((b) => (b.disabled = on));
    const read = () => {
      const e = email.value.trim().toLowerCase();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return (status.textContent = "Bạn gõ địa chỉ email của mình, ví dụ ten@gmail.com."), null;
      if (password.value.length < 8) return (status.textContent = "Mật khẩu cần ít nhất 8 ký tự."), null;
      return { e, p: password.value };
    };
    const run = async (kind) => {
      const v = read();
      if (!v) return;
      busy(true);
      status.textContent = kind === "in" ? "Đang đăng nhập…" : "Đang tạo tài khoản…";
      try {
        if (kind === "in") await account.signIn(v.e, v.p);
        else if (!(await account.signUp(v.e, v.p))) {
          status.textContent = "Tài khoản đã được tạo nhưng cần xác nhận qua email trước khi đăng nhập. Bạn mở hộp thư và bấm vào đường dẫn trong thư.";
          busy(false);
          return;
        }
        route();
      } catch (err) {
        status.textContent = explain(err);
        busy(false);
      }
    };
    const form = h("form", { class: "account-form", novalidate: true }, field("Email", email), field("Mật khẩu (ít nhất 8 ký tự)", password), signIn, signUp, status);
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      run("in");
    });
    signUp.addEventListener("click", () => run("up"));
    const hasLocal = store.list("progress").length > 0;
    box.replaceChildren(
      ...[
        h("p", {}, "Đăng nhập để tiến trình học được giữ trên tài khoản. Bạn đổi máy hay xóa dữ liệu trình duyệt thì chỉ cần đăng nhập lại."),
        hasLocal && h("p", { class: "hint" }, "Những gì bạn đã học trên máy này sẽ được đưa lên tài khoản khi bạn đăng nhập."),
        form,
        h("p", { class: "hint" }, "Quên mật khẩu thì bạn báo cho người phụ trách lớp để được đặt lại."),
      ].filter(Boolean)
    );
  }

  function signedIn() {
    const line = h("p", { class: "hint", role: "status" });
    const paint = () => {
      const { state, at, error } = account.status;
      const waiting = account.waiting;
      if (state === "syncing") line.textContent = "Đang lưu lên tài khoản…";
      else if (error === "offline") line.textContent = `Chưa có mạng. ${waiting} mục đang chờ, app sẽ tự gửi khi có mạng.`;
      else if (error) line.textContent = "Chưa lưu được lên tài khoản. App sẽ tự thử lại; tiến trình vẫn còn trên máy này.";
      else if (waiting) line.textContent = `${waiting} mục đang chờ gửi lên tài khoản.`;
      else line.textContent = at ? `Đã lưu lên tài khoản lúc ${when(at)}.` : "Tiến trình của bạn được lưu lên tài khoản.";
    };
    const syncBtn = h("button", { class: "btn btn-secondary btn-wide", type: "button" }, "Lưu lên tài khoản ngay");
    syncBtn.addEventListener("click", () => account.syncNow());

    const pwInput = h("input", { class: "write-input", type: "password", autocomplete: "new-password", minlength: "8" });
    const pwStatus = h("p", { class: "hint", role: "status" });
    const pwForm = h("form", { class: "account-form", novalidate: true }, field("Mật khẩu mới (ít nhất 8 ký tự)", pwInput), h("button", { class: "btn btn-secondary btn-wide", type: "submit" }, "Đổi mật khẩu"), pwStatus);
    pwForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (pwInput.value.length < 8) return void (pwStatus.textContent = "Mật khẩu cần ít nhất 8 ký tự.");
      pwStatus.textContent = "Đang đổi…";
      try {
        await account.changePassword(pwInput.value);
        pwInput.value = "";
        pwStatus.textContent = "Đã đổi mật khẩu.";
      } catch (err) {
        pwStatus.textContent = explain(err);
      }
    });

    const outStatus = h("p", { class: "hint", role: "status" });
    const outBtn = h("button", { class: "btn btn-quiet btn-wide", type: "button" }, "Đăng xuất");
    let force = false;
    outBtn.addEventListener("click", async () => {
      outBtn.disabled = true;
      outStatus.textContent = "Đang lưu lần cuối rồi đăng xuất…";
      const done = await account.signOut({ force });
      if (done) return route();
      force = true;
      outBtn.disabled = false;
      outBtn.textContent = "Vẫn đăng xuất và bỏ phần chưa lưu";
      outStatus.textContent = "Còn phần chưa lưu được lên tài khoản, có thể vì chưa có mạng. Nếu đăng xuất bây giờ, phần ấy sẽ mất. Bạn nên chờ có mạng rồi đăng xuất.";
    });

    box.replaceChildren(
      h("p", {}, "Bạn đang đăng nhập bằng ", h("strong", {}, account.user.email), "."),
      line,
      syncBtn,
      h("details", { class: "account-more" }, h("summary", {}, "Đổi mật khẩu"), pwForm),
      outBtn,
      h("p", { class: "hint" }, "Khi đăng xuất, tiến trình trên máy này được xóa đi; nó vẫn nằm trên tài khoản và hiện lại khi bạn đăng nhập. Bản thu giọng thì chỉ nằm trên máy, không theo tài khoản."),
      outStatus
    );
    paint();
    const off = account.subscribe(() => {
      if (!box.isConnected) return off();
      if (!account.user) return signedOut("Phiên đăng nhập đã hết hạn. Bạn đăng nhập lại; tiến trình trên máy này vẫn còn.");
      paint();
    });
  }

  if (account.user) signedIn();
  else signedOut(account.status.error === "expired" ? "Phiên đăng nhập đã hết hạn. Bạn đăng nhập lại; tiến trình trên máy này vẫn còn." : "");
  return box;
}

function soundToggle() {
  const input = h("input", { type: "checkbox", id: "sound", checked: soundOn() });
  input.addEventListener("change", () => {
    setSoundOn(input.checked);
    if (input.checked) chime();
  });
  return h("label", { class: "toggle", for: "sound" }, input, h("span", {}, "Âm báo ngắn khi làm đúng"));
}

function exportBlock() {
  const status = h("p", { class: "hint", role: "status" });
  const button = h("button", { class: "btn btn-secondary btn-wide", type: "button" }, "Xuất số liệu học thử");
  button.addEventListener("click", async () => {
    const date = new Date().toISOString().slice(0, 10);
    const name = `enforfa-so-lieu-${date}.json`;
    const file = new File([JSON.stringify(exportData(), null, 2)], name, { type: "application/json" });
    // Trên điện thoại, mở bảng chia sẻ để gửi thẳng qua tin nhắn hay email.
    if (navigator.canShare?.({ files: [file] })) {
      try {
        await navigator.share({ files: [file], title: "Số liệu học thử Enforfa" });
        status.textContent = "Đã mở bảng chia sẻ. Bạn chọn cách gửi tệp cho người phụ trách đợt thử.";
        return;
      } catch (err) {
        if (err?.name === "AbortError") return;
      }
    }
    const url = URL.createObjectURL(file);
    const a = h("a", { href: url, download: name });
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status.textContent = `Đã tải tệp ${name} về máy. Bạn gửi tệp này cho người phụ trách đợt thử.`;
  });
  return h("div", { class: "export" }, button, status);
}

// ---- Chuyển trang ----

async function route() {
  // Rời bài bằng nút quay lại của trình duyệt cũng phải dừng tính giờ.
  stopStep();
  // Tiếng đang phát và micro đang thu của trang cũ không theo sang trang mới.
  stop();
  cancelRecording();
  const hash = location.hash || "#/";
  try {
    if (hash.startsWith("#/bai/")) {
      const meta = allLessons().find((l) => l.id === hash.slice(6));
      if (!meta?.file) {
        location.hash = "#/";
        return;
      }
      const lesson = await getLesson(meta);
      document.title = `${lesson.title} · Enforfa`;
      const list = allLessons();
      const next = list.slice(list.indexOf(meta) + 1).find((l) => l.file);
      renderLesson(root, lesson, { onExit: () => (location.hash = "#/"), next });
    } else if (hash === "#/on-tu") {
      await renderReview();
    } else if (hash === "#/chao-mung") {
      renderWelcome();
    } else if (hash === "#/lo-trinh") {
      renderMapPage();
    } else if (hash === "#/ipa") {
      await renderIpa();
    } else if (hash === "#/the-tu") {
      await renderCardArchive();
    } else if (hash === "#/cua-ban") {
      renderLearner();
    } else if (hash === "#/gioi-thieu") {
      renderAbout();
    } else if (!store.get("settings", "onboarded") && store.list("progress").length === 0) {
      renderWelcome();
    } else {
      renderHome();
    }
    const page = location.hash || "#/";
    const withTabs = !page.startsWith("#/bai/") && page !== "#/chao-mung" && !root.querySelector(".welcome");
    document.body.classList.toggle("has-tabs", withTabs);
    if (withTabs) root.append(tabBar(page));
  } catch (err) {
    console.error(err);
    root.replaceChildren(
      h("main", { class: "home", id: "main" }, h("p", { class: "warn" }, "Không tải được bài. Bạn kiểm tra kết nối mạng rồi mở lại trang."), h("a", { class: "btn btn-secondary", href: "#/" }, "Về trang chính"))
    );
  }
}

// Thanh điều hướng ở cuối màn hình, có ở mọi trang trừ lúc đang học một bài
// và màn hình chào người mới.
function tabBar(hash) {
  const due = dueCards().length;
  const tab = (href, iconName, label, extra) =>
    h(
      "a",
      { class: `tab${hash === href || (href === "#/cua-ban" && (hash === "#/gioi-thieu" || hash === "#/the-tu")) ? " is-on" : ""}`, href, "aria-current": hash === href ? "page" : null },
      icon(iconName),
      h("span", {}, label),
      extra || null
    );
  return h(
    "nav",
    { class: "tabbar", "aria-label": "Các trang chính" },
    tab("#/", "home", "Trang chính"),
    tab("#/on-tu", "cards", "Ôn từ", due ? h("span", { class: "tab-badge", "aria-label": `${due} thẻ đến hạn` }, String(due > 99 ? "99+" : due)) : null),
    tab("#/lo-trinh", "map", "Lộ trình"),
    tab("#/ipa", "ipa", "Bảng IPA"),
    tab("#/cua-ban", "person", "Của bạn")
  );
}

window.addEventListener("hashchange", route);

loadJSON("content/course.json")
  .then((data) => {
    course = data;
    route();
  })
  .catch(() => {
    root.replaceChildren(h("main", { class: "home" }, h("p", { class: "warn" }, "Không tải được app. Bạn kiểm tra kết nối mạng rồi mở lại trang.")));
  });

// ---- Cài app và chạy khi không có mạng ----

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
}

// Android và Chrome cho phép hiện hộp cài app; giữ sự kiện lại để nút "Thêm vào
// màn hình chính" dùng khi người học bấm.
let installPrompt = null;
window.addEventListener("beforeinstallprompt", (e) => {
  e.preventDefault();
  installPrompt = e;
});
