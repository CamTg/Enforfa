// Tài khoản và đồng bộ tiến trình qua Supabase.
//
// App vẫn lưu trên máy trước (store.js) và chạy được khi không có mạng. Khi
// người học đã đăng nhập và có mạng, mô-đun này tải bản ghi mới từ máy chủ về
// gộp, rồi gửi những bản ghi còn chờ lên. Mô-đun gọi thẳng hai dịch vụ của
// Supabase bằng fetch (Auth ở /auth/v1, bảng records ở /rest/v1), không dùng
// thư viện ngoài, để app không phụ thuộc thêm tệp nào khi chạy không có mạng.

import { store } from "./store.js";
import { SUPABASE_URL, SUPABASE_KEY } from "./config.js";

const SESSION_KEY = "enforfa:session";
const BASE = (SUPABASE_URL || "").replace(/\/+$/, "");

// Những thứ chỉ nằm trên máy: số liệu học thử (trang Của bạn đã hứa như vậy)
// và trạng thái tạm của một bài kiểm tra đang làm dở.
const LOCAL_ONLY = new Set(["timing"]);

const PAGE = 500;
const listeners = new Set();
let session = readSession();
let status = { state: "idle", at: null, error: null };
let running = null;
let again = false;
let timer = null;
let applying = false;

export const accountEnabled = Boolean(BASE && SUPABASE_KEY);

function readSession() {
  try {
    return JSON.parse(localStorage.getItem(SESSION_KEY) || "null");
  } catch (_) {
    return null;
  }
}

function writeSession(next) {
  session = next;
  try {
    if (next) localStorage.setItem(SESSION_KEY, JSON.stringify(next));
    else localStorage.removeItem(SESSION_KEY);
  } catch (_) {
    /* không lưu được thì phiên chỉ sống tới khi đóng trang */
  }
}

function setStatus(next) {
  status = { ...status, ...next };
  listeners.forEach((fn) => fn());
}

class ApiError extends Error {
  constructor(message, httpStatus, code) {
    super(message);
    this.status = httpStatus;
    this.code = code;
  }
}

async function call(path, { method = "GET", body, token, headers = {} } = {}) {
  let response;
  try {
    response = await fetch(BASE + path, {
      method,
      headers: {
        apikey: SUPABASE_KEY,
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
        ...(body !== undefined ? { "Content-Type": "application/json" } : {}),
        ...headers,
      },
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
  } catch (_) {
    throw new ApiError("network", 0, "network");
  }
  const text = await response.text();
  let data = null;
  try {
    data = text ? JSON.parse(text) : null;
  } catch (_) {
    data = null;
  }
  if (!response.ok) {
    throw new ApiError(data?.msg || data?.message || data?.error_description || data?.error || `HTTP ${response.status}`, response.status, data?.error_code || data?.code || data?.error);
  }
  return data;
}

/** Đổi lỗi của máy chủ thành một câu người học đọc được. */
export function explain(err) {
  const code = String(err?.code || "");
  const msg = String(err?.message || "").toLowerCase();
  if (code === "network") return "Không kết nối được máy chủ. Bạn kiểm tra mạng rồi thử lại.";
  if (code === "invalid_credentials" || msg.includes("invalid login")) return "Email hoặc mật khẩu chưa đúng.";
  if (code === "user_already_exists" || msg.includes("already registered")) return "Email này đã có tài khoản. Bạn bấm Đăng nhập.";
  if (code === "weak_password" || msg.includes("password should")) return "Mật khẩu cần ít nhất 8 ký tự.";
  if (code === "email_address_invalid" || code === "validation_failed" || msg.includes("invalid format") || msg.includes("valid email")) return "Địa chỉ email chưa đúng dạng.";
  if (code === "email_not_confirmed") return "Tài khoản này chưa được xác nhận. Bạn nhờ người phụ trách lớp kiểm tra giúp.";
  if (code === "signup_disabled") return "App đang tạm ngừng nhận tài khoản mới.";
  if (code === "same_password") return "Mật khẩu mới trùng với mật khẩu cũ.";
  if (err?.status === 429) return "Bạn thử quá nhiều lần. Bạn chờ vài phút rồi thử lại.";
  return "Chưa làm được. Bạn thử lại sau ít phút.";
}

function adopt(data) {
  if (!data?.access_token || !data?.user) return false;
  writeSession({
    access: data.access_token,
    refresh: data.refresh_token,
    expiresAt: Date.now() + (data.expires_in || 3600) * 1000,
    user: { id: data.user.id, email: data.user.email },
  });
  return true;
}

/** Khi máy này đang giữ dữ liệu của một tài khoản khác thì bỏ dữ liệu ấy đi trước. */
function claimDevice() {
  const owner = store.sync.owner;
  if (owner && owner !== session.user.id) store.reset();
  if (store.sync.owner !== session.user.id) store.setSync({ owner: session.user.id, cursor: null });
}

async function token() {
  if (!session) return null;
  if (session.expiresAt - Date.now() > 60000) return session.access;
  try {
    const data = await call("/auth/v1/token?grant_type=refresh_token", { method: "POST", body: { refresh_token: session.refresh } });
    adopt(data);
    return session.access;
  } catch (err) {
    // Máy chủ từ chối hẳn (phiên đã bị thu hồi): coi như đã đăng xuất, dữ liệu trên máy giữ nguyên.
    if (err.status === 400 || err.status === 401 || err.status === 403) {
      writeSession(null);
      setStatus({ state: "idle", error: "expired" });
    }
    throw err;
  }
}

function toRow({ collection, record }) {
  const { id, updatedAt, syncedAt, deleted, ...data } = record;
  return { collection, id: String(id), data, updated_at: updatedAt || 0, deleted: Boolean(deleted) };
}

function fromRow(row) {
  return { collection: row.collection, record: { ...(row.data || {}), id: row.id, updatedAt: Number(row.updated_at) || 0, deleted: Boolean(row.deleted) } };
}

async function pull(access) {
  // Lấy những dòng máy chủ ghi nhận từ mốc lần trước trở đi, theo từng trang.
  // Dùng gte (lấy lại cả dòng ở đúng mốc) vì nhiều dòng gửi chung một lượt có
  // cùng thời điểm; gộp lại một dòng đã có thì không đổi gì.
  const since = store.sync.cursor || null;
  const filter = since ? `&server_at=gte.${encodeURIComponent(since)}` : "";
  let cursor = since;
  for (let offset = 0; ; offset += PAGE) {
    const rows = await call(`/rest/v1/records?select=collection,id,data,updated_at,deleted,server_at&order=server_at.asc,collection.asc,id.asc&limit=${PAGE}&offset=${offset}${filter}`, { token: access });
    if (!Array.isArray(rows) || rows.length === 0) break;
    applying = true;
    try {
      store.mergeMany(rows.map(fromRow));
    } finally {
      applying = false;
    }
    cursor = rows[rows.length - 1].server_at;
    if (rows.length < PAGE) break;
  }
  if (cursor !== since) {
    applying = true;
    try {
      store.setSync({ cursor });
    } finally {
      applying = false;
    }
  }
}

async function push(access) {
  const pending = store.pending().filter((p) => !LOCAL_ONLY.has(p.collection));
  for (let i = 0; i < pending.length; i += PAGE) {
    const batch = pending.slice(i, i + PAGE);
    await call("/rest/v1/records?on_conflict=user_id,collection,id", {
      method: "POST",
      token: access,
      headers: { Prefer: "resolution=merge-duplicates,return=minimal" },
      body: batch.map(toRow),
    });
    applying = true;
    try {
      store.markSynced(batch.map((p) => ({ collection: p.collection, id: p.record.id, updatedAt: p.record.updatedAt })));
    } finally {
      applying = false;
    }
  }
}

async function runSync() {
  if (!accountEnabled || !session) return;
  if (running) {
    again = true;
    return running;
  }
  running = (async () => {
    setStatus({ state: "syncing", error: null });
    try {
      const access = await token();
      claimDevice();
      await pull(access);
      await push(access);
      setStatus({ state: "idle", at: Date.now(), error: null });
    } catch (err) {
      if (session) setStatus({ state: "idle", error: err.code === "network" ? "offline" : "failed" });
    } finally {
      running = null;
      if (again) {
        again = false;
        schedule(1000);
      }
    }
  })();
  return running;
}

function schedule(ms = 4000) {
  if (!accountEnabled || !session) return;
  clearTimeout(timer);
  timer = setTimeout(runSync, ms);
}

export const account = {
  get user() {
    return session?.user || null;
  },

  get status() {
    return status;
  },

  /** Số bản ghi còn chờ gửi lên tài khoản. */
  get waiting() {
    return store.pending().filter((p) => !LOCAL_ONLY.has(p.collection)).length;
  },

  subscribe(fn) {
    listeners.add(fn);
    return () => listeners.delete(fn);
  },

  async signIn(email, password) {
    const data = await call("/auth/v1/token?grant_type=password", { method: "POST", body: { email, password } });
    adopt(data);
    claimDevice();
    setStatus({ state: "idle", error: null });
    await runSync();
  },

  /** Trả về false khi máy chủ đòi xác nhận email, tức chưa đăng nhập được ngay. */
  async signUp(email, password) {
    const data = await call("/auth/v1/signup", { method: "POST", body: { email, password } });
    if (!adopt(data)) return false;
    claimDevice();
    setStatus({ state: "idle", error: null });
    await runSync();
    return true;
  },

  async changePassword(password) {
    await call("/auth/v1/user", { method: "PUT", token: await token(), body: { password } });
  },

  /**
   * Đăng xuất và xóa dữ liệu học trên máy này, vì dữ liệu đã nằm trên tài
   * khoản. Trả về false và không làm gì khi còn bản ghi chưa gửi được, trừ
   * khi force là true.
   */
  async signOut({ force = false } = {}) {
    if (!session) return true;
    await runSync();
    if (!force && (this.waiting > 0 || status.error)) return false;
    try {
      await call("/auth/v1/logout?scope=local", { method: "POST", token: session.access });
    } catch (_) {
      /* phiên trên máy vẫn được xóa */
    }
    clearTimeout(timer);
    writeSession(null);
    store.reset();
    setStatus({ state: "idle", at: null, error: null });
    return true;
  },

  syncNow: runSync,
};

if (accountEnabled) {
  store.subscribe(() => {
    if (!applying && account.waiting > 0) schedule();
  });
  window.addEventListener("online", () => schedule(500));
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "hidden") runSync();
    else schedule(500);
  });
  if (session) schedule(300);
}
