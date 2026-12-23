import { readdirSync } from 'node:fs';
export const LESSONS = readdirSync(new URL('../../src/content/bai/', import.meta.url)).filter((f) => f.endsWith('.md')).map((f) => f.slice(0, -3));
export const steps = (l: string) => Array.from({ length: 10 }, (_, i) => `bai/${l}/${i + 1}/`);
export const PROJECTS = readdirSync(new URL('../../src/content/du-an/', import.meta.url)).map((f) => `du-an/${f.slice(0, -3)}/`);
export const OTHERS = ['', ...PROJECTS, 'thi-nghiem/', 'thi-nghiem/bo-nho/', 'thi-nghiem/binary-search/', 'thi-nghiem/may-ao-python/', 'thi-nghiem/event-loop/', 'on-tap/', 'tien-do/', 'sach/', 'tu-dien/', 'kiem-tra/phase-1/', 'kiem-tra/bai/#bien', 'tin-moi/'];
/** Tiến độ giả của một người đã học được một thời gian */
export function history(days = 6) {
  const now = Date.now(), DAY = 86_400_000, t = now - days * DAY;
  const card = (due: number, lapses = 0) => ({ s: { due, stability: 4, difficulty: 5, elapsed: 0, scheduled: 4, steps: 0, reps: 2, lapses, state: 2, last: t }, first: t, spaced: false, at: t });
  const task = (passed: boolean, attempts: number, opened = false) => ({ passed, attempts, opened, code: 'x', thinking: '', hints: 0, at: t });
  const key = (x: number) => { const d = new Date(x), z = (n: number) => String(n).padStart(2, '0'); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };
  return JSON.stringify({ v: 1, current: 'bien', at: t, lessons: {
    'python-chay-code': { last: 10, at: t, steps: { 1: t, 2: t }, answers: {}, tasks: { 'gio-hoc': task(true, 2), 'cong-hai-so': task(false, 5) } },
    bien: { last: 6, at: t, steps: { 1: t }, answers: {}, tasks: { 'hoan-doi': task(true, 1, true) } },
  }, cards: { 'bien/doan-1': card(now - 1000), 'bien/loi-1': card(now - 500, 3), 'python-chay-code/doan-1': card(now + 3 * DAY) }, days: { [key(t)]: 9, [key(now - DAY)]: 3 } });
}
