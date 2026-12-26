import { useState } from 'react';
import type { Giang } from '../lib/giang';
import { Rich } from './rich';

/** Code bên trái, lời giảng bên phải. Che lời giảng đi thì thành bài tập đọc code. */
export default function DocCode({ giang }: { giang: Giang[] }) {
  const [che, setChe] = useState(false), [mo, setMo] = useState<Set<number>>(new Set());
  return (
    <section className="doc-code" aria-label="Đọc code từng dòng">
      <header><p className="doc-code-ten">Đọc code từng dòng</p><label><input type="checkbox" checked={che} onChange={(e) => { setChe(e.target.checked); setMo(new Set()); }} />Che lời giảng, tôi tự giảng trước</label></header>
      <ol>{giang.map((g, k) => <li key={g.tu}>
        <pre className={g.dong.length > 1 ? 'nhieu' : undefined}>{g.dong.map((d, i) => <span key={i} className={i === g.moc ? 'moc' : undefined}><i>{g.tu + i}</i>{d || ' '}</span>)}</pre>
        {che && !mo.has(k) ? <button type="button" className="btn-quiet" onClick={() => setMo(new Set(mo).add(k))}>Xem lời giảng dòng {g.tu}{g.dong.length > 1 && ` tới ${g.tu + g.dong.length - 1}`}</button> : <p>{g.dong.length > 1 && <><b>Dòng {g.tu + g.moc}.</b> </>}<Rich text={g.loi} /></p>}
      </li>)}</ol>
    </section>
  );
}
