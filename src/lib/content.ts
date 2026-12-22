import { getCollection } from 'astro:content';
import { marked } from 'marked';
import { choicesOf, parseSteps } from './lessonFile';
import type { LessonInfo } from './lessons';
import { TASKS } from './tasks';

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
  return out.sort((a, b) => a.data.phase - b.data.phase || a.data.order - b.data.order);
}
export async function lessonList(): Promise<LessonInfo[]> {
  return (await allLessons()).map(({ id, data: d, choices, exercises }) => ({ id, title: d.title, phase: d.phase, order: d.order, mainTask: d.mainTask, minutes: d.minutes, summary: d.summary, needs: d.needs, note: d.note, exercises, cards: choices.map((c) => `${id}/${c.id}`) }));
}
export const html = (md: string) => marked.parse(md, { async: false, gfm: true });
