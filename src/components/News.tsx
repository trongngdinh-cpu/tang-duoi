import { useEffect, useState } from 'react';
import { parseNews, type Kind, type NewsFile, type NewsItem } from '../lib/news';
import { PHASES } from '../lib/lessons';
import { useProgress } from '../lib/useProgress';
import { Loc } from './Loc';
const KIND: Record<Kind, string> = { paper: 'Paper', lab: 'Bài viết', release: 'Phiên bản mới', video: 'Video' };
type Pick = 'all' | 'now' | Kind;
const show = (d: string) => d.split('-').reverse().join('/');
/** Tin lấy từ nhánh "tin" của repo. Không lấy được thì dùng bản đi kèm lúc dựng web. */
export default function News({ fallback, src, phases }: { fallback: NewsFile; src: string; phases: Record<string, number> }) {
  const p = useProgress();
  const [file, setFile] = useState(fallback), [state, setState] = useState<'busy' | 'ok' | 'old'>('busy');
  useEffect(() => { fetch(src, { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : Promise.reject())).then((x) => { const n = parseNews(x); if (!n) throw 0; setFile(n); setState('ok'); }).catch(() => setState('old')); }, [src]);
  const at = Math.max(1, ...Object.keys(p.lessons).map((l) => phases[l] ?? 0));
  const [pick, setPick] = useState<Pick>('all');
  const fits = (i: NewsItem, k: Pick) => k === 'all' || (k === 'now' ? i.phase <= at : i.kind === k);
  const all = file.days.flatMap((d) => d.items), n = (k: Pick) => all.filter((i) => fits(i, k)).length;
  const days = file.days.map((d) => ({ ...d, items: d.items.filter((i) => fits(i, pick)) })).filter((d) => d.items.length);
  const late = file.updated && Date.now() - Date.parse(file.updated) > 3 * 86_400_000;
  return (
    <>
      <p className="soft" role="status">{!file.updated ? (state === 'busy' ? 'Đang tải tin mới.' : 'Chưa có bản tin nào.') : `Cập nhật ngày ${show(file.updated)}.`}{state === 'old' && ' Không tải được tin mới nhất, đây là bản lần trước.'}{late && state === 'ok' && ' Job lấy tin đang gặp trục trặc nên mấy ngày nay chưa có tin mới.'}</p>
      {all.length > 0 && <Loc label="Lọc tin" value={pick} onChange={setPick} options={[{ id: 'all', name: 'Tất cả', n: all.length }, { id: 'now', name: 'Nên xem lúc này', n: n('now') }, ...(Object.keys(KIND) as Kind[]).map((k) => ({ id: k, name: KIND[k], n: n(k) }))]} />}
      {days.map((d) => (
        <section key={d.date} className="news-day"><h2>{show(d.date)}</h2>
          <ol>{d.items.map((i) => (
            <li key={i.url}><h3><a href={i.url}>{i.title}</a></h3><p className="soft">{KIND[i.kind]}, {i.source}</p><p lang={i.vi ? undefined : 'en'}>{i.what}</p>
              <p className="news-fit" data-now={i.phase <= at}>{i.phase <= at ? <b>Nên xem.</b> : <b>Chưa cần.</b>} {i.phase <= at ? `Liên quan Phase ${i.phase}: ${PHASES[i.phase - 1]}, phần bạn đã hoặc đang học.` : `Thuộc Phase ${i.phase}: ${PHASES[i.phase - 1]}. Để dành tới lúc đó.`}</p></li>
          ))}</ol></section>
      ))}
      {file.days.some((d) => d.items.some((i) => i.vi)) && <p className="soft">Câu tóm tắt tiếng Việt do AI viết từ phần giới thiệu của mỗi tin, có thể sai. Mở link gốc để chắc chắn.</p>}
    </>
  );
}
