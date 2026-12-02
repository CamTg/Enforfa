// Service worker của Enforfa: cho app chạy được khi không có mạng.
//
// - Mã, giao diện và nội dung bài: lấy từ mạng trước để luôn có bản mới nhất;
//   khi không có mạng thì dùng bản đã lưu.
// - Âm thanh và phông chữ: dùng bản đã lưu nếu có, vì chúng không đổi.
//
// Mỗi lần đổi danh sách tệp dưới đây, tăng số phiên bản để máy người học
// xóa bộ nhớ cũ.

const VERSION = "enforfa-v19";
const SHELL = [
  "./",
  "index.html",
  "css/app.css",
  "content/course.json",
  "content/ipa/ipa.json",
  "manifest.webmanifest",
  "icon.svg",
  "icons/icon-192.png",
  "icons/apple-touch-icon.png",
  "js/account.js",
  "js/audio.js",
  "js/config.js",
  "js/fun.js",
  "js/lesson.js",
  "js/machine-listen.js",
  "js/main.js",
  "js/map.js",
  "js/recorder.js",
  "js/srs.js",
  "js/store.js",
  "js/timing.js",
  "js/ui.js"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(VERSION).then((cache) => Promise.all(SHELL.map((url) => cache.add(url).catch(() => {}))))
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k))))
  );
  self.clients.claim();
});

// Trình phát âm thanh của trình duyệt (nhất là Safari) xin tệp theo từng khúc
// bằng tiêu đề Range và chờ câu trả lời 206. Bộ nhớ chỉ giữ được tệp nguyên
// vẹn, nên khi có Range, cắt đúng khúc được xin từ bản đã lưu.
async function sliceForRange(request, full) {
  const header = request.headers.get("range");
  const m = header && /^bytes=(\d*)-(\d*)$/.exec(header.trim());
  if (!m || (!m[1] && !m[2])) return full;
  const buf = await full.arrayBuffer();
  const size = buf.byteLength;
  let start;
  let end;
  if (!m[1]) {
    // "bytes=-N": N byte cuối.
    start = Math.max(0, size - Number(m[2]));
    end = size - 1;
  } else {
    start = Number(m[1]);
    end = m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
  }
  if (start >= size || start > end) {
    return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${size}` } });
  }
  const headers = new Headers(full.headers);
  headers.set("Content-Range", `bytes ${start}-${end}/${size}`);
  headers.set("Content-Length", String(end - start + 1));
  headers.set("Accept-Ranges", "bytes");
  return new Response(buf.slice(start, end + 1), { status: 206, statusText: "Partial Content", headers });
}

async function cacheFirst(request) {
  const cached = await caches.match(request);
  if (cached) return sliceForRange(request, cached);
  if (request.headers.has("range")) {
    // Chưa có trong bộ nhớ: tải cả tệp về lưu, rồi trả đúng khúc được xin.
    // Không lưu được câu trả lời 206 của máy chủ, vì đó chỉ là một khúc.
    const whole = await fetch(request.url);
    if (whole.status === 200) {
      const cache = await caches.open(VERSION);
      await cache.put(request.url, whole.clone());
      return sliceForRange(request, whole);
    }
    return fetch(request);
  }
  const response = await fetch(request);
  if (response.status === 200 || response.type === "opaque") {
    const cache = await caches.open(VERSION);
    cache.put(request, response.clone()).catch(() => {});
  }
  return response;
}

async function networkFirst(request) {
  try {
    // Bỏ qua bộ nhớ đệm của trình duyệt để người học có ngay bản mới khi có mạng.
    const response = await fetch(request, { cache: "no-cache" });
    if (response.ok) {
      const cache = await caches.open(VERSION);
      cache.put(request, response.clone());
    }
    return response;
  } catch (err) {
    const cached = await caches.match(request, { ignoreSearch: true });
    if (cached) return cached;
    if (request.mode === "navigate") {
      const shell = await caches.match("index.html");
      if (shell) return shell;
    }
    throw err;
  }
}

self.addEventListener("fetch", (event) => {
  const { request } = event;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  const isFont = url.hostname === "fonts.googleapis.com" || url.hostname === "fonts.gstatic.com";
  if (url.origin !== self.location.origin && !isFont) return;
  if (isFont || url.pathname.endsWith(".mp3") || url.pathname.endsWith(".png")) {
    event.respondWith(cacheFirst(request));
  } else {
    event.respondWith(networkFirst(request));
  }
});
