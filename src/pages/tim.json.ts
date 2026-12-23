import { allBooks, allLessons, labList, projectList } from '../lib/content';
import { PHASES, STEPS, stepUrl, url } from '../lib/lessons';
import { TASKS } from '../lib/tasks';
import { TU_DIEN } from '../data/tu-dien';
import { plain, terms, type Entry } from '../lib/search';

const strip = (s: string) => s.replace(/[`*$\\]/g, '');
export async function GET() {
  const lessons = await allLessons(), out: Entry[] = [
    { kind: 'trang', title: 'Bản đồ học', sub: 'Mọi bài, xếp theo phase', href: url() },
    { kind: 'trang', title: 'Phòng thí nghiệm', sub: 'Mọi minh họa', href: url('thi-nghiem/') },
    { kind: 'trang', title: 'Ôn tập', sub: 'Thẻ tới hạn hôm nay', href: url('on-tap/') },
    { kind: 'trang', title: 'Tiến độ', sub: 'Việc nên làm tiếp, đồng bộ hai máy, xuất file', href: url('tien-do/') },
    { kind: 'trang', title: 'Kho sách', sub: 'Đọc cuốn nào, chương nào', href: url('sach/') },
    { kind: 'trang', title: 'Từ điển thuật ngữ', sub: 'Mỗi từ một hai câu, kèm bài dạy kỹ', href: url('tu-dien/') },
    { kind: 'trang', title: 'Tin mới', sub: 'Tin AI mỗi ngày', href: url('tin-moi/') },
  ];
  for (const t of TU_DIEN) out.push({ kind: 'tu', title: t.ten, sub: t.nghia, href: url(`tu-dien/#${t.ma}`), more: t.khac.join(', ') });
  for (const l of lessons) out.push({ kind: 'bai', id: l.id, title: l.data.title, sub: `Phase ${l.data.phase}: ${PHASES[l.data.phase - 1]}`, href: stepUrl(l.id, 1), more: `${l.data.pattern}. ${l.data.summary}` });
  // Tên bước chung chung như "Lỗi hay gặp" có ở rất nhiều bài, tìm ra cũng không biết là bài nào
  const often = new Map<string, number>(); for (const l of lessons) for (const s of l.steps) { const k = plain(strip(s.title)); often.set(k, (often.get(k) ?? 0) + 1); }
  const common = new Set([...STEPS.map((s) => plain(s.name)), ...[...often].filter(([, n]) => n > 3).map(([k]) => k)]);
  for (const l of lessons) {
    // Một cụm chỉ dẫn tới chỗ đầu tiên nói về nó trong bài
    const seen = new Set([plain(l.data.title)]);
    for (const s of l.steps) {
      const found = [strip(s.title), ...s.blocks.flatMap((b) => (b.type === 'md' ? terms(b.text) : b.type === 'code' ? [TASKS[b.task].title] : b.type === 'baitap' ? b.ids.flatMap((i) => TASKS[i]?.title ?? []) : []))];
      for (const t of found) { const k = plain(t); if (k.length < 2 || seen.has(k) || common.has(k)) continue; seen.add(k); out.push({ kind: 'buoc', title: t, sub: `${l.data.title}, bước ${s.step}: ${STEPS[s.step - 1].name}`, href: stepUrl(l.id, s.step) }); }
    }
  }
  for (const p of await projectList()) out.push({ kind: 'project', title: p.title, sub: `Cuối phase ${p.phase}, ${p.hours}`, href: url(`du-an/${p.id}/`), more: p.summary });
  for (const x of await labList()) if (x.href.includes('/thi-nghiem/')) out.push({ kind: 'thi-nghiem', title: x.title, sub: `Phòng thí nghiệm, phase ${x.phase}`, href: x.href, more: `${x.pattern} ${x.text}` });
  for (const b of await allBooks()) out.push({ kind: 'sach', title: b.title, sub: `${b.author}, ${b.verdict}`, href: url(`sach/#phase-${b.main[0] ?? b.read[0].phase}`), more: b.free ? 'miễn phí' : '' });
  return new Response(JSON.stringify(out), { headers: { 'content-type': 'application/json' } });
}
