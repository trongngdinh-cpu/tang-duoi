import { getCollection } from 'astro:content';
import { CHUONG } from '../data/chuong-sach';
import { DUONG_NGAN } from '../data/duong-ngan';
import katex from 'katex';
import { Marked } from 'marked';
import { choicesOf, parseSteps } from './lessonFile';
import { checksOf, parseProject } from './projectFile';
import { stepUrl, url, type LessonInfo } from './lessons';
import { THE_CODE, THE_KE } from './progress';
import { TASKS } from './tasks';
import { DAU } from './tuDien';
import { phutTungBuoc } from './thoiGian';

/** Đọc mọi bài và kiểm tra chéo: bài tập phải tồn tại, câu hỏi không trùng tên */
export async function allLessons() {
  const out = (await getCollection('bai')).map((e) => {
    try {
      const steps = parseSteps(e.body ?? ''), blocks = steps.flatMap((s) => s.blocks), choices = choicesOf(steps);
      const exercises = blocks.flatMap((b) => (b.type === 'baitap' ? b.ids : []));
      for (const t of [e.data.mainTask, ...exercises, ...blocks.flatMap((b) => (b.type === 'code' ? [b.task] : []))]) if (t !== 'xep-bytecode' && TASKS[t]?.lesson !== e.id) throw new Error(`không có bài tập ${t} thuộc bài này`);
      if (new Set(choices.map((c) => c.id)).size !== choices.length) throw new Error('có hai câu hỏi trùng tên');
      const { pcc, ...d } = e.data, [part, why] = pcc?.split(' | ') ?? [];
      const books = pcc ? [{ title: 'Python Crash Course, bản 3', author: 'Eric Matthes', part, why, url: 'https://nostarch.com/python-crash-course-3rd-edition' }, ...d.books] : d.books;
      return { id: e.id, data: { ...d, books }, steps, choices, exercises };
    } catch (err) { throw new Error(`Bài ${e.id}: ${(err as Error).message}`); }
  });
  out.sort((a, b) => a.data.phase - b.data.phase || a.data.order - b.data.order);
  const place = new Map(out.map((l, i) => [l.id, i]));
  out.forEach((l, i) => { for (const n of l.data.needs) if (!((place.get(n) ?? 1e9) < i)) throw new Error(`Bài ${l.id} cần ${n}, nhưng bài đó không có hoặc đứng sau`); });
  return out;
}
export async function lessonList(): Promise<LessonInfo[]> {
  const all = await allLessons(), by = new Map(all.map((l) => [l.id, l.data]));
  return all.map(({ id, data: d, choices, exercises, steps }) => ({ id, ngan: DUONG_NGAN.includes(id), title: d.title, phase: d.phase, order: d.order, mainTask: d.mainTask, phut: phutTungBuoc(steps), summary: d.summary, needs: d.needs, outside: d.needs.filter((n) => by.get(n)!.phase !== d.phase).map((n) => by.get(n)!.title), exercises, cards: [...choices.map((c) => `${id}/${c.id}`), ...theDai(steps, d.mainTask).map((k) => `${id}/${k}`)] }));
}
/** Bài này có thẻ viết lại code và thẻ kể lại không */
export const theDai = (steps: Awaited<ReturnType<typeof allLessons>>[number]['steps'], mainTask: string) => [...(TASKS[mainTask] ? [THE_CODE] : []), ...(steps.some((s) => s.blocks.some((b) => b.type === 'giaithich')) ? [THE_KE] : [])];
/** Bài nào thuộc phase nào */
export const phaseMap = async () => Object.fromEntries((await allLessons()).map((l) => [l.id, l.data.phase]));
/** Mọi minh họa, dùng cho Phòng thí nghiệm và ô tìm kiếm */
export async function labList() {
  return [
    { href: url('thi-nghiem/bo-nho/'), title: 'Bộ nhớ Python', text: 'Dán code của bạn vào, chạy từng dòng, thấy tên nào trỏ tới đâu.', pattern: 'tham chiếu, call stack, debug', phase: 1 },
    ...(await allLessons()).flatMap(({ id, data: d, steps }) => [
      ...(d.lab ? [{ href: url(`thi-nghiem/${d.lab.id}/`), title: d.lab.title, text: d.lab.text, pattern: d.pattern, phase: d.phase, lesson: d.title, lessonHref: stepUrl(id, 1) }] : []),
      ...steps.filter((s) => s.blocks.some((b) => b.type === 'lab')).slice(0, 1).map((s) => ({ href: stepUrl(id, s.step), title: d.title, text: s.blocks.flatMap((b) => (b.type === 'lab' ? b.programs.map((p) => p.name) : [])).join(', ') + '.', pattern: d.pattern, phase: d.phase })),
    ]),
  ];
}
export async function allProjects() {
  const by = new Map((await allLessons()).map((l) => [l.id, l.data.title]));
  return (await getCollection('duAn')).sort((a, b) => a.data.phase - b.data.phase).map((e) => {
    const blocks = parseProject(e.body ?? ''), checks = checksOf(blocks);
    if (new Set(checks).size !== checks.length) throw new Error(`Project ${e.id} có hai việc trùng nhau`);
    return { id: e.id, data: e.data, blocks, checks, needs: e.data.needs.map((id) => ({ id, title: by.get(id) ?? (() => { throw new Error(`Project ${e.id} cần bài ${id} không tồn tại`); })() })) };
  });
}
export const projectList = async () => (await allProjects()).map((x) => ({ id: x.id, title: x.data.title, phase: x.data.phase, hours: x.data.hours, summary: x.data.summary, checks: x.checks.length }));
/** Sách khai trong bài, cộng các chương đọc kèm trong chuong-sach.ts */
export async function booksOf(id: string) {
  const all = await allBooks();
  return CHUONG.filter((c) => c.bai.includes(id)).map((c) => { const b = all.find((x) => x.id === c.sach); if (!b) throw new Error(`Không có sách ${c.sach}`); return { title: b.title, author: b.author, part: c.phan, url: b.free?.url ?? b.url, free: !!b.free }; });
}
export async function allBooks() {
  const books = (await getCollection('sach')).map((e) => ({ id: e.id, ...e.data }));
  for (let n = 1; n <= 12; n++) { const m = books.filter((b) => b.main.includes(n)); if (m.length > 1) throw new Error(`Phase ${n} có ${m.length} sách chính`); }
  return books;
}
/** Công thức: $...$ trong dòng, $$...$$ đứng riêng. Vẽ sẵn lúc dựng web nên người đọc không phải tải KaTeX. */
const tex = (s: string, block: boolean) => katex.renderToString(s, { displayMode: block, throwOnError: true, strict: false });
const md = new Marked({ gfm: true }, { extensions: [
  { name: 'congThuc', level: 'block', start: (s) => s.match(/^\$\$/m)?.index, tokenizer(s) { const m = s.match(/^\$\$\s*([\s\S]+?)\s*\$\$(?:\n|$)/); return m ? { type: 'congThuc', raw: m[0], tex: m[1] } : undefined; }, renderer: (t) => `<div class="tex" tabindex="0" role="group" aria-label="Công thức">${tex(t.tex, true)}</div>\n` },
  { name: 'chuToan', level: 'inline', start: (s) => s.indexOf('$') < 0 ? undefined : s.indexOf('$'), tokenizer(s) { const m = s.match(/^\$(?!\s)((?:\\\$|[^$\n])+?)(?<!\s)\$(?!\d)/); return m ? { type: 'chuToan', raw: m[0], tex: m[1] } : undefined; }, renderer: (t) => tex(t.tex, false) },
] });
/** Code và bảng rộng hơn màn hình thì cuộn riêng trong khung của nó, và cuộn được bằng bàn phím */
const nutTu = (s: string) => s.replace(new RegExp(DAU, 'g'), (_, chu: string, ma: string) => `<button type="button" class="tn" data-tn="${ma}" aria-expanded="false">${chu}</button>`);
export const html = (text: string) => nutTu(md.parse(text, { async: false })).replace(/<pre>/g, '<pre tabindex="0">').replace(/<table>/g, '<div class="cuon" tabindex="0" role="group" aria-label="Bảng"><table>').replace(/<\/table>/g, '</table></div>');
/** Một dòng chữ: có code, chữ đậm, công thức, không bọc thành đoạn */
export const htmlDong = (text: string) => md.parseInline(text, { async: false });
