import { useEffect, useMemo, useRef, useState } from 'react';
import { NGUONG, raDe, type DeThi } from '../lib/kiemTra';
import { THE_CODE } from '../lib/progress';
import type { TaskSpec } from '../lib/types';
import { store, useProgress } from '../lib/useProgress';
import CodeLab from './CodeLab';
import { Rich } from './rich';

interface Nhap { hat: number; chon: Record<string, string>; code: Record<string, boolean>; nop?: boolean }
type The = { id: string; title: string; href: string; q: string; code?: string; options?: DeThi['cau'][number]['options']; task?: TaskSpec };
/** Thẻ ôn của một bài đổi thành đề của riêng bài đó */
const tuBai = (id: string, ds: The[]): DeThi => ({
  bai: ds.slice(0, 1).map((c) => ({ id, title: c.title, href: c.href })),
  cau: ds.filter((c) => c.options && /\/(kt|loi|vi-sao)/.test(c.id)).map((c) => ({ id: c.id, bai: id, q: c.q, code: c.code, options: c.options! })),
  code: ds.filter((c) => c.task).map((c) => ({ bai: id, task: c.task! })),
});

/** Bài kiểm tra cuối phase, cũng dùng để chứng minh đã biết rồi mà bỏ qua. Không có `phase` thì là thử vượt một bài, mã bài nằm sau dấu # của địa chỉ */
export default function KiemTra({ phase, src, home }: { phase?: number; src: string; home: string }) {
  const p = useProgress(), [de, setDe] = useState<DeThi | null>(null), [loi, setLoi] = useState(''), [bai, setBai] = useState(''), [nhap, setNhap] = useState<Nhap | null>(null);
  const dau = useRef<HTMLHeadingElement>(null), key = `tang-duoi:thi:${phase ? `phase-${phase}` : bai}`, soCau = phase ? 10 : 4, soCode = phase ? 2 : 1;
  const tai = async () => {
    setLoi(''); const id = phase ? '' : decodeURIComponent(location.hash.slice(1)); setBai(id);
    if (!phase && !/^[a-z0-9-]+$/.test(id)) { setLoi('Chưa chọn bài nào. Mở một bài ở bản đồ học rồi bấm "Tôi biết bài này rồi".'); return; }
    try { const r = await fetch(phase ? src : `${src}${id}.json`); if (!r.ok) throw 0; const j = await r.json(); setDe(phase ? j : tuBai(id, j)); } catch { setLoi('Không tải được đề. Kiểm tra mạng rồi tải lại trang.'); }
    try { const v = JSON.parse(localStorage.getItem(`tang-duoi:thi:${phase ? `phase-${phase}` : id}`) ?? 'null'); if (v && typeof v.hat === 'number') setNhap(v); } catch { /* bản nháp hỏng thì làm đề mới */ }
  };
  useEffect(() => { void tai(); const f = () => location.reload(); addEventListener('hashchange', f); return () => removeEventListener('hashchange', f); }, []);
  const ghi = (n: Nhap | null) => { setNhap(n); try { if (n && !n.nop) localStorage.setItem(key, JSON.stringify(n)); else localStorage.removeItem(key); } catch { /* trình duyệt chặn lưu */ } };
  const hat = nhap?.hat;
  // Đề chỉ phụ thuộc hạt giống, nên các bài đã làm được lấy tại lúc ra đề
  const deBai = useMemo(() => (de && hat !== undefined ? raDe(de, hat, soCau, soCode, phase ? new Set(de.code.filter((x) => (store.get().lessons[x.bai]?.tasks[x.task.id]?.at ?? Infinity) < hat && store.get().lessons[x.bai]?.tasks[x.task.id]?.passed).map((x) => x.task.id)) : undefined) : null), [de, hat]);
  if (loi) return <p className="problem" role="alert">{loi}</p>;
  if (!de) return <p className="soft">Đang mở đề</p>;
  const ten = new Map(de.bai.map((b) => [b.id, b])), cu = phase ? p.thi?.[phase] : undefined, phut = phase ? 40 : 15;

  if (!nhap || !deBai) return (
    <div className="thi-mo">
      {!phase && <h2 ref={dau} tabIndex={-1}>{de.bai[0]?.title}</h2>}
      <p className="lead">{phase ? `10 câu hỏi rút ngẫu nhiên từ ${de.bai.length} bài và 2 bài code. Khoảng ${phut} phút.` : `${Math.min(soCau, de.cau.length)} câu hỏi và bài code chính của bài. Khoảng ${phut} phút.`}</p>
      <ul className="thi-luat"><li>Không có gợi ý, không có lời giải, làm xong mới biết câu nào sai.</li><li>Đạt khi đúng ít nhất {Math.round(NGUONG * 100)}% câu hỏi và qua hết test của bài code.</li>
        {phase ? <><li>Đã học xong phase: dùng để biết còn hổng chỗ nào.</li><li>Đã biết phần này từ trước: đạt thì đánh dấu được cả phase là đã biết, khỏi học lại từng bài.</li></> : <li>Đạt thì bài này được tính là đã biết. Các câu và bài code vẫn quay lại ở trang Ôn tập để chắc là bạn nhớ lâu.</li>}
        <li>Chưa đạt cũng không mất gì. Lần sau là đề khác.</li></ul>
      {cu && <p>Lần gần nhất: đúng {cu.dung}/{cu.cau} câu, qua {cu.code}/{cu.bai} bài code. {cu.ok ? 'Bạn đã từng đạt.' : 'Chưa đạt lần nào.'}</p>}
      <p className="row"><button type="button" className="btn-main big" onClick={() => { ghi({ hat: Date.now(), chon: {}, code: {} }); setTimeout(() => { scrollTo({ top: 0 }); dau.current?.focus(); }); }}>Bắt đầu làm</button><a href={home}>Về bản đồ</a></p>
    </div>
  );

  const { cau, code } = deBai, dung = cau.filter((c) => c.options.find((o) => o.t === nhap.chon[c.id])?.ok), qua = code.filter((x) => nhap.code[x.task.id]);
  const conCau = cau.filter((c) => !nhap.chon[c.id]).length, conCode = code.length - qua.length, dat = dung.length >= cau.length * NGUONG && !conCode;
  const nop = () => {
    ghi({ ...nhap, nop: true });
    if (phase) store.thi(String(phase), { dung: dung.length, cau: cau.length, code: qua.length, bai: code.length, ok: dat });
    else if (dat) { store.biet([bai]); store.themThe(bai, THE_CODE); }
    // Câu đã trả lời thành thẻ ôn, như khi học trong bài
    for (const c of cau) { const [l, k] = c.id.split('/'); if (nhap.chon[c.id]) store.themThe(l, k, dung.includes(c)); }
    setTimeout(() => { scrollTo({ top: 0 }); dau.current?.focus(); });
  };

  if (nhap.nop) {
    const sai = cau.filter((c) => !dung.includes(c)), hong = [...new Set([...sai.map((c) => c.bai), ...code.filter((x) => !nhap.code[x.task.id]).map((x) => x.bai)])];
    const chua = de.bai.filter((b) => !p.lessons[b.id]?.biet && !Object.values(p.lessons[b.id]?.tasks ?? {}).some((t) => t.passed));
    return (
      <div className="thi-kq">
        <h2 ref={dau} tabIndex={-1}>{dat ? 'Đạt' : 'Chưa đạt'}: đúng {dung.length}/{cau.length} câu, qua {qua.length}/{code.length} bài code</h2>
        {dat ? <p>{phase ? 'Bạn dùng được phần này mà không cần gợi ý.' : 'Bài này đã được tính là biết rồi. Vài ngày nữa bài code sẽ quay lại ở trang Ôn tập.'}</p> : <p>Cần đúng ít nhất {Math.ceil(cau.length * NGUONG)}/{cau.length} câu và qua hết bài code. {hong.length > 0 && 'Các bài bên dưới là chỗ nên xem lại trước.'}</p>}
        {phase && dat && chua.length > 0 && <p className="thi-biet"><button type="button" className="btn-main" onClick={() => store.biet(chua.map((b) => b.id))}>Đánh dấu {chua.length} bài chưa học của phase này là đã biết</button><span className="soft">Bạn vẫn mở lại từng bài được bất cứ lúc nào.</span></p>}
        {hong.length > 0 && <><h3>Nên xem lại</h3><ul>{hong.map((b) => <li key={b}><a href={ten.get(b)!.href}>{ten.get(b)!.title}</a></li>)}</ul></>}
        {sai.length > 0 && <><h3>Các câu chưa đúng</h3>{sai.map((c) => <article key={c.id} className="thi-sai"><p><b><Rich text={c.q} /></b></p>{c.code && <pre className="code-static">{c.code}</pre>}
          <p className="soft">{nhap.chon[c.id] ? <>Bạn chọn: <Rich text={nhap.chon[c.id]} />. <Rich text={c.options.find((o) => o.t === nhap.chon[c.id])!.why} /></> : 'Bạn chưa trả lời.'}</p>
          <p>Đáp án: <Rich text={c.options.find((o) => o.ok)!.t} />. <Rich text={c.options.find((o) => o.ok)!.why} /></p></article>)}</>}
        <p className="row"><button type="button" className={dat ? 'btn-quiet' : 'btn-main'} onClick={() => ghi(null)}>Làm đề khác</button><a href={dat ? home : ten.get(hong[0])?.href ?? home}>{dat ? 'Về bản đồ' : `Học lại ${ten.get(hong[0])?.title ?? ''}`}</a></p>
      </div>
    );
  }
  return (
    <div className="thi-lam">
      <h2 ref={dau} tabIndex={-1}>Phần 1: {cau.length} câu hỏi</h2>
      {cau.map((c, i) => (
        <fieldset key={c.id} className="choice"><legend><span className="so-thu">{i + 1}.</span> <Rich text={c.q} /></legend>
          {c.code && <pre className="code-static">{c.code}</pre>}
          <div className="choice-options">{c.options.map((o) => <label key={o.t}><input type="radio" name={c.id} checked={nhap.chon[c.id] === o.t} onChange={() => ghi({ ...nhap, chon: { ...nhap.chon, [c.id]: o.t } })} /><span><Rich text={o.t} /></span></label>)}</div>
        </fieldset>
      ))}
      <h2>Phần 2: {code.length === 1 ? 'bài code' : `${code.length} bài code`}</h2>
      {code.map(({ task }, i) => <section key={task.id} className="thi-code"><h3>{code.length > 1 && `${i + 1}. `}{task.title}{nhap.code[task.id] && <span className="ok"> đã qua</span>}</h3>
        <CodeLab task={task} onDone={(ok) => { if (ok) setNhap((n) => { const m = n && { ...n, code: { ...n.code, [task.id]: true } }; if (m) ghi(m); return m; }); }} /></section>)}
      <div className="thi-nop"><p role="status">{conCau || conCode ? `Còn ${[conCau && `${conCau} câu chưa chọn`, conCode && `${conCode} bài code chưa qua`].filter(Boolean).join(', ')}.` : 'Đã làm hết. Xem lại một lượt rồi nộp.'}</p><button type="button" className="btn-main" onClick={nop}>{conCau || conCode ? 'Nộp luôn' : 'Nộp cả đề'}</button></div>
    </div>
  );
}
