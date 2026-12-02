// Phát âm thanh mẫu. Chỉ một tệp phát tại một thời điểm.

const player = new Audio();
player.preload = "auto";
let current = null; // { button, resolve }
let slow = false;

try {
  slow = localStorage.getItem("enforfa:slow") === "1";
} catch (_) {}

// ended = true khi tệp phát hết; false khi bị dừng hoặc bị tệp khác chen vào.
function clear(ended = false) {
  if (current) {
    current.button?.classList.remove("is-playing");
    current.resolve?.(ended);
    current = null;
  }
}

// Tăng lên mỗi khi play() hay stop() được gọi. Một chuỗi phát (playSequence)
// so số này để biết đã có lệnh dừng hay một tiếng khác chen vào, kể cả trong
// lúc nghỉ giữa hai câu, khi không có tệp nào đang phát.
let generation = 0;

// Khi chuyển sang tệp khác, sự kiện pause của tệp cũ đến muộn; bỏ qua nó.
let switching = false;

player.addEventListener("ended", () => clear(true));
player.addEventListener("pause", () => {
  // Khi tệp phát hết, trình duyệt báo "pause" trước rồi mới báo "ended".
  // Bỏ qua lần "pause" ấy để không nhầm là người học bấm dừng.
  if (player.ended) return;
  if (switching) {
    switching = false;
    return;
  }
  clear(false);
});
player.addEventListener("error", () => clear(false));

export function audioUrl(lessonId, audioId) {
  return `audio/${lessonId}/${audioId}.mp3`;
}

/** Phát một tệp. Promise trả về true nếu phát hết, false nếu bị dừng giữa chừng. */
export function play(url, button) {
  generation += 1;
  if (current && current.url === url && !player.paused) {
    player.pause();
    return Promise.resolve(false);
  }
  if (!player.paused) {
    switching = true;
    player.pause();
  }
  clear(false);
  return new Promise((resolve) => {
    const mine = { url, button, resolve };
    current = mine;
    button?.classList.add("is-playing");
    player.src = url;
    player.preservesPitch = true;
    player.playbackRate = slow ? 0.75 : 1;
    // Lời gọi play() của một tệp bị tệp khác chen vào sẽ báo lỗi muộn; khi ấy
    // không được xóa trạng thái của tệp đang phát.
    player.play().catch(() => {
      if (current === mine) clear();
    });
  });
}

export function stop() {
  generation += 1;
  // Sự kiện pause đến muộn hơn lời gọi này; nếu ngay sau đó một tệp khác được
  // phát thì sự kiện ấy không được tính cho tệp mới.
  if (!player.paused) {
    switching = true;
    player.pause();
  }
  clear(false);
}

/**
 * Phát lần lượt nhiều tệp, nghỉ gapMs giữa hai tệp. Cả chuỗi dừng khi một tệp
 * bị dừng giữa chừng, khi stop() được gọi hay khi một tiếng khác được phát,
 * kể cả lúc đang nghỉ giữa hai câu. Trước đây vòng lặp nằm ở từng kiểu bước và
 * không biết có lệnh dừng trong lúc nghỉ, nên bấm Tiếp tục đúng lúc ấy thì câu
 * sau vẫn phát sang bước mới. Promise trả về true nếu phát hết cả chuỗi.
 */
export async function playSequence(urls, button, gapMs = 450) {
  let done = true;
  for (let i = 0; i < urls.length; i++) {
    const playing = play(urls[i], button);
    const mine = generation;
    const ended = await playing;
    if (!ended || generation !== mine) {
      done = false;
      break;
    }
    if (i < urls.length - 1) {
      button?.classList.add("is-playing");
      await new Promise((r) => setTimeout(r, gapMs));
      if (generation !== mine) {
        done = false;
        break;
      }
    }
  }
  // Nút có thể đã được một chuỗi mới dùng lại; khi ấy giữ nguyên trạng thái của nó.
  if (current?.button !== button) button?.classList.remove("is-playing");
  return done;
}

export function isSlow() {
  return slow;
}

export function setSlow(value) {
  slow = value;
  try {
    localStorage.setItem("enforfa:slow", value ? "1" : "0");
  } catch (_) {}
}
