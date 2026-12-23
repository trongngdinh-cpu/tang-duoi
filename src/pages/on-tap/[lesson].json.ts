import { allLessons } from '../../lib/content';
import { stepUrl } from '../../lib/lessons';
/** Thẻ ôn của từng bài. Trang Ôn tập chỉ tải bài nào có thẻ tới hạn */
export async function getStaticPaths() {
  return (await allLessons()).filter((l) => l.choices.length).map((l) => ({ params: { lesson: l.id }, props: { cards: l.choices.map((c) => ({ id: `${l.id}/${c.id}`, title: l.data.title, href: stepUrl(l.id, 1), q: c.q, code: c.code, options: c.options })) } }));
}
export const GET = ({ props }: { props: { cards: unknown[] } }) => new Response(JSON.stringify(props.cards), { headers: { 'content-type': 'application/json' } });
