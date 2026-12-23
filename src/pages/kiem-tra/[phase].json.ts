import { allLessons } from '../../lib/content';
import { PHASES, stepUrl } from '../../lib/lessons';
import { TASKS } from '../../lib/tasks';
/** Kho câu hỏi và bài code của từng phase. Câu đoán mở đầu và câu nhắc bài cũ không đưa vào đề. */
export async function getStaticPaths() {
  const all = await allLessons();
  return PHASES.map((_, i) => {
    const mine = all.filter((l) => l.data.phase === i + 1);
    return { params: { phase: `phase-${i + 1}` }, props: { de: {
      bai: mine.map((l) => ({ id: l.id, title: l.data.title, href: stepUrl(l.id, 1) })),
      cau: mine.flatMap((l) => l.choices.filter((c) => /^(kt|loi|vi-sao)/.test(c.id)).map((c) => ({ id: `${l.id}/${c.id}`, bai: l.id, q: c.q, code: c.code, options: c.options }))),
      code: mine.flatMap((l) => l.exercises.filter((k) => TASKS[k]?.level === 'Vừa' && (TASKS[k].dong ?? 0) <= 20).map((k) => ({ bai: l.id, task: TASKS[k] }))),
    } } };
  });
}
export const GET = ({ props }: { props: { de: unknown } }) => new Response(JSON.stringify(props.de), { headers: { 'content-type': 'application/json' } });
