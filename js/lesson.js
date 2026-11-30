// Trình chạy một bài học: đi qua từng bước của các phần Nghe, Học, Luyện, Nói.

import { h, icon, sayChip } from "./ui.js";
import { play, stop, audioUrl, isSlow, setSlow } from "./audio.js";
import { store } from "./store.js";
import { addCards, bumpCards } from "./srs.js";
import { canRecord, startRecording, cancelRecording, saveClip, getClip } from "./recorder.js";
import { startStep, stopStep, markWrong } from "./timing.js";
import { chime, pop, celebrate, markActive, streak, hasStamp, addStamp } from "./fun.js";
import { canMachineListen, listenMode, hasConsent, saveConsent, listenOnce } from "./machine-listen.js";

export function renderLesson(root, lesson, { onExit: exitLesson, next: nextLesson = null }) {
  const onExit = () => {
    stopStep();
    exitLesson();
  };
  const steps = [];
  lesson.parts.forEach((part, partIndex) => {
    part.steps.forEach((step) => steps.push({ part, partIndex, step }));
  });

  const saved = store.get("progress", lesson.id);
  let index = saved && !saved.done ? Math.min(saved.step || 0, steps.length - 1) : 0;
  let finished = false;
  // Những bước người học đã mở, để thanh tiến độ của từng phần đúng cả khi
  // người học nhảy qua lại giữa các phần.
  const seen = new Set(saved?.seen || (saved && !saved.done ? steps.map((_, k) => k).filter((k) => k <= (saved.step || 0)) : []));

  // Câu luyện nghe có "vary": mỗi lần mở bước, app chọn ngẫu nhiên một giọng đọc
  // trong các bản của cùng một từ (mã "bed", "bed__2", "bed__3"…), để tai người
  // học quen với nhiều giọng. Trong một bước, mọi lần bấm nghe đều ra cùng một giọng.
  const variants = (audioId) => [audioId, ...Object.keys(lesson.audio).filter((k) => k.startsWith(`${audioId}__`))];
  let voicePick = 0;
  const varied = (audioId) => {
    const list = variants(audioId);
    return list[voicePick % list.length];
  };
  const sound = (audioId) => (button) => play(audioUrl(lesson.id, audioId), button);
  const text = (audioId) => lesson.audio[audioId]?.text ?? audioId;
  // Phát một hay nhiều câu nối nhau, như hai từ cần so "giống hay khác".
  const soundAll = (ids) => async (button) => {
    const list = Array.isArray(ids) ? ids : [ids];
    for (let i = 0; i < list.length; i++) {
      const ended = await play(audioUrl(lesson.id, list[i]), button);
      if (!ended) return;
      if (i < list.length - 1) {
        button.classList.add("is-playing");
        await new Promise((r) => setTimeout(r, 600));
      }
    }
    button.classList.remove("is-playing");
  };
  // Làm sai một câu có gắn thẻ từ thì thẻ ấy lên đầu lịch ôn.
  const wrong = (step) => {
    markWrong();
    if (step?.review) bumpCards(step.review);
    tally(step, "missed");
  };
  // Bài có bước "result" (bài kiểm tra) thì nhớ câu nào đã làm xong và câu nào
  // từng làm sai, để bước ấy đếm số câu đúng ngay lần đầu. Lưu trên máy, nên
  // người học dừng giữa chừng rồi mở lại vẫn còn.
  const hasResult = steps.some(({ step }) => step.type === "result");
  const test = { solved: new Set(), missed: new Set() };
  if (hasResult && saved && !saved.done) {
    const t = store.get("test", lesson.id);
    (t?.solved || []).forEach((k) => test.solved.add(k));
    (t?.missed || []).forEach((k) => test.missed.add(k));
  }
  function tally(step, kind) {
    if (!hasResult) return;
    const k = steps.findIndex((s) => s.step === step);
    if (k < 0 || test[kind].has(k)) return;
    test[kind].add(k);
    store.put("test", lesson.id, { solved: [...test.solved], missed: [...test.missed] });
  }
  const solve = (step) => tally(step, "solved");

  // Đổi chuỗi có {{mã}} thành câu có cụm tiếng Anh bấm nghe được.
  // {{mã|nghĩa}} thêm một dòng nghĩa tiếng Việt nhỏ ngay dưới cụm ấy.
  // [[$3.99]] vẽ một nhãn giá; [chữ](https://…) là đường dẫn mở ở thẻ mới.
  function richText(str) {
    const out = [];
    let last = 0;
    for (const m of str.matchAll(/\{\{(\w+)(?:\|([^}]+))?\}\}|\[\[([^\]]+)\]\]|\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g)) {
      out.push(str.slice(last, m.index));
      if (m[1]) out.push(sayChip(text(m[1]), sound(m[1]), "", m[2] || ""));
      else if (m[3]) out.push(priceTag(m[3]));
      else out.push(h("a", { href: m[5], target: "_blank", rel: "noopener" }, m[4]));
      last = m.index + m[0].length;
    }
    out.push(str.slice(last));
    return out;
  }
  // Một nhãn giá như trên kệ hàng. Nhiều dòng thì cách nhau bằng dấu gạch đứng.
  function priceTag(label, big = false) {
    return h("span", { class: `price-tag${big ? " is-big" : ""}`, lang: "en" }, ...label.split("|").map((line) => h("span", {}, line.trim())));
  }

  const main = h("main", { class: "lesson-body", id: "main", tabindex: "-1" });
  const nextBtn = h("button", { class: "btn btn-primary", type: "button", onclick: next }, "Tiếp tục");
  const prevBtn = h("button", { class: "btn btn-quiet", type: "button", onclick: prev }, "Quay lại");
  const partNav = h("ol", { class: "parts", "aria-label": "Các phần của bài" });
  const slowToggle = h(
    "button",
    {
      class: "btn-slow",
      type: "button",
      "aria-pressed": String(isSlow()),
      onclick: () => {
        setSlow(!isSlow());
        slowToggle.setAttribute("aria-pressed", String(isSlow()));
      },
    },
    "Nghe chậm"
  );

  root.replaceChildren(
    h(
      "header",
      { class: "lesson-head" },
      h(
        "div",
        { class: "lesson-head-row" },
        h("button", { class: "btn-back btn-home", type: "button", onclick: onExit, "aria-label": "Về trang chính", title: "Về trang chính" }, icon("home")),
        h("p", { class: "lesson-title" }, lesson.title),
        slowToggle
      ),
      partNav
    ),
    main,
    h("footer", { class: "lesson-foot" }, prevBtn, nextBtn)
  );

  // Ở bước gõ và bước điền chỗ trống, nút Tiếp tục không bị khóa: bấm khi chưa
  // kiểm tra thì app kiểm tra câu trả lời trước, và người học bấm lần nữa để đi tiếp.
  let checkFirst = null;
  function setReady(ready) {
    nextBtn.disabled = !ready;
    if (ready) checkFirst = null;
  }
  function needCheck(fn) {
    nextBtn.disabled = false;
    checkFirst = fn;
  }

  // Mỗi phần có một thanh chạy theo số bước người học đã mở trong phần đó.
  // Bấm vào tên phần thì nhảy tới bước đầu của phần ấy.
  function drawParts() {
    const here = finished || onIntro ? null : steps[index];
    partNav.replaceChildren(
      ...lesson.parts.map((part, i) => {
        const total = part.steps.length;
        const filled = finished ? total : steps.filter((st, k) => st.partIndex === i && seen.has(k)).length;
        const current = here?.partIndex === i;
        const pct = Math.round((filled / total) * 100);
        return h(
          "li",
          { class: `part${current ? " is-current" : ""}${filled === total ? " is-done" : ""}` },
          h(
            "button",
            {
              class: "part-btn",
              type: "button",
              disabled: finished,
              "aria-current": current ? "step" : null,
              onclick: () => goToPart(i),
            },
            h("span", { class: "part-name" }, part.title),
            h("span", { class: "part-track", "aria-hidden": "true" }, h("span", { class: "part-fill", style: `width:${pct}%` })),
            h("span", { class: "visually-hidden" }, `, đã mở ${filled} trên ${total} bước`)
          )
        );
      })
    );
  }

  function goToPart(i) {
    const first = steps.findIndex((st) => st.partIndex === i);
    if (first < 0 || finished) return;
    stop();
    onIntro = false;
    index = first;
    show();
  }

  // Tải sẵn toàn bộ âm thanh của bài một lần, sau âm thanh của bước đang mở,
  // để bài vẫn học được nếu mạng chập chờn hay mất hẳn giữa chừng.
  let prefetchedAll = false;
  function prefetchAll() {
    prefetchedAll = true;
    setTimeout(() => Object.keys(lesson.audio || {}).forEach((id) => fetch(audioUrl(lesson.id, id)).catch(() => {})), 1500);
  }

  // Tải sẵn âm thanh của bước, để khi người học bấm nghe (hay app tự phát)
  // thì tiếng ra ngay, không phải chờ tải qua mạng.
  function prefetch(step) {
    const ids = new Set();
    const add = (id) => id && lesson.audio[id] && ids.add(id);
    [].concat(step.audio || []).forEach((id) => (step.vary ? variants(id) : [id]).forEach(add));
    add(step.model);
    add(step.ask);
    (step.options || []).forEach((o) => add(o.audio));
    (step.items || []).forEach((it) => {
      add(it.ask);
      add(it.model);
    });
    (step.lines || []).forEach((l) => {
      add(l.audio);
      (l.chunks || []).forEach((c) => add(c.audio));
    });
    (step.body || []).forEach((b) => [...b.matchAll(/\{\{(\w+)/g)].forEach((m) => add(m[1])));
    ids.forEach((id) => fetch(audioUrl(lesson.id, id)).catch(() => {}));
  }

  function show() {
    const { step } = steps[index];
    // Rời bước cũ: dừng tiếng đang phát và tắt micro nếu đang thu dở.
    stop();
    cancelRecording();
    markActive();
    voicePick = Math.floor(Math.random() * 12);
    prefetch(step);
    seen.add(index);
    store.put("progress", lesson.id, { step: index, total: steps.length, done: saved?.done || false, seen: [...seen] });
    drawParts();
    startStep(lesson.id, index, step.type);
    prevBtn.hidden = index === 0;
    nextBtn.textContent = index === steps.length - 1 ? "Xong bài" : "Tiếp tục";
    setReady(true);
    checkFirst = null;
    const view = STEP_VIEWS[step.type](step);
    main.replaceChildren(view);
    main.focus({ preventScroll: true });
    window.scrollTo(0, 0);
  }

  function next() {
    if (checkFirst) {
      checkFirst();
      return;
    }
    if (onIntro) {
      onIntro = false;
      show();
      return;
    }
    if (index < steps.length - 1) {
      index += 1;
      show();
    } else {
      finish();
    }
  }

  function prev() {
    if (index > 0) {
      index -= 1;
      show();
    }
  }

  function finish() {
    finished = true;
    stop();
    cancelRecording();
    stopStep();
    addCards(lesson.id, lesson.cards || []);
    store.put("progress", lesson.id, { step: steps.length, total: steps.length, done: true, doneAt: Date.now() });
    drawParts();
    prevBtn.hidden = true;
    nextBtn.textContent = "Về trang chính";
    nextBtn.onclick = onExit;
    nextBtn.disabled = false;
    // Gỡ hàm next cũ để nút không chạy hai việc.
    nextBtn.removeEventListener("click", next);

    const note = store.get("notes", lesson.id);
    const area = h("textarea", { id: "note", rows: "4", placeholder: "Ví dụ: câu nào còn khó, từ nào muốn hỏi lại" });
    area.value = note?.text || "";
    let timer;
    area.addEventListener("input", () => {
      clearTimeout(timer);
      timer = setTimeout(() => store.put("notes", lesson.id, { text: area.value }), 400);
    });

    const days = streak();
    function stampBox() {
      const box = h("div", { class: "stamp-box" });
      const draw = () => {
        if (hasStamp(lesson.id)) {
          box.replaceChildren(
            h("span", { class: "stamp", "aria-hidden": "true" }, "✓"),
            h("p", {}, "Bạn đã thử ngoài đời và nhận một con dấu. Con dấu hiện trên bản đồ lộ trình.")
          );
        } else {
          const btn = h("button", { class: "btn btn-outline", type: "button" }, "Tôi đã thử rồi");
          btn.addEventListener("click", () => {
            addStamp(lesson.id);
            chime();
            draw();
            pop(box.querySelector(".stamp"));
          });
          box.replaceChildren(h("p", { class: "hint" }, "Thử xong thì bấm nút này để nhận con dấu. Nếu bạn rời bài trước, trang chính sẽ nhắc lại."), btn);
        }
      };
      draw();
      return box;
    }

    main.replaceChildren(
      h(
        "section",
        { class: "finish" },
        h("div", { class: "finish-mark" }, icon("check")),
        h("h1", {}, "Bạn đã học xong bài này"),
        days > 1 && h("p", { class: "streak-line" }, `Bạn đã học ${days} ngày liên tiếp.`),
        h("p", {}, `${(lesson.cards || []).length} thẻ từ của bài này đã được thêm vào phần ôn. Bạn ôn ngay bây giờ được, và app sẽ nhắc ôn lại vào những ngày sau.`),
        lesson.cards?.length && h("a", { class: "btn btn-secondary btn-wide", href: "#/on-tu" }, "Ôn ngay các thẻ vừa học"),
        nextLesson && h("a", { class: "btn btn-primary btn-wide finish-next", href: `#/bai/${nextLesson.id}` }, `Học bài tiếp theo: ${nextLesson.title}`),
        lesson.cards?.length && h("h2", {}, "Những gì bạn vừa học"),
        lesson.cards?.length &&
          h("div", { class: "learned" }, ...lesson.cards.map((c) => sayChip(c.en, sound(c.audio), "", c.vi))),
        lesson.realTask && h("h2", {}, "Thử ngoài đời hôm nay"),
        lesson.realTask && h("p", { class: "real-task" }, lesson.realTask),
        lesson.realTask && stampBox(),
        h("label", { for: "note", class: "field-label" }, "Ghi chú của bạn cho bài này"),
        area,
        h("p", { class: "hint" }, "Ghi chú tự lưu trên máy này.")
      )
    );
    main.focus({ preventScroll: true });
    window.scrollTo(0, 0);
    chime();
    celebrate(document.body);
  }

  // ---- Các kiểu bước ----

  const STEP_VIEWS = {
    text(step) {
      return h(
        "section",
        { class: "step step-text" },
        step.title && h("h1", {}, step.title),
        ...step.body.map((p) => h("p", {}, ...richText(p)))
      );
    },

    listen(step) {
      let playingAll = false;
      const playAll = async (button) => {
        if (playingAll) {
          playingAll = false;
          stop();
          return;
        }
        playingAll = true;
        for (const line of step.lines) {
          const ended = await play(audioUrl(lesson.id, line.audio), button);
          // Dừng cả đoạn khi người học bấm dừng hoặc bấm nghe một câu khác.
          if (!ended || !playingAll) break;
          button.classList.add("is-playing");
          await new Promise((r) => setTimeout(r, 450));
        }
        playingAll = false;
        button.classList.remove("is-playing");
      };
      const lines = step.lines.map((line, k) => {
        const who = lesson.speakers[line.speaker]?.name ?? line.speaker;
        let content;
        if (step.pass === 1 && step.layout) {
          // Danh sách chữ cái, số, cặp từ: mỗi mục một nút nghe, nghĩa hay ký hiệu ở dưới.
          content = h(
            "div",
            { class: "chunks" },
            ...line.chunks.map((c) =>
              h("div", { class: "chunk" }, sayChip(c.en, sound(c.audio || line.audio)), h("span", { class: "gloss" }, c.vi))
            )
          );
        } else if (step.pass === 1) {
          // Hội thoại: tiếng Anh và tiếng Việt đan xen theo từng cụm nhỏ, như cách học
          // của Latinum. Nút nghe đọc cả câu.
          content = h(
            "div",
            { class: "interlinear" },
            h(
              "button",
              { class: "btn-line", type: "button", onclick: (e) => sound(line.audio)(e.currentTarget), "aria-label": `Nghe câu của ${who || "người đọc"}` },
              icon("play")
            ),
            h(
              "p",
              { class: "interlinear-text" },
              ...line.chunks.flatMap((c) => [
                h("span", { class: "il-en", lang: "en" }, c.en),
                " ",
                h("span", { class: "il-vi" }, c.vi),
                " ",
              ])
            )
          );
        } else if (step.pass === 2) {
          content = h("div", {}, sayChip(text(line.audio), sound(line.audio), "say-line"), h("p", { class: "gloss" }, line.vi));
        } else {
          content = h(
            "button",
            { class: "btn-listen", type: "button", onclick: (e) => sound(line.audio)(e.currentTarget), "aria-label": who ? `Nghe câu của ${who}` : `Nghe mục ${k + 1}` },
            icon("play"),
            h("span", {}, step.layout ? String(k + 1) : "Nghe")
          );
        }
        return h("li", { class: `line line-${line.speaker}` }, who && h("span", { class: "who" }, who), content);
      });
      return h(
        "section",
        { class: "step step-listen" },
        h("h1", {}, step.title),
        h(
          "button",
          { class: "btn btn-secondary btn-playall", type: "button", onclick: (e) => playAll(e.currentTarget) },
          icon("play"),
          "Nghe cả đoạn"
        ),
        h("ol", { class: `dialogue${step.layout ? ` is-${step.layout}` : ""}` }, ...lines)
      );
    },

    choose(step) {
      setReady(false);
      const feedback = h("p", { class: "feedback", role: "status" });
      const options = step.options.map((opt) => {
        const choose = () => {
          if (opt.correct) {
            optionEls.forEach((el) => (el.disabled = true));
            chooseEl.classList.add("is-right");
            chime();
            solve(step);
            pop(chooseEl.closest(".option") || chooseEl);
            feedback.className = "feedback is-right";
            feedback.textContent = `Đúng rồi. ${step.explain || ""}`.trim();
            setReady(true);
          } else {
            wrong(step);
            chooseEl.classList.add("is-wrong");
            chooseEl.disabled = true;
            feedback.className = "feedback is-wrong";
            feedback.textContent = "Chưa đúng. Bạn nghe lại rồi chọn lần nữa.";
          }
        };
        let chooseEl;
        if (opt.audio) {
          chooseEl = h("button", { class: "option-pick", type: "button", onclick: choose }, "Chọn");
          return {
            node: h(
              "div",
              { class: "option option-audio" },
              sayChip(opt.label, sound(opt.audio), "say-label"),
              chooseEl
            ),
            chooseEl,
          };
        }
        chooseEl = h("button", { class: `option${step.tags ? " option-tag" : ""}`, type: "button", lang: "en", onclick: choose }, step.tags ? priceTag(opt.text) : opt.text);
        return { node: chooseEl, chooseEl };
      });
      const optionEls = options.map((o) => o.chooseEl);
      return h(
        "section",
        { class: "step step-choose" },
        h("h1", {}, step.prompt),
        step.tag && h("p", { class: "tag-row" }, priceTag(step.tag, true)),
        step.audio &&
          h(
            "button",
            { class: "btn-listen btn-listen-big", type: "button", onclick: (e) => soundAll(step.vary ? [].concat(step.audio).map(varied) : step.audio)(e.currentTarget) },
            icon("play"),
            h("span", {}, "Nghe")
          ),
        h("div", { class: `options${step.layout === "row" ? " is-row" : ""}` }, ...options.map((o) => o.node)),
        feedback
      );
    },

    order(step) {
      setReady(false);
      const picked = [];
      const answerLine = h("div", { class: "order-answer", "aria-live": "polite" });
      const bank = h("div", { class: "order-bank" });
      const feedback = h("p", { class: "feedback", role: "status" });
      const replay = h("div", { class: "order-replay" });
      const tiles = step.words.map((w) => h("button", { class: "tile", type: "button", lang: "en" }, w));

      function draw() {
        answerLine.replaceChildren(
          ...(picked.length ? picked.map((t) => t) : [h("span", { class: "order-empty" }, "Bấm chữ ở dưới để xếp câu")])
        );
        bank.replaceChildren(...tiles.filter((t) => !picked.includes(t)));
        if (picked.length === tiles.length) {
          const ok = picked.map((t) => t.textContent).join(" ") === step.answer.join(" ");
          if (ok) {
            tiles.forEach((t) => (t.disabled = true));
            answerLine.classList.add("is-right");
            chime();
            solve(step);
            pop(answerLine);
            feedback.className = "feedback is-right";
            feedback.textContent = step.audio ? "Đúng rồi. Bấm vào câu dưới đây để nghe lại." : "Đúng rồi.";
            if (step.audio) {
              const chip = sayChip(text(step.audio), sound(step.audio), "say-line", step.gloss || "");
              replay.replaceChildren(chip);
              sound(step.audio)(chip);
            }
            setReady(true);
          } else {
            wrong(step);
            feedback.className = "feedback is-wrong";
            feedback.textContent = "Chưa đúng. Bấm vào một chữ trong câu để đưa nó về chỗ cũ, rồi xếp lại.";
          }
        } else {
          feedback.textContent = "";
          feedback.className = "feedback";
        }
      }
      tiles.forEach((t) =>
        t.addEventListener("click", () => {
          const at = picked.indexOf(t);
          if (at >= 0) picked.splice(at, 1);
          else picked.push(t);
          draw();
        })
      );
      draw();
      return h("section", { class: "step step-order" }, h("h1", {}, step.prompt), answerLine, bank, feedback, replay);
    },

    speak(step) {
      const key = `${lesson.id}/${step.id}`;
      const status = h("p", { class: "hint", role: "status" });
      const mine = h("button", { class: "btn btn-secondary", type: "button", disabled: true }, icon("play"), "Nghe bản của bạn");
      const marks = h("div", { class: "marks", hidden: true });
      let clipUrl = null;

      async function loadExisting() {
        try {
          const clip = await getClip(`${key}:latest`);
          if (clip) useClip(clip.blob);
        } catch (_) {}
      }
      function useClip(blob) {
        if (clipUrl) URL.revokeObjectURL(clipUrl);
        clipUrl = URL.createObjectURL(blob);
        mine.disabled = false;
        mine.onclick = (e) => play(clipUrl, e.currentTarget);
        marks.hidden = false;
      }

      const recBtn = h("button", { class: "btn btn-record", type: "button" }, icon("mic"), "Thu âm");
      let stopFn = null;
      recBtn.addEventListener("click", async () => {
        if (stopFn) {
          const blob = await stopFn();
          stopFn = null;
          recBtn.classList.remove("is-recording");
          recBtn.replaceChildren(icon("mic"), "Thu lại");
          useClip(blob);
          status.textContent = "Đã lưu bản thu. Nghe câu mẫu rồi nghe bản của bạn.";
          saveClip(key, blob).catch(() => {
            status.textContent = "Nghe lại được ngay bây giờ, nhưng máy này không cho lưu bản thu.";
          });
          return;
        }
        try {
          stopFn = await startRecording();
          recBtn.classList.add("is-recording");
          recBtn.replaceChildren(icon("stop"), "Dừng");
          status.textContent = "Đang thu. Nói xong thì bấm Dừng.";
        } catch (_) {
          status.textContent = "Chưa thu được. Bạn cho phép app dùng micro trong cài đặt trình duyệt, rồi bấm Thu âm lần nữa.";
        }
      });

      const mark = store.get("marks", key);
      const markBtn = (value, label) =>
        h(
          "button",
          {
            class: `btn-mark${mark?.value === value ? " is-on" : ""}`,
            type: "button",
            "aria-pressed": String(mark?.value === value),
            onclick: (e) => {
              store.put("marks", key, { value });
              marks.querySelectorAll(".btn-mark").forEach((b) => {
                b.classList.remove("is-on");
                b.setAttribute("aria-pressed", "false");
              });
              e.currentTarget.classList.add("is-on");
              e.currentTarget.setAttribute("aria-pressed", "true");
            },
          },
          label
        );
      marks.append(h("p", {}, "Bản của bạn nghe có giống câu mẫu không?"), markBtn("same", "Giống"), markBtn("not-yet", "Chưa giống"));

      if (canRecord()) loadExisting();
      // Máy nhận dạng đoán từ theo ngữ cảnh, nên với một từ đứng riêng hay một cụm
      // rất ngắn nó hay báo sai. Nút "Cho máy nghe thử" chỉ hiện ở câu từ ba chữ trở lên.
      const longEnough = words(step.say.replace(/\[[^\]]*\]/g, "")).length >= 3;
      const machine = step.check === false || !longEnough || !canMachineListen() ? null : machineCheck(step);

      return h(
        "section",
        { class: "step step-speak" },
        h("h1", {}, step.prompt),
        step.tag && h("p", { class: "tag-row" }, priceTag(step.tag, true)),
        h("p", { class: "say-target", lang: "en" }, step.say),
        step.focus && h("p", { class: "say-focus" }, h("strong", {}, "Khi nghe lại bản thu: "), step.focus),
        h(
          "div",
          { class: "speak-actions" },
          step.ask && h("button", { class: "btn btn-secondary", type: "button", onclick: (e) => sound(step.ask)(e.currentTarget) }, icon("play"), "Nghe câu hỏi"),
          h("button", { class: "btn btn-secondary", type: "button", onclick: (e) => sound(step.model)(e.currentTarget) }, icon("play"), step.ask ? "Nghe câu trả lời mẫu" : "Nghe câu mẫu"),
          canRecord() ? recBtn : null,
          canRecord() ? mine : null
        ),
        canRecord() ? status : h("p", { class: "hint" }, "Trình duyệt này chưa cho thu âm. Bạn nói to theo câu mẫu vài lần rồi bấm Tiếp tục."),
        machine,
        marks
      );
    },

    // Đáp nhanh: người học nghe một câu hỏi rồi phải nói câu trả lời trong vài giây,
    // như trong một cuộc trò chuyện thật. Các câu hỏi ra theo thứ tự ngẫu nhiên,
    // nên người học phải nghe ra câu hỏi mới biết đáp gì. App thu âm trong lúc đếm
    // giờ; hết giờ thì hiện câu hỏi, câu trả lời mẫu và bản thu để người học tự so.
    // Câu nào chưa đáp kịp thì ra lại một lần ở cuối, và thẻ từ của nó lên đầu lịch ôn.
    quick(step) {
      const key = `${lesson.id}/${step.id}`;
      const seconds = step.seconds || 5;
      const box = h("div", { class: "quick-box" });
      const view = h(
        "section",
        { class: "step step-quick" },
        h("h1", {}, step.prompt || "Đáp nhanh"),
        ...(step.context || []).map((p) => h("p", {}, ...richText(p))),
        box
      );
      const alive = () => view.isConnected;
      const wait = (ms) => new Promise((r) => setTimeout(r, ms));
      let queue = [];
      let total = 0;
      let okCount = 0;
      let asked = 0;
      let clipUrl = null;
      let stopFn = null;

      function intro() {
        const last = store.get("quick", key);
        box.replaceChildren(
          h(
            "p",
            {},
            `Bạn sẽ nghe ${step.items.length} câu hỏi, theo thứ tự bất kỳ. Sau mỗi câu, bạn có ${seconds} giây để nói câu trả lời.`,
            canRecord() ? " App thu âm trong lúc ấy để bạn nghe lại; bản thu chỉ nằm trên máy bạn." : ""
          ),
          h("p", { class: "hint" }, "Đừng lo nói sai. Việc cần tập ở đây là đáp ngay, kể cả khi câu chưa tròn."),
          last ? h("p", { class: "hint" }, `Lần trước bạn đáp kịp ${last.ok} trên ${last.total} câu.`) : null,
          h("button", { class: "btn btn-primary btn-wide", type: "button", onclick: start }, last ? "Làm lại" : "Bắt đầu")
        );
      }

      async function start() {
        // Xin quyền dùng micro ngay ở đây, để lời hỏi của trình duyệt không chen
        // vào giữa câu hỏi đầu tiên và lúc đếm giờ.
        if (canRecord()) {
          try {
            const stopNow = await startRecording();
            await stopNow();
          } catch (_) {}
        }
        if (!alive()) return;
        queue = step.items.map((it) => ({ it, retry: false }));
        for (let i = queue.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          [queue[i], queue[j]] = [queue[j], queue[i]];
        }
        total = queue.length;
        okCount = 0;
        asked = 0;
        round();
      }

      async function round() {
        const { it, retry } = queue.shift();
        asked += 1;
        const label = retry ? "Nghe lại câu chưa kịp" : `Câu ${asked} trên ${total}`;
        const state = h("p", { class: "quick-state", role: "status" }, "Nghe câu hỏi…");
        const bar = h("div", { class: "quick-bar", hidden: true }, h("span", {}));
        box.replaceChildren(h("p", { class: "quick-count" }, label), state, bar);
        await wait(500);
        if (!alive()) return;
        await play(audioUrl(lesson.id, it.ask));
        if (!alive()) return;
        // Thu âm nếu được; không được thì người học vẫn nói to trong lúc đếm giờ.
        let recording = false;
        if (canRecord()) {
          try {
            stopFn = await startRecording();
            recording = true;
          } catch (_) {
            stopFn = null;
          }
        }
        if (!alive()) return cleanup();
        state.textContent = recording ? "Đến lượt bạn. Nói câu trả lời." : "Đến lượt bạn. Nói to câu trả lời.";
        state.classList.add("is-go");
        bar.hidden = false;
        bar.firstChild.style.animationDuration = `${seconds}s`;
        bar.firstChild.classList.add("is-running");
        await wait(seconds * 1000);
        let blob = null;
        if (stopFn) {
          blob = await stopFn();
          stopFn = null;
        }
        if (!alive()) return;
        reveal(it, retry, blob);
      }

      function cleanup() {
        if (stopFn) stopFn().catch(() => {});
        stopFn = null;
      }

      function reveal(it, retry, blob) {
        if (clipUrl) URL.revokeObjectURL(clipUrl);
        clipUrl = blob ? URL.createObjectURL(blob) : null;
        const done = (ok) => {
          if (ok) okCount += retry ? 0 : 1;
          else {
            wrong(it);
            if (!retry) queue.push({ it, retry: true });
          }
          if (queue.length) round();
          else summary();
        };
        box.replaceChildren(
          h("p", { class: "quick-count" }, "Hết giờ. Bạn so câu của mình với câu mẫu."),
          h(
            "div",
            { class: "quick-reveal" },
            h("p", { class: "quick-label" }, "Câu hỏi"),
            h("p", { class: "say-target", lang: "en" }, text(it.ask)),
            it.askVi ? h("p", { class: "hint" }, it.askVi) : null,
            h("p", { class: "quick-label" }, "Câu trả lời mẫu"),
            h("p", { class: "say-target", lang: "en" }, it.say)
          ),
          h(
            "div",
            { class: "speak-actions" },
            h("button", { class: "btn btn-secondary", type: "button", onclick: (e) => sound(it.ask)(e.currentTarget) }, icon("play"), "Nghe lại câu hỏi"),
            h("button", { class: "btn btn-secondary", type: "button", onclick: (e) => sound(it.model)(e.currentTarget) }, icon("play"), "Nghe câu trả lời mẫu"),
            !clipUrl ? null : h("button", { class: "btn btn-secondary", type: "button", onclick: (e) => play(clipUrl, e.currentTarget) }, icon("play"), "Nghe bản của bạn")
          ),
          h(
            "div",
            { class: "marks" },
            h("p", {}, "Bạn có đáp kịp và đúng ý không?"),
            h("button", { class: "btn-mark", type: "button", onclick: () => done(true) }, "Đáp kịp"),
            h("button", { class: "btn-mark", type: "button", onclick: () => done(false) }, "Chưa kịp")
          )
        );
      }

      function summary() {
        store.put("quick", key, { ok: okCount, total, at: Date.now() });
        if (okCount === total) chime();
        box.replaceChildren(
          h("p", { class: "quick-count" }, `Bạn đáp kịp ${okCount} trên ${total} câu ngay lần đầu.`),
          h(
            "p",
            {},
            okCount === total
              ? "Bạn đã đáp được ngay cả khi không biết trước câu hỏi. Ngoài đời cũng là việc này."
              : "Câu nào chưa kịp, thẻ từ của nó đã lên đầu lịch ôn. Bạn có thể làm lại ngay, hoặc đi tiếp."
          ),
          h("button", { class: "btn btn-outline btn-wide", type: "button", onclick: start }, "Làm lại")
        );
      }

      intro();
      return view;
    },

    write(step) {
      needCheck(() => check.click());
      const input = h("input", {
        class: "write-input",
        type: "text",
        lang: "en",
        autocomplete: "off",
        autocorrect: "off",
        autocapitalize: step.mode === "letters" ? "characters" : step.mode === "field" ? "words" : step.mode === "number" ? "off" : "sentences",
        inputmode: step.mode === "number" ? (/[:\/-]/.test(step.answer) ? "text" : "decimal") : null,
        spellcheck: "false",
        enterkeyhint: "done",
        "aria-label": step.label || (step.mode === "number" ? "Số bạn gõ" : "Câu bạn gõ"),
      });
      const feedback = h("div", { class: "feedback", role: "status" });
      const check = h("button", { class: "btn btn-secondary btn-wide", type: "button" }, "Kiểm tra");

      function run() {
        const typed = input.value.trim();
        if (!typed) {
          feedback.className = "feedback";
          feedback.replaceChildren(h("p", {}, "Bạn gõ câu vào ô trên rồi bấm Kiểm tra."));
          return;
        }
        if (VIETNAMESE_MARKS.test(typed)) {
          wrong(step);
          feedback.className = "feedback is-wrong";
          feedback.replaceChildren(
            h(
              "p",
              {},
              step.mode === "intro"
                ? "Câu bạn gõ có dấu tiếng Việt. Khi viết bằng tiếng Anh, tên của bạn cũng viết không dấu, như Nguyễn viết là Nguyen. Nếu bàn phím tự thêm dấu, bạn đổi sang bàn phím tiếng Anh rồi gõ lại."
                : "Câu bạn gõ có dấu tiếng Việt, có lẽ bàn phím đang ở chế độ tiếng Việt. Bạn đổi sang bàn phím tiếng Anh rồi gõ lại."
            )
          );
          return;
        }
        setReady(true);
        if (step.mode === "intro") {
          const ok = (step.pattern ? new RegExp(step.pattern) : /\b(my name is|i'?m|i am)\s+[a-z]/).test(normalize(typed));
          if (ok) {
            feedback.className = "feedback is-right";
            feedback.replaceChildren(h("p", {}, step.patternOk || "Đúng rồi. Câu của bạn đúng mẫu giới thiệu."));
            chime();
            pop(input);
          } else {
            wrong(step);
            feedback.className = "feedback is-wrong";
            feedback.replaceChildren(
              h("p", {}, step.patternHelp || "Câu giới thiệu cần có My name is hoặc I'm, rồi đến tên bạn. Ví dụ:"),
              h("p", { class: "write-answer", lang: "en" }, step.example)
            );
          }
          return;
        }
        const right = (msg = "Đúng rồi.") => {
          feedback.className = "feedback is-right";
          feedback.replaceChildren(h("p", {}, msg));
          chime();
          solve(step);
          pop(input);
        };
        if (step.mode === "letters") {
          // Đánh vần: chỉ so các chữ cái, gõ liền hay cách, hoa hay thường đều được.
          const only = (t) => t.toUpperCase().replace(/[^A-Z0-9]/g, "");
          if (only(typed) === only(step.answer)) return right();
          wrong(step);
          feedback.className = "feedback is-wrong";
          feedback.replaceChildren(
            h("p", {}, "Chưa đúng. Các chữ đúng là:"),
            h("p", { class: "write-answer", lang: "en" }, step.answer),
            h("p", {}, "Bạn nghe lại rồi gõ thêm lần nữa nếu muốn.")
          );
          return;
        }
        if (step.mode === "number") {
          // Một con số hay một giá tiền gõ bằng chữ số: 12.50, $12.50 và 12,50 đều được.
          // Giờ như 7:30 và số điện thoại như 713-555-0142 thì chỉ so các chữ số, nên 7:30, 7.30 và 730 đều được.
          // Ngày tháng như 05/03/1990: so từng phần, nên 5/3/1990 cũng được.
          const num = (t) =>
            step.answer.includes("/") ? (t.match(/\d+/g) || []).map(Number).join("/") : /[:-]/.test(step.answer) ? t.replace(/\D/g, "").replace(/^0+/, "") : Number.parseFloat(t.replace(",", ".").replace(/[^0-9.]/g, ""));
          if (num(typed) === num(step.answer)) return right();
          wrong(step);
          feedback.className = "feedback is-wrong";
          feedback.replaceChildren(
            h("p", {}, "Chưa đúng. Số đúng là:"),
            h("p", { class: "write-answer", lang: "en" }, step.answer),
            h("p", {}, "Bạn nghe lại rồi gõ thêm lần nữa nếu muốn.")
          );
          return;
        }
        if (step.mode === "field") {
          // Ô trên mẫu đơn. Có đáp án thì so đáp án; không có thì người học ghi thông tin của mình.
          if (!step.answer) return right(step.done || "Đã điền.");
          if (normalize(typed) === normalize(step.answer)) return right();
          wrong(step);
          feedback.className = "feedback is-wrong";
          feedback.replaceChildren(h("p", {}, step.hint || "Chưa đúng. Ô này cần ghi:"), h("p", { class: "write-answer", lang: "en" }, step.answer));
          return;
        }
        // Một chữ của câu đúng có thể thành hai chữ sau khi bỏ dấu (như $12.50),
        // nên nhớ mỗi chữ đã bỏ dấu thuộc về chữ nào của câu đúng.
        const answerTokens = step.answer.split(/\s+/);
        const owner = [];
        const expected = answerTokens.flatMap((w, i) => words(w).map((x) => (owner.push(i), x)));
        const got = words(typed);
        const missedFlat = missedWords(expected, got);
        const missed = new Set([...missedFlat].map((k) => owner[k]));
        if (missed.size === 0 && got.length === expected.length) {
          feedback.className = "feedback is-right";
          feedback.replaceChildren(h("p", {}, "Đúng rồi."));
          chime();
          solve(step);
          pop(input);
          return;
        }
        wrong(step);
        feedback.className = "feedback is-wrong";
        const shown = answerTokens.map((w, i) =>
          h("span", { class: missed.has(i) ? "diff-miss" : null }, w)
        );
        feedback.replaceChildren(
          h("p", {}, "Chưa đúng hết. Câu đúng ở dưới, những chữ bạn gõ sai hoặc thiếu được gạch chân. Bạn nghe lại rồi gõ thêm lần nữa nếu muốn."),
          h("p", { class: "write-answer", lang: "en" }, ...shown.flatMap((el, i) => (i ? [" ", el] : [el])))
        );
      }

      check.addEventListener("click", run);
      input.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
          e.preventDefault();
          run();
        }
      });

      return h(
        "section",
        { class: "step step-write" },
        h("h1", {}, step.prompt),
        step.audio &&
          h(
            "button",
            { class: "btn-listen btn-listen-big", type: "button", onclick: (e) => sound(step.vary ? varied(step.audio) : step.audio)(e.currentTarget) },
            icon("play"),
            h("span", {}, "Nghe")
          ),
        step.tag && h("p", { class: "tag-row" }, priceTag(step.tag, true)),
        step.mode === "intro" && h("p", { class: "hint" }, "Ví dụ: ", h("span", { lang: "en" }, step.example)),
        step.note && h("p", { class: "hint" }, step.note),
        step.mode === "field" ? h("label", { class: "form-field" }, h("span", { class: "form-label", lang: "en" }, step.label), input) : input,
        check,
        feedback
      );
    },

    // Nghe lại một đoạn rồi điền chữ còn trống. Chỗ trống ghi trong lời thoại là
    // [[1:chữ]] (có ở cả hai mức) hoặc [[2:chữ]] (chỉ có ở mức 2).
    cloze(step) {
      needCheck(() => check.click());
      const key = `${lesson.id}/${step.id || "cloze"}`;
      let level = store.get("settings", "cloze-level")?.level || 1;
      const body = h("div", { class: "cloze" });
      const feedback = h("div", { class: "feedback", role: "status" });
      const check = h("button", { class: "btn btn-secondary btn-wide", type: "button" }, "Kiểm tra");
      let inputs = [];
      const levelBtns = [1, 2].map((n) =>
        h("button", { class: "btn-mark", type: "button", onclick: () => { level = n; store.put("settings", "cloze-level", { level: n }); draw(); } },
          n === 1 ? "Mức 1: ít chỗ trống" : "Mức 2: nhiều chỗ trống")
      );
      function draw() {
        levelBtns.forEach((b, i) => {
          b.classList.toggle("is-on", i + 1 === level);
          b.setAttribute("aria-pressed", String(i + 1 === level));
        });
        inputs = [];
        feedback.className = "feedback";
        feedback.replaceChildren();
        needCheck(() => check.click());
        body.replaceChildren(
          ...step.lines.map((line) => {
            const who = lesson.speakers[line.speaker]?.name ?? "";
            const parts = [];
            let last = 0;
            for (const m of line.text.matchAll(/\[\[(\d):([^\]]+)\]\]/g)) {
              parts.push(line.text.slice(last, m.index));
              const [, lv, word] = m;
              if (Number(lv) <= level) {
                const input = h("input", {
                  class: "cloze-input", type: "text", lang: "en", autocomplete: "off", autocorrect: "off",
                  autocapitalize: "off", spellcheck: "false", "data-answer": word, "aria-label": "Chữ còn trống",
                  size: String(Math.max(3, word.length + 1)),
                });
                inputs.push(input);
                parts.push(input);
              } else parts.push(word);
              last = m.index + m[0].length;
            }
            parts.push(line.text.slice(last));
            return h("p", { class: "cloze-line" }, who && h("span", { class: "who" }, who), h("span", { lang: "en" }, ...parts));
          })
        );
      }
      check.addEventListener("click", () => {
        let wrongCount = 0;
        inputs.forEach((input) => {
          const ok = normalize(input.value) === normalize(input.dataset.answer);
          input.classList.toggle("is-right", ok);
          input.classList.toggle("is-wrong", !ok);
          if (!ok) wrongCount += 1;
        });
        setReady(true);
        store.put("cloze", key, { level, wrong: wrongCount, total: inputs.length });
        if (!wrongCount) {
          feedback.className = "feedback is-right";
          feedback.replaceChildren(h("p", {}, "Đúng hết rồi."));
          chime();
          solve(step);
          pop(body);
        } else {
          wrong(step);
          feedback.className = "feedback is-wrong";
          feedback.replaceChildren(
            h("p", {}, `Còn ${wrongCount} chỗ chưa đúng, được tô đỏ. Chữ đúng là:`),
            h("p", { class: "write-answer", lang: "en" }, inputs.filter((i) => i.classList.contains("is-wrong")).map((i) => i.dataset.answer).join(", ")),
            h("p", {}, "Bạn nghe lại rồi sửa nếu muốn, hoặc bấm Tiếp tục.")
          );
        }
      });
      draw();
      const playAll = async (button) => {
        for (const line of step.lines) {
          const ended = await play(audioUrl(lesson.id, line.audio), button);
          if (!ended) break;
          button.classList.add("is-playing");
          await new Promise((r) => setTimeout(r, 450));
        }
        button.classList.remove("is-playing");
      };
      return h(
        "section",
        { class: "step step-cloze" },
        h("h1", {}, step.prompt),
        h("div", { class: "cloze-levels" }, ...levelBtns),
        h("button", { class: "btn btn-secondary btn-playall", type: "button", onclick: (e) => playAll(e.currentTarget) }, icon("play"), "Nghe cả đoạn"),
        body,
        check,
        feedback
      );
    },

    // Tự đánh giá: người học đánh dấu những việc đã làm được. Lưu trên máy.
    checklist(step) {
      const key = `${lesson.id}/${step.id || "check"}`;
      const saved = store.get("selfcheck", key)?.done || [];
      const items = step.items.map((text, i) => {
        const box = h("input", { type: "checkbox", id: `chk-${i}` });
        box.checked = saved.includes(i);
        box.addEventListener("change", () => {
          const done = items.map((it, k) => (it.box.checked ? k : -1)).filter((k) => k >= 0);
          store.put("selfcheck", key, { done, total: step.items.length });
        });
        return { box, node: h("li", { class: "check-item" }, box, h("label", { for: `chk-${i}` }, text)) };
      });
      return h(
        "section",
        { class: "step step-checklist" },
        h("h1", {}, step.prompt),
        step.note && h("p", { class: "hint" }, step.note),
        h("ul", { class: "check-list" }, ...items.map((it) => it.node))
      );
    },

    // Kết quả bài kiểm tra: đếm những câu đứng trước bước này mà người học làm
    // đúng ngay lần đầu, chia theo từng phần của bài. Câu bỏ qua tính là chưa đúng.
    result(step) {
      const SCORED = { choose: 1, order: 1, cloze: 1 };
      const scored = steps
        .map((s, k) => ({ ...s, k }))
        .filter(({ step: st, k }) => k < index && (SCORED[st.type] || (st.type === "write" && st.mode !== "intro")));
      const ok = ({ k }) => test.solved.has(k) && !test.missed.has(k);
      const right = scored.filter(ok).length;
      const total = scored.length;
      const groups = lesson.parts
        .map((part, partIndex) => {
          const mine = scored.filter((s) => s.partIndex === partIndex);
          return mine.length ? { title: part.title, right: mine.filter(ok).length, total: mine.length } : null;
        })
        .filter(Boolean);
      const band = (step.bands || []).find((b) => total && right / total >= b.min);
      store.put("test", lesson.id, { solved: [...test.solved], missed: [...test.missed], right, total });
      return h(
        "section",
        { class: "step step-result" },
        h("h1", {}, step.prompt),
        h("p", { class: "result-score" }, `${right} / ${total}`),
        h("p", { class: "hint" }, "Số câu bạn làm đúng ngay lần đầu. Câu bỏ qua tính là chưa đúng."),
        groups.length > 1 &&
          h("ul", { class: "result-parts" }, ...groups.map((g) => h("li", {}, h("span", {}, g.title), h("strong", {}, `${g.right} / ${g.total}`)))),
        ...(band?.body || []).map((p) => h("p", {}, ...richText(p))),
        ...(step.body || []).map((p) => h("p", {}, ...richText(p)))
      );
    },

    // Mục tiêu cho tuần sau. Lưu trên máy; bài ôn của tuần sau hiện lại.
    goal(step) {
      const key = step.key || lesson.id;
      const area = h("textarea", { id: "goal", rows: "3", placeholder: step.placeholder || "" });
      area.value = store.get("goals", key)?.text || "";
      let timer;
      area.addEventListener("input", () => {
        clearTimeout(timer);
        timer = setTimeout(() => store.put("goals", key, { text: area.value, week: step.week }), 300);
      });
      const before = step.showGoal && store.get("goals", step.showGoal)?.text;
      return h(
        "section",
        { class: "step step-goal" },
        before && h("div", { class: "goal-before" }, h("p", { class: "hint" }, "Mục tiêu bạn đặt tuần trước:"), h("p", {}, before)),
        h("h1", {}, step.prompt),
        ...(step.body || []).map((p) => h("p", {}, ...richText(p))),
        h("label", { for: "goal", class: "field-label" }, step.label || "Mục tiêu của bạn"),
        area,
        h("p", { class: "hint" }, "Mục tiêu tự lưu trên máy này.")
      );
    },

    // Nghe lại bản thu đầu tiên của một câu, cạnh bản thu gần nhất.
    compare(step) {
      const status = h("p", { class: "hint", role: "status" });
      const btn = (clipKey, label) => {
        const b = h("button", { class: "btn btn-secondary", type: "button", disabled: true }, icon("play"), label);
        getClip(clipKey)
          .then((clip) => {
            if (!clip) return;
            const url = URL.createObjectURL(clip.blob);
            b.disabled = false;
            b.onclick = (e) => play(url, e.currentTarget);
          })
          .catch(() => {});
        return b;
      };
      const first = btn(`${step.first}:first`, step.firstLabel || "Bản thu đầu tiên");
      const latest = btn(`${step.latest}:latest`, step.latestLabel || "Bản thu hôm nay");
      setTimeout(() => {
        if (first.disabled && latest.disabled) status.textContent = "Máy này chưa có bản thu nào của câu này, nên chưa có gì để so. Bạn bấm Tiếp tục.";
        else if (first.disabled) status.textContent = "Máy này chưa có bản thu ở bài trước, nên chỉ nghe được bản hôm nay.";
      }, 600);
      return h(
        "section",
        { class: "step step-compare" },
        h("h1", {}, step.prompt),
        ...(step.body || []).map((p) => h("p", {}, ...richText(p))),
        h("div", { class: "speak-actions" }, first, latest),
        status
      );
    },
  };

  // Màn hình giới thiệu, hiện khi người học mở bài từ đầu: sau bài làm được gì,
  // và bài có những gì.
  // Hiện khi người học chưa từng mở bài này, hoặc mở lại một bài đã học xong.
  let onIntro = !saved || Boolean(saved.done);
  function showIntro() {
    const dialogues = steps.filter(({ step }) => step.type === "listen" && step.pass === 1).length;
    const cards = (lesson.cards || []).length;
    const contents = [
      lesson.listenNote || (dialogues && `${dialogues} đoạn hội thoại ngắn, mỗi đoạn nghe ba lượt`),
      cards && `${cards} từ và cụm từ, được đưa vào phần ôn sau khi học xong`,
      `${lesson.parts.length} phần: ${lesson.parts.map((p) => p.title).join(", ")}`,
    ].filter(Boolean);
    drawParts();
    prevBtn.hidden = true;
    nextBtn.textContent = "Bắt đầu học";
    setReady(true);
    main.replaceChildren(
      h(
        "section",
        { class: "step intro" },
        h("h1", {}, lesson.title),
        lesson.canDo && h("h2", {}, "Sau bài này, bạn"),
        lesson.canDo && h("ul", { class: "intro-list" }, ...lesson.canDo.map((c) => h("li", {}, c))),
        h("h2", {}, "Bài có"),
        h("ul", { class: "intro-list" }, ...contents.map((c) => h("li", {}, c))),
        h("p", { class: "hint" }, "Bạn dừng được ở bất cứ bước nào, và lần sau mở app, bài sẽ tiếp tục từ chỗ đó.")
      )
    );
  }

  prefetchAll();
  if (onIntro) showIntro();
  else show();
}

// ---- Cho máy nghe thử ----

const LISTEN_ERRORS = {
  "no-speech": "Máy không nghe thấy gì. Bạn bấm Cho máy nghe thử rồi nói câu mẫu ngay.",
  "not-allowed": "Máy chưa được phép dùng micro. Bạn cho phép app dùng micro trong cài đặt trình duyệt rồi thử lại.",
  "service-not-allowed": "Trình duyệt này không cho dùng nhận dạng giọng nói.",
  network: "Không kết nối được dịch vụ nhận dạng giọng nói. Bạn kiểm tra mạng rồi thử lại.",
  "language-not-supported": "Điện thoại này chưa nhận dạng được tiếng Anh.",
};

const LIMIT_NOTE =
  "Máy đôi khi nghe sai cả người bản ngữ, nhất là khi phòng ồn hay câu quá ngắn. Từ máy không nghe ra có thể do bạn đọc chưa rõ, cũng có thể do máy nghe sai; bạn nghe lại câu mẫu rồi thử lần nữa.";

function machineCheck(step) {
  // Tách câu mẫu thành từng chữ; phần trong ngoặc vuông như [tên bạn] không đem so.
  const tokens = step.say.match(/\[[^\]]*\][.,!?]?|\S+/g) || [];
  // Mỗi chữ đem so nhớ nó thuộc chữ nào của câu mẫu: "$12.50" là một chữ trên
  // màn hình nhưng là hai chữ khi so.
  const compared = tokens.flatMap((t, i) => (t.startsWith("[") ? [] : words(t).map((norm) => ({ i, norm }))));

  const box = h("div", { class: "machine" });
  const button = h("button", { class: "btn btn-outline btn-wide", type: "button" }, icon("mic"), "Nói lại cho máy nghe");
  const panel = h("div", { class: "machine-panel", role: "status" });
  box.append(
    h("p", { class: "machine-title" }, "Cho máy nghe thử"),
    h("p", { class: "hint" }, "Máy không nghe bản thu ở trên. Muốn biết máy nghe ra những từ nào, bạn bấm nút dưới đây rồi nói lại câu mẫu một lần nữa."),
    button,
    panel
  );

  function bestMatch(alternatives) {
    let best = null;
    for (const alt of alternatives) {
      const missed = missedWords(compared.map((t) => t.norm), words(alt));
      if (!best || missed.size < best.missed.size) best = { alt, missed };
    }
    return best;
  }

  async function run(mode) {
    button.disabled = true;
    button.classList.add("is-listening");
    button.replaceChildren(icon("mic"), "Máy đang nghe. Bạn nói câu mẫu ngay bây giờ");
    panel.replaceChildren();
    try {
      const alts = await listenOnce(mode);
      if (!alts.length) throw "no-speech";
      const { alt, missed } = bestMatch(alts);
      // Một chữ của câu mẫu chỉ được tô khi máy nghe ra mọi phần của nó.
      const lost = new Set(compared.filter((_, k) => missed.has(k)).map((t) => t.i));
      const heardIdx = new Set(compared.map((t) => t.i).filter((i) => !lost.has(i)));
      const line = tokens.map((t, i) =>
        h("span", { class: t.startsWith("[") ? "machine-skip" : heardIdx.has(i) ? "machine-heard" : null }, t)
      );
      panel.replaceChildren(
        h("p", { class: "machine-label" }, "Máy nghe ra:"),
        h("p", { class: "machine-transcript", lang: "en" }, alt || "(không rõ)"),
        h("p", { class: "machine-label" }, "Những từ trong câu mẫu được tô màu là những từ máy nghe ra:"),
        h("p", { class: "machine-target", lang: "en" }, ...line.flatMap((el, i) => (i ? [" ", el] : [el]))),
        missed.size ? h("p", { class: "hint" }, LIMIT_NOTE) : null
      );
    } catch (err) {
      panel.replaceChildren(h("p", { class: "hint" }, LISTEN_ERRORS[err] || "Máy chưa nghe được lần này. Bạn thử lại."));
    } finally {
      button.disabled = false;
      button.classList.remove("is-listening");
      button.replaceChildren(icon("mic"), "Nói lại cho máy nghe lần nữa");
    }
  }

  button.addEventListener("click", async () => {
    const mode = await listenMode();
    if (hasConsent(mode)) return run(mode);
    const agree = h("button", { class: "btn btn-primary", type: "button" }, mode === "local" ? "Bắt đầu" : "Đồng ý");
    const cancel = h("button", { class: "btn btn-quiet", type: "button" }, "Thôi");
    agree.addEventListener("click", () => {
      saveConsent(mode);
      run(mode);
    });
    cancel.addEventListener("click", () => panel.replaceChildren());
    panel.replaceChildren(
      h("p", {}, "Sau khi bạn đồng ý, máy bắt đầu nghe ngay, và bạn nói lại câu mẫu một lần. Máy đổi câu bạn nói thành chữ, rồi tô những từ khớp với câu mẫu. Đây chỉ là gợi ý, không phải điểm, và không được lưu lại."),
      h("p", {}, LIMIT_NOTE),
      mode === "cloud"
        ? h("p", {}, "Để đổi câu bạn nói thành chữ, app gửi câu ấy tới dịch vụ nhận dạng giọng nói của trình duyệt, của Google hoặc Apple. Nếu bạn đồng ý, bấm Đồng ý; nếu không, bạn vẫn học bình thường bằng cách so với câu mẫu.")
        : h("p", {}, "Điện thoại này nhận dạng được giọng nói ngay trên máy, nên câu bạn nói không bị gửi đi đâu."),
      h("div", { class: "machine-actions" }, agree, cancel)
    );
  });

  return box;
}

// ---- So câu gõ với câu đúng ----

const VIETNAMESE_MARKS = /[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]/i;

// Bỏ qua chữ hoa, dấu câu và khoảng trắng thừa.
function normalize(text) {
  return text
    .toLowerCase()
    .replace(/[‘’ʼ]/g, "'")
    .replace(/[^a-z0-9'\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function words(text) {
  return normalize(text).split(" ").filter(Boolean);
}

// Vị trí những chữ của câu đúng không có trong câu gõ, theo dãy con chung dài nhất,
// để một chữ thiếu không làm cả phần sau bị tính sai.
function missedWords(expected, got) {
  const n = expected.length, m = got.length;
  const L = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--)
    for (let j = m - 1; j >= 0; j--)
      L[i][j] = expected[i] === got[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const missed = new Set();
  let i = 0, j = 0;
  while (i < n) {
    if (j < m && expected[i] === got[j]) { i++; j++; }
    else if (j < m && L[i][j + 1] >= L[i + 1][j]) j++;
    else { missed.add(i); i++; }
  }
  return missed;
}
