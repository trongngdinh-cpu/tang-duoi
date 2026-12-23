import { allLessons } from '../../lib/content';
import { stepUrl } from '../../lib/lessons';
import { THE_CODE, THE_KE } from '../../lib/progress';
import { TASKS } from '../../lib/tasks';
/** Thẻ ôn của từng bài: trắc nghiệm, viết lại code chính, kể lại bằng lời. Trang Ôn tập chỉ tải bài nào có thẻ tới hạn */
export async function getStaticPaths() {
  return (await allLessons()).map((l) => {
    const chung = { title: l.data.title, href: stepUrl(l.id, 1) }, ke = l.steps.flatMap((s) => s.blocks).find((b) => b.type === 'giaithich'), task = TASKS[l.data.mainTask];
    return { params: { lesson: l.id }, props: { cards: [
      ...l.choices.map((c) => ({ ...chung, id: `${l.id}/${c.id}`, q: c.q, code: c.code, options: c.options })),
      ...(ke?.type === 'giaithich' ? [{ ...chung, id: `${l.id}/${THE_KE}`, q: ke.q, points: ke.points }] : []),
      ...(task ? [{ ...chung, id: `${l.id}/${THE_CODE}`, q: task.title, task }] : []),
    ] } };
  });
}
export const GET = ({ props }: { props: { cards: unknown[] } }) => new Response(JSON.stringify(props.cards), { headers: { 'content-type': 'application/json' } });
