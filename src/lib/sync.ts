import { type Progress, ProgressStore, empty, merge, parseProgress } from './progress';

/**
 * Tự đồng bộ hai máy qua một gist riêng trên tài khoản GitHub của người học.
 * Mỗi lần đồng bộ: tải bản trên mạng, gộp với bản trong máy, rồi ghi lại nếu có gì mới.
 * Gộp bao nhiêu lần cũng ra cùng kết quả, nên hai máy ghi gần như cùng lúc cũng không mất dữ liệu.
 */
const API = 'https://api.github.com', FILE = 'tang-duoi.json', KEY = 'tang-duoi:sync';
export interface SyncInfo { token: string; gist: string }
export type SyncStatus = { state: 'off' | 'busy' | 'ok' | 'error'; message: string; at: number };

export const readInfo = (): SyncInfo | null => {
  try { const x = JSON.parse(localStorage.getItem(KEY) ?? 'null'); return typeof x?.token === 'string' && typeof x?.gist === 'string' ? x : null; } catch { return null; }
};
const writeInfo = (x: SyncInfo | null) => { try { if (x) localStorage.setItem(KEY, JSON.stringify(x)); else localStorage.removeItem(KEY); } catch { /* trình duyệt chặn lưu */ } };

export class SyncError extends Error {}
async function call(token: string, path: string, init: RequestInit = {}) {
  let r: Response;
  try {
    r = await fetch(path.startsWith('http') ? path : API + path, { ...init, cache: 'no-store', headers: { Accept: 'application/vnd.github+json', Authorization: `Bearer ${token}`, ...(init.body ? { 'Content-Type': 'application/json' } : {}) } });
  } catch { throw new SyncError('Không nối được tới GitHub. Kiểm tra mạng.'); }
  if (r.status === 401) throw new SyncError('GitHub không nhận token này. Có thể nó đã hết hạn hoặc chép thiếu.');
  if (r.status === 403 || r.status === 429) throw new SyncError('Token chưa có quyền Gists, hoặc GitHub đang giới hạn. Thử lại sau vài phút.');
  if (r.status === 404) throw new SyncError('Không thấy gist tiến độ, hoặc token chưa có quyền ghi Gists.');
  if (!r.ok) throw new SyncError(`GitHub trả về lỗi ${r.status}.`);
  return r;
}

/** Dùng lại gist cũ nếu đã có, để máy thứ hai nối vào đúng chỗ */
export async function findOrCreate(token: string, now: Progress): Promise<string> {
  for (let page = 1; page <= 10; page++) {
    const list = await (await call(token, `/gists?per_page=100&page=${page}`)).json() as { id: string; files: Record<string, unknown> }[];
    const hit = list.find((g) => g.files && FILE in g.files);
    if (hit) return hit.id;
    if (list.length < 100) break;
  }
  const made = await (await call(token, '/gists', { method: 'POST', body: JSON.stringify({ description: 'Tiến độ học Tầng Dưới', public: false, files: { [FILE]: { content: JSON.stringify(now) } } }) })).json();
  return made.id;
}
export async function pull({ token, gist }: SyncInfo): Promise<Progress> {
  const g = await (await call(token, `/gists/${gist}`)).json();
  const f = g.files?.[FILE];
  if (!f) return empty();
  const text = f.truncated ? await (await fetch(f.raw_url, { cache: 'no-store' })).text() : f.content;
  let raw: unknown;
  try { raw = JSON.parse(text); } catch { throw new SyncError('File tiến độ trên GitHub bị hỏng. Chưa ghi đè gì cả.'); }
  const p = parseProgress(raw);
  if (!p) throw new SyncError('File tiến độ trên GitHub sai dạng. Chưa ghi đè gì cả.');
  return p;
}
const push = ({ token, gist }: SyncInfo, p: Progress) => call(token, `/gists/${gist}`, { method: 'PATCH', body: JSON.stringify({ files: { [FILE]: { content: JSON.stringify(p) } } }) });

/** So sánh không phụ thuộc thứ tự khóa */
const same = (a: unknown, b: unknown): boolean => {
  if (a === b) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || !a || !b) return false;
  const k = Object.keys(a), m = Object.keys(b);
  return k.length === m.length && k.every((x) => same((a as Record<string, unknown>)[x], (b as Record<string, unknown>)[x]));
};

export class Syncer {
  status: SyncStatus = { state: 'off', message: '', at: 0 };
  private listeners = new Set<() => void>();
  private timer: ReturnType<typeof setTimeout> | undefined;
  private running: Promise<void> | null = null;
  private quiet = false;
  constructor(private store: ProgressStore, private wait = 4000) {}
  subscribe = (f: () => void) => { this.listeners.add(f); return () => { this.listeners.delete(f); }; };
  get = () => this.status;
  private set(state: SyncStatus['state'], message = '') { this.status = { state, message, at: state === 'ok' ? Date.now() : this.status.at }; this.listeners.forEach((f) => f()); }

  connect = async (token: string) => {
    this.set('busy', 'Đang nối');
    try { const gist = await findOrCreate(token.trim(), this.store.get()); writeInfo({ token: token.trim(), gist }); } catch (e) { this.set('error', e instanceof Error ? e.message : String(e)); return; }
    await this.now();
  };
  disconnect = () => { writeInfo(null); clearTimeout(this.timer); this.set('off'); };
  now = (): Promise<void> => (this.running ??= this.run().finally(() => { this.running = null; }));
  private async run() {
    const info = readInfo();
    if (!info) { this.set('off'); return; }
    this.set('busy', 'Đang đồng bộ');
    try {
      const remote = await pull(info), both = merge(this.store.get(), remote);
      if (!same(both, this.store.get())) { this.quiet = true; this.store.replace(both); this.quiet = false; }
      if (!same(both, remote)) await push(info, both);
      this.set('ok');
    } catch (e) { this.set('error', e instanceof Error ? e.message : String(e)); }
  }
  /** Gắn vào trang: đồng bộ lúc mở, lúc quay lại trang, và vài giây sau mỗi thay đổi */
  start() {
    if (readInfo()) this.now();
    this.store.subscribe(() => { if (this.quiet || !readInfo()) return; clearTimeout(this.timer); this.timer = setTimeout(this.now, this.wait); });
    document.addEventListener('visibilitychange', () => { if (readInfo()) { clearTimeout(this.timer); this.now(); } });
    addEventListener('online', () => { if (readInfo()) this.now(); });
  }
}
