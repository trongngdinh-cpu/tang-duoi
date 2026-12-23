/**
 * Đọc file bài học. Mỗi bài là một file .md, chia bước bằng "# 1. Tên bước", có thêm vài khối riêng:
 *   :::hoi <id> [after=<bài tập>]   câu hỏi chọn đáp án, tự động thành thẻ ôn. Có code thì test sẽ chạy code đó và so
 *                                   với đáp án đúng. Thêm chữ `tay` khi đáp án không phải là chữ in ra
 *   :::lab                          minh họa bộ nhớ, dòng bắt đầu bằng "? " là câu đoán
 *   :::code <bài tập>               ô tự code có chấm
 *   :::baitap <a> <b> <c>           bộ bài tập
 *   :::chay <tên file>              code mẫu chạy được. Lời giảng viết cuối dòng, sau dấu "#: "
 *   :::giaithich <id>               tự giải thích rồi tự chấm
 *   :::khung <Tên>                  component viết riêng
 *   :::notebook <tên>               notebook PyTorch trong notebooks/, mở bằng Colab hoặc trên máy
 *   :::thuat [khoa=<bài tập>]       minh họa thuật toán, chạy code thật. `khoa` chỉ khóa chương trình đầu tiên.
 *                                   Dòng "#%%" trong code: phần phía trên vẫn chạy nhưng không hiện ra Cách viết chú thích: src/lib/py/algo_trace.py
 */
import type { AlgoSpec } from './algoTypes';
import { tachGiang, type Giang } from './giang.ts';
export interface Option { t: string; ok?: boolean; why: string }
export interface Choice { type: 'hoi'; id: string; q: string; code?: string; options: Option[]; after?: string; tay?: boolean }
export interface Ask { line: number; nth?: number; name?: string; next?: boolean; q?: string; wrong: string[] }
export interface Program { name: string; source: string; asks: Ask[] }
export type Block =
  | { type: 'md'; text: string } | Choice
  | { type: 'lab'; programs: Program[] } | { type: 'code'; task: string } | { type: 'baitap'; ids: string[] }
  | { type: 'chay'; title: string; code: string; giang: Giang[] } | { type: 'giaithich'; id: string; q: string; points: string[] } | { type: 'khung'; name: string } | { type: 'notebook'; ten: string } | { type: 'thuat'; lock?: string; programs: AlgoSpec[] };
export interface Step { step: number; title: string; lead: string; blocks: Block[] }

const fail = (line: number, msg: string): never => { throw new Error(`dòng ${line}: ${msg}`); };

/** Xếp đáp án theo một thứ tự cố định nhưng không đoán được, để vị trí của đáp án đúng không thành mẹo */
const hash = (s: string) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.codePointAt(0)!, 16777619); h ^= h >>> 15; return (Math.imul(h, 2246822519) ^ (h >>> 13)) >>> 0; };

function choice(id: string, after: string | undefined, body: string[], at: number): Choice {
  const options: Option[] = [], text: string[] = [], code: string[] = [];
  let inCode = false;
  for (const l of body) {
    if (l.startsWith('```')) { inCode = !inCode; continue; }
    if (inCode) { code.push(l); continue; }
    const m = l.match(/^- \[( |x)\] (.*?) :: (.*)$/);
    if (m) options.push({ t: m[2], why: m[3], ...(m[1] === 'x' && { ok: true }) });
    else if (l.trim()) { if (l.startsWith('- [')) fail(at, `đáp án thiếu " :: " ở câu ${id}`); text.push(l.trim()); }
  }
  if (options.length < 2 || options.filter((o) => o.ok).length !== 1) fail(at, `câu ${id} phải có ít nhất 2 đáp án và đúng 1 đáp án đúng`);
  if (!text.length) fail(at, `câu ${id} thiếu câu hỏi`);
  const key = (o: Option) => hash(id + text.join() + code.join() + o.t);
  options.sort((a, b) => key(a) - key(b));
  return { type: 'hoi', id, q: text.join(' '), options, ...(code.length && { code: code.join('\n') }), ...(after && { after }) };
}

function programs(body: string[], at: number): Program[] {
  const out: Program[] = [];
  for (const l of body) {
    if (l.startsWith('## ')) { out.push({ name: l.slice(3).trim(), source: '', asks: [] }); continue; }
    const p = out.at(-1) ?? fail(at, 'khối lab phải bắt đầu bằng "## Tên chương trình"');
    const a = l.match(/^\? (\d+)(?:\.(\d+))?(?: (\S+))?(?: "(.+?)")? \| (.+)$/);
    if (a) p.asks.push({ line: Number(a[1]), ...(a[2] && { nth: Number(a[2]) }), ...(a[3] === '->' ? { next: true } : a[3] && { name: a[3] }), ...(a[4] && { q: a[4] }), wrong: a[5].split(' | ').map((s) => s.trim()) });
    else if (l.startsWith('? ')) fail(at, `câu đoán sai dạng: ${l}`);
    else p.source += l + '\n';
  }
  return out.map((p) => ({ ...p, source: p.source.replace(/^\n+|\s+$/g, '') }));
}

/** Phần đầu là các dòng "tên: giá trị", tới dòng "---" thì sang code Python */
function algos(body: string[], at: number): AlgoSpec[] {
  const out: AlgoSpec[] = []; let code = false;
  for (const l of body) {
    if (l.startsWith('## ')) { out.push({ name: l.slice(3).trim(), source: '', call: '', inputs: {}, labels: {}, views: [], vars: [], presets: [{ name: 'Mặc định', set: {} }], check: [] }); code = false; continue; }
    const s = out.at(-1) ?? fail(at, 'khối thuat phải bắt đầu bằng "## Tên"');
    if (code) { s.source += l + '\n'; continue; }
    if (l.trim() === '---') { code = true; continue; }
    if (!l.trim()) continue;
    const m = l.match(/^(\w+): ?(.*)$/) ?? fail(at, `dòng khai báo sai: ${l}`), v = m[2].trim(), pair = (x: string) => { const e = x.indexOf('='); if (e < 0) fail(at, `thiếu dấu = ở: ${x}`); return [x.slice(0, e).trim(), x.slice(e + 1).trim()] as [string, string]; };
    if (m[1] === 'goi') s.call = v;
    else if (m[1] === 'nhap') { const [a, label] = v.split(' :: '), [k, x] = pair(a); s.inputs[k] = x; s.labels[k] = label ?? k; }
    else if (m[1] === 'mau') { const [name, ...sets] = v.split(' | '); s.presets.push({ name, set: Object.fromEntries(sets.map(pair)) }); }
    else if (m[1] === 'kiem') { const [a, b] = v.split(' :: '); s.check.push([a, b ?? 'Dữ liệu này chưa hợp lệ.']); }
    else if (m[1] === 've') { const [head, ...o] = v.split(' | '), k = head.indexOf(' '), opt = Object.fromEntries(o.map(pair)), title = opt.ten ?? ''; delete opt.ten; s.views.push({ kind: k < 0 ? head : head.slice(0, k), expr: k < 0 ? '' : head.slice(k + 1).trim(), title, opt }); }
    else if (m[1] === 'bien') s.vars = v.split(/,\s*(?![^[(]*[\])])/);
    else if (m[1] === 'nhan') s.label = v;
    else if (m[1] === 'chi') s.only = v;
    else if (m[1] === 'do') { const [setup, ns] = v.split(' | '); s.measure = { setup, ns: (ns ?? '1,2,4,8,16,32,64').split(',').map(Number) }; }
    else fail(at, `không có khai báo ${m[1]}`);
  }
  for (const s of out) { s.source = s.source.replace(/^\n+|\s+$/g, ''); if (!s.call || !s.source || !s.views.length) fail(at, `${s.name}: thiếu goi, ve hoặc code`); for (const p of s.presets) for (const k of Object.keys(p.set)) if (!(k in s.inputs)) fail(at, `${s.name}, mẫu ${p.name}: không có dữ liệu tên ${k}`); }
  return out;
}

export function parseSteps(text: string): Step[] {
  const steps: Step[] = [], lines = text.replace(/\r/g, '').split('\n');
  let md: string[] = [], fence = false;
  const flush = () => { const t = md.join('\n').trim(); if (t) steps.at(-1)!.blocks.push({ type: 'md', text: t }); md = []; };
  for (let i = 0; i < lines.length; i++) {
    const l = lines[i], head = !fence && l.match(/^# (\d+)\. (.+)$/);
    if (head) { if (steps.length) flush(); steps.push({ step: Number(head[1]), title: head[2].trim(), lead: '', blocks: [] }); continue; }
    if (!steps.length) { if (l.trim()) fail(i + 1, 'có chữ trước bước 1'); continue; }
    if (l.startsWith('```')) fence = !fence;
    const cur = steps.at(-1)!;
    if (!fence && l.startsWith('> ') && !cur.lead && !cur.blocks.length && !md.join('').trim()) { cur.lead = l.slice(2).trim(); continue; }
    const open = !fence && l.match(/^:::(\w+)\s*(.*)$/);
    if (!open) { md.push(l); continue; }
    flush();
    const start = i + 1, body: string[] = [], arg = open[2].trim();
    while (++i < lines.length && lines[i] !== ':::') body.push(lines[i]);
    if (i >= lines.length) fail(start, `khối :::${open[1]} chưa đóng`);
    const push = (b: Block) => cur.blocks.push(b);
    if (open[1] === 'hoi') { const [id, ...rest] = arg.split(/\s+/); push({ ...choice(id, rest.find((x) => x.startsWith('after='))?.slice(6), body, start), ...(rest.includes('tay') && { tay: true }) }); }
    else if (open[1] === 'lab') push({ type: 'lab', programs: programs(body, start) });
    else if (open[1] === 'code') push({ type: 'code', task: arg });
    else if (open[1] === 'baitap') push({ type: 'baitap', ids: arg.split(/\s+/) });
    else if (open[1] === 'chay') push({ type: 'chay', title: arg, ...tachGiang(body.join('\n').trim()) });
    else if (open[1] === 'giaithich') push({ type: 'giaithich', id: arg, q: body.filter((x) => !x.startsWith('- ')).join(' ').trim(), points: body.filter((x) => x.startsWith('- ')).map((x) => x.slice(2)) });
    else if (open[1] === 'thuat') push({ type: 'thuat', ...(arg.startsWith('khoa=') && { lock: arg.slice(5) }), programs: algos(body, start) });
    else if (open[1] === 'notebook') push({ type: 'notebook', ten: arg });
    else if (open[1] === 'khung') push({ type: 'khung', name: arg });
    else fail(start, `không có khối :::${open[1]}`);
  }
  if (steps.length) flush();
  if (!steps.some((s) => s.step === 10)) steps.push({ step: 10, title: 'Đọc và xem thêm', lead: 'Đừng xem thêm cho tới khi làm xong bước 8. Xem trước dễ tưởng là mình đã hiểu.', blocks: [] });
  const order = steps.map((s) => s.step).join();
  if (order !== '1,2,3,4,5,6,7,8,9,10') throw new Error(`phải có đủ 10 bước theo thứ tự, đang có: ${order}`);
  return steps;
}
export const choicesOf = (steps: Step[]) => steps.flatMap((s) => s.blocks.filter((b): b is Choice => b.type === 'hoi'));
