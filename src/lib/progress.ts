import { type CardState, type Grade, grade, parseCard, startCard } from './srs';

/**
 * Một cửa duy nhất để đọc và ghi tiến độ học.
 * Lưu trong trình duyệt qua `browserBackend`. Đồng bộ hai máy nằm ở sync.ts, chỉ dùng `merge` và `replace`.
 */
/** `passed`: tự làm được. `opened`: đã mở lời giải mà chưa tự viết lại được. `chep`: qua test ngay sau khi xem lời giải, chưa tính. `tries`: số lần thử thật, không kể nộp cho có */
export interface TaskRecord { attempts: number; tries?: number; passed: boolean; code: string; thinking: string; hints: number; opened: boolean; openedAt?: number; chep?: boolean; at: number }
export interface AnswerRecord { value: string; ok: boolean; at: number }
export interface LessonRecord { last: number; steps: Record<string, number>; tasks: Record<string, TaskRecord>; answers: Record<string, AnswerRecord>; at: number; /** Ghi chú riêng của bài */ note?: string; noteAt?: number; /** Lúc chứng minh là đã biết bài này bằng bài kiểm tra, không học từng bước */ biet?: number }
/** Một thẻ ôn. `s` là trạng thái của FSRS, `spaced` là đã từng trả lời đúng sau ít nhất 3 ngày */
export interface CardRecord { s: CardState; first: number; spaced: boolean; at: number }
/** Lần kiểm tra gần nhất của một phase. `ok` giữ lại nếu từng đạt */
export interface ThiRecord { at: number; dung: number; cau: number; code: number; bai: number; ok: boolean; lan: number }
/** Đường học: đủ mọi bài, hay chỉ các bài cốt lõi để xin thực tập */
export type Duong = 'du' | 'ngan';
export interface Progress { thi?: Record<string, ThiRecord>; duong?: Duong; v: 1; current: string | null; at: number; lessons: Record<string, LessonRecord>; cards: Record<string, CardRecord>; days: Record<string, number>; /** Số ngày muốn học mỗi tuần */ goal: number }
export interface LessonNeeds { mainTask: string; exercises: string[]; cards: string[] }
export interface Backend { load(): Progress | null; save(p: Progress): boolean }

export type Level = 'Not Started' | 'Learning' | 'Practicing' | 'Competent' | 'Mastered';

export const GOAL = 5;
export const empty = (): Progress => ({ v: 1, current: null, at: 0, lessons: {}, cards: {}, days: {}, goal: GOAL });
export const emptyLesson = (): LessonRecord => ({ last: 1, steps: {}, tasks: {}, answers: {}, at: 0 });
export const emptyTask = (): TaskRecord => ({ attempts: 0, passed: false, code: '', thinking: '', hints: 0, opened: false, at: 0 });

const isObj = (x: unknown): x is Record<string, unknown> => typeof x === 'object' && x !== null && !Array.isArray(x);
const num = (x: unknown, d = 0) => (typeof x === 'number' && Number.isFinite(x) ? x : d);
const str = (x: unknown) => (typeof x === 'string' ? x : '');
const mapObj = <T>(x: unknown, f: (v: Record<string, unknown>) => T): Record<string, T> =>
  isObj(x) ? Object.fromEntries(Object.entries(x).filter(([, v]) => isObj(v)).map(([k, v]) => [k, f(v as Record<string, unknown>)])) : {};

/** Đọc dữ liệu lạ (file người dùng chọn, dữ liệu cũ) một cách an toàn. Sai dạng thì trả về null. */
export function parseProgress(raw: unknown): Progress | null {
  if (!isObj(raw) || raw.v !== 1 || !isObj(raw.lessons)) return null;
  return {
    v: 1,
    current: typeof raw.current === 'string' ? raw.current : null,
    at: num(raw.at),
    goal: Math.min(7, Math.max(1, Math.round(num(raw.goal, GOAL)))),
    lessons: mapObj(raw.lessons, (l) => ({
      last: Math.min(10, Math.max(1, Math.round(num(l.last, 1)))),
      at: num(l.at),
      steps: isObj(l.steps) ? Object.fromEntries(Object.entries(l.steps).filter(([, v]) => typeof v === 'number')) as Record<string, number> : {},
      tasks: mapObj(l.tasks, (t) => ({ attempts: num(t.attempts), passed: t.passed === true, code: str(t.code), thinking: str(t.thinking), hints: num(t.hints), opened: t.opened === true, at: num(t.at), ...(typeof t.tries === 'number' && { tries: num(t.tries) }), ...(typeof t.openedAt === 'number' && { openedAt: num(t.openedAt) }), ...(t.chep === true && { chep: true }) })),
      ...(typeof l.biet === 'number' && { biet: num(l.biet) }),
      ...(typeof l.note === 'string' && l.note && { note: l.note, noteAt: num(l.noteAt) }),
      answers: mapObj(l.answers, (a) => ({ value: str(a.value), ok: a.ok === true, at: num(a.at) })),
    })),
    cards: isObj(raw.cards) ? Object.fromEntries(Object.entries(raw.cards).flatMap(([k, c]) => {
      const s = isObj(c) ? parseCard(c.s) : null;
      return s && isObj(c) ? [[k, { s, first: num(c.first), spaced: c.spaced === true, at: num(c.at) }]] : [];
    })) : {},
    ...(isObj(raw.thi) && { thi: mapObj(raw.thi, (t) => ({ at: num(t.at), dung: num(t.dung), cau: num(t.cau), code: num(t.code), bai: num(t.bai), ok: t.ok === true, lan: num(t.lan) })) }),
    ...((raw.duong === 'ngan' || raw.duong === 'du') && { duong: raw.duong }),
    days: isObj(raw.days) ? Object.fromEntries(Object.entries(raw.days).filter(([k, v]) => /^\d{4}-\d{2}-\d{2}$/.test(k) && typeof v === 'number')) as Record<string, number> : {},
  };
}

/** Gộp hai bản tiến độ (hai máy). Thứ gì mới hơn thì giữ, việc đã làm được thì không mất. */
export function merge(a: Progress, b: Progress): Progress {
  const newer = a.at >= b.at ? a : b;
  const lessons: Record<string, LessonRecord> = {};
  for (const id of new Set([...Object.keys(a.lessons), ...Object.keys(b.lessons)])) {
    const p = a.lessons[id] ?? emptyLesson(), q = b.lessons[id] ?? emptyLesson();
    const steps: Record<string, number> = { ...p.steps };
    for (const [k, t] of Object.entries(q.steps)) steps[k] = steps[k] ? Math.min(steps[k], t) : t;
    const tasks: Record<string, TaskRecord> = {};
    for (const k of new Set([...Object.keys(p.tasks), ...Object.keys(q.tasks)])) {
      const s = p.tasks[k] ?? emptyTask(), t = q.tasks[k] ?? emptyTask();
      const last = s.at >= t.at ? s : t;
      tasks[k] = { ...last, attempts: Math.max(s.attempts, t.attempts), passed: s.passed || t.passed, hints: Math.max(s.hints, t.hints) };
    }
    const answers: Record<string, AnswerRecord> = { ...p.answers };
    for (const [k, v] of Object.entries(q.answers)) if (!answers[k] || v.at > answers[k].at) answers[k] = v;
    const n = (p.noteAt ?? 0) >= (q.noteAt ?? 0) ? p : q;
    lessons[id] = { last: (p.at >= q.at ? p : q).last, at: Math.max(p.at, q.at), steps, tasks, answers, ...((p.biet || q.biet) && { biet: Math.min(p.biet ?? Infinity, q.biet ?? Infinity) }), ...(n.noteAt && { note: n.note ?? '', noteAt: n.noteAt }) };
  }
  const cards: Record<string, CardRecord> = { ...a.cards };
  for (const [k, c] of Object.entries(b.cards)) {
    const mine = cards[k];
    cards[k] = !mine ? c : { ...(c.at > mine.at ? c : mine), first: Math.min(c.first, mine.first), spaced: c.spaced || mine.spaced };
  }
  const days: Record<string, number> = { ...a.days };
  for (const [k, n] of Object.entries(b.days)) days[k] = Math.max(days[k] ?? 0, n);
  const thi: Record<string, ThiRecord> = { ...a.thi };
  for (const [k, t] of Object.entries(b.thi ?? {})) { const m = thi[k]; thi[k] = !m ? t : { ...(t.at > m.at ? t : m), ok: t.ok || m.ok, lan: Math.max(t.lan, m.lan) }; }
  const duong = newer.duong ?? a.duong ?? b.duong;
  return { v: 1, current: newer.current ?? a.current ?? b.current, at: Math.max(a.at, b.at), lessons, cards, days, goal: newer.goal, ...(Object.keys(thi).length > 0 && { thi }), ...(duong && { duong }) };
}

const DAY = 86_400_000;
/** Hai loại thẻ ôn không phải trắc nghiệm: viết lại code chính, và kể lại bài bằng lời */
export const THE_CODE = '@code', THE_KE = '@ke';
/**
 * Mức của một bài. Đọc xong không làm tăng mức.
 *   Practicing  tự code qua hết test, không tính lần vừa xem lời giải xong. Đạt bài kiểm tra thì cũng tính
 *   Competent   qua hết bài tập, 70% thẻ ôn từng trả lời đúng sau ít nhất 3 ngày, và đã viết lại được code chính từ ô trống
 *   Mastered    như trên, và 90% thẻ đã nhớ được từ 21 ngày trở lên
 */
export function levelOf(p: Progress, id: string, need: LessonNeeds): Level {
  const l = p.lessons[id];
  if (!l || (!l.at && !l.biet)) return 'Not Started';
  if (!l.tasks[need.mainTask]?.passed) return l.biet ? 'Practicing' : 'Learning';
  const share = (ok: (c: CardRecord) => boolean) => (need.cards.length ? need.cards.filter((k) => p.cards[k] && ok(p.cards[k])).length / need.cards.length : 1);
  const code = `${id}/${THE_CODE}`;
  if (!need.exercises.every((t) => l.tasks[t]?.passed) || share((c) => c.spaced) < 0.7 || (need.cards.includes(code) && !p.cards[code]?.spaced)) return 'Practicing';
  return share((c) => c.s.stability >= 21) >= 0.9 ? 'Mastered' : 'Competent';
}
export const dueCards = (p: Progress, now: number) => Object.entries(p.cards).filter(([, c]) => c.s.due <= now).sort((a, b) => a[1].s.due - b[1].s.due).map(([k]) => k);
/** Bảy ngày của tuần này, thứ hai trước. `n` là số lượt làm bài và ôn thẻ trong ngày */
export const DAYS = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'];
export const thisWeek = (p: Progress, now: number) => { const d = new Date(now), mon = new Date(d.getFullYear(), d.getMonth(), d.getDate() - ((d.getDay() + 6) % 7)); return Array.from({ length: 7 }, (_, i) => { const x = new Date(mon); x.setDate(x.getDate() + i); const k = dayKey(x.getTime()); return { k, n: p.days[k] ?? 0, today: k === dayKey(now), future: x.getTime() > now }; }); };
export const dayKey = (t: number) => { const d = new Date(t), z = (n: number) => String(n).padStart(2, '0'); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };

/** Lời giải chỉ mở khi đã thử thật ít nhất một lần và viết ra cách nghĩ. Tự qua rồi thì mở thoải mái để so */
export const MIN_THINKING = 40;
/** Chữ viết thật hay gõ cho đủ số ký tự: phải có đủ nhiều từ khác nhau. Trả về số từ còn thiếu */
export const thieuTu = (text: string, can: number) => { const w = text.toLowerCase().normalize('NFC').match(/[\p{L}\p{N}_]+/gu) ?? [], khac = new Set(w.filter((x) => !/^(.)\1{2,}$/u.test(x) && x.length < 25)).size; return Math.max(0, can - khac); };
export const TU_NGHI = 8;
export const daNghi = (t: string) => t.trim().length >= MIN_THINKING && thieuTu(t, TU_NGHI) === 0;
export const soLanThu = (t: TaskRecord | undefined) => (t ? t.tries ?? t.attempts : 0);
export const canOpenSolution = (t: TaskRecord | undefined) => !!t && (t.passed || (soLanThu(t) > 0 && daNghi(t.thinking)));
/** Xem lời giải xong thì phải để qua một đêm rồi tự viết lại từ ô trống mới được tính */
export const CHO_VIET_LAI = 12 * 3_600_000;
export const duocVietLai = (t: TaskRecord, now: number) => t.opened && now - (t.openedAt ?? t.at) >= CHO_VIET_LAI;
/** Bài coi như đã đi qua: tự làm được, hoặc đã chép xong và đang hẹn viết lại */
export const daQua = (t: TaskRecord | undefined) => !!t && (t.passed || !!t.chep);

const KEY = 'tang-duoi:progress';
export const browserBackend: Backend = {
  load() {
    try { return parseProgress(JSON.parse(localStorage.getItem(KEY) ?? 'null')); } catch { return null; }
  },
  save(p) {
    try { localStorage.setItem(KEY, JSON.stringify(p)); return true; } catch { return false; }
  },
};

export class ProgressStore {
  private data: Progress | null = null;
  private listeners = new Set<() => void>();
  saved = true;
  constructor(private backend: Backend, private now: () => number = Date.now) {}
  get = (): Progress => (this.data ??= this.backend.load() ?? empty());
  subscribe = (fn: () => void) => { this.listeners.add(fn); return () => { this.listeners.delete(fn); }; };
  private commit(p: Progress) { this.data = p; this.saved = this.backend.save(p); this.listeners.forEach((f) => f()); }
  /** Tab khác vừa ghi: bỏ bản đang giữ, đọc lại */
  reload = () => { this.data = null; this.listeners.forEach((f) => f()); };

  private lesson(id: string, change: (l: LessonRecord, at: number) => LessonRecord) {
    const p = this.get(), at = this.now();
    const l = p.lessons[id] ?? emptyLesson();
    this.commit({ ...p, current: id, at, lessons: { ...p.lessons, [id]: { ...change(l, at), at } } });
  }
  private countDay() { const p = this.get(), k = dayKey(this.now()); this.commit({ ...p, days: { ...p.days, [k]: (p.days[k] ?? 0) + 1 } }); }
  replace = (p: Progress) => this.commit(p);
  setGoal = (goal: number) => this.commit({ ...this.get(), at: this.now(), goal });
  visit = (id: string, step: number) => this.lesson(id, (l) => ({ ...l, last: step }));
  finishStep = (id: string, step: number) => this.lesson(id, (l, at) => ({ ...l, steps: { ...l.steps, [step]: l.steps[step] ?? at } }));
  /** Trả lời lần đầu trong bài thì câu đó trở thành thẻ ôn. Chọn lại sau khi đã đọc giải thích không tính. */
  answer = (id: string, key: string, value: string, ok: boolean, card = false) => {
    this.lesson(id, (l, at) => ({ ...l, answers: { ...l.answers, [key]: { value, ok, at } } }));
    const p = this.get(), k = `${id}/${key}`, at = this.now();
    if (card && !p.cards[k]) { this.commit({ ...p, cards: { ...p.cards, [k]: { s: startCard(at, ok), first: at, spaced: false, at } } }); this.countDay(); }
  };
  /** Thêm một thẻ ôn mà không ghi vào bài: viết lại code, kể lại, hoặc câu đã trả lời ở bài kiểm tra. Có rồi thì thôi */
  themThe = (id: string, loai: string, ok = true) => { const p = this.get(), k = `${id}/${loai}`, at = this.now(); if (!p.cards[k]) this.commit({ ...p, at, cards: { ...p.cards, [k]: { s: startCard(at, ok), first: at, spaced: false, at } } }); };
  /** Đánh dấu các bài là đã biết, sau khi đạt bài kiểm tra */
  biet = (ids: string[]) => { const p = this.get(), at = this.now(), lessons = { ...p.lessons }; for (const id of ids) lessons[id] = { ...emptyLesson(), ...lessons[id], biet: lessons[id]?.biet ?? at }; this.commit({ ...p, at, lessons }); };
  thi = (n: string, r: Omit<ThiRecord, 'at' | 'lan'>) => { const p = this.get(), at = this.now(), cu = p.thi?.[n]; this.commit({ ...p, at, thi: { ...p.thi, [n]: { ...r, ok: r.ok || !!cu?.ok, at, lan: (cu?.lan ?? 0) + 1 } } }); this.countDay(); };
  setDuong = (duong: Duong) => this.commit({ ...this.get(), at: this.now(), duong });
  review = (k: string, g: Grade) => {
    const p = this.get(), c = p.cards[k], at = this.now();
    if (!c) return;
    this.commit({ ...p, at, cards: { ...p.cards, [k]: { ...c, s: grade(c.s, g, at), spaced: c.spaced || (g !== 'again' && at - c.first >= 3 * DAY), at } } });
    this.countDay();
  };
  task = (id: string, key: string, change: Partial<TaskRecord>) => {
    this.lesson(id, (l, at) => ({ ...l, tasks: { ...l.tasks, [key]: { ...emptyTask(), ...l.tasks[key], ...change, at } } }));
    if (change.attempts) this.countDay();
  };

  ghiChu = (id: string, note: string) => { const p = this.get(), at = this.now(), l = p.lessons[id] ?? emptyLesson(); this.commit({ ...p, at, lessons: { ...p.lessons, [id]: { ...l, note, noteAt: at } } }); };

  exportText = () => JSON.stringify(this.get(), null, 2);
  importText = (text: string): boolean => {
    let raw: unknown;
    try { raw = JSON.parse(text); } catch { return false; }
    const p = parseProgress(raw);
    if (!p) return false;
    this.commit(merge(this.get(), p));
    return true;
  };
}
