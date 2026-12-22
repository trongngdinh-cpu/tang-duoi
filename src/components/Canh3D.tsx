import { useEffect, useRef, useState, type KeyboardEvent, type PointerEvent, type ReactNode } from 'react';
import type { Canh } from './canh/khung';

/** Khung hiện cảnh 3D. Three.js chỉ tải khi cảnh sắp hiện ra, máy không chạy được 3D thì tự chuyển sang bản 2D. */
export default function Canh3D<S>({ tai, s, phang, label }: { tai: () => Promise<(c: HTMLCanvasElement) => Canh<S>>; s: S; phang: ReactNode; label: string }) {
  const [ba, setBa] = useState(true), [xong, setXong] = useState(false), [loi, setLoi] = useState(''), canvas = useRef<HTMLCanvasElement>(null), canh = useRef<Canh<S> | null>(null), nay = useRef(s), keo = useRef<[number, number] | null>(null);
  nay.current = s;
  useEffect(() => {
    const c = canvas.current; if (!ba || !c) return;
    let con = true;
    const io = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; io.disconnect();
      tai().then((lam) => { if (!con) return; canh.current = lam(c); canh.current.ve(nay.current); setXong(true); }).catch(() => { if (con) { setLoi('Máy này không mở được cảnh 3D nên đang hiện bản 2D.'); setBa(false); } }); }, { rootMargin: '300px' });
    io.observe(c);
    return () => { con = false; io.disconnect(); canh.current?.bo(); canh.current = null; setXong(false); };
  }, [ba]);
  useEffect(() => { canh.current?.ve(s); }, [s]);
  const down = (e: PointerEvent) => { keo.current = [e.clientX, e.clientY]; canvas.current!.setPointerCapture(e.pointerId); };
  const move = (e: PointerEvent) => { if (!keo.current) return; canh.current?.xoay((e.clientX - keo.current[0]) / 160, (e.clientY - keo.current[1]) / 160); keo.current = [e.clientX, e.clientY]; };
  const key = (e: KeyboardEvent) => { const k = ({ ArrowLeft: [-0.15, 0], ArrowRight: [0.15, 0], ArrowUp: [0, 0.12], ArrowDown: [0, -0.12] } as Record<string, number[]>)[e.key]; if (!k) return; e.preventDefault(); e.stopPropagation(); canh.current?.xoay(k[0], k[1]); };
  return (
    <div className="canh">
      {ba ? <div className="canh-khung"><canvas ref={canvas} tabIndex={0} role="img" aria-label={`${label}. Dùng phím mũi tên để xoay.`} onPointerDown={down} onPointerMove={move} onPointerUp={() => { keo.current = null; }} onPointerCancel={() => { keo.current = null; }} onKeyDown={key} data-ready={xong} />{!xong && <p className="stage-empty">Đang dựng cảnh 3D</p>}</div> : phang}
      <div className="canh-nut">
        <button type="button" className="btn-line slim" aria-pressed={ba} onClick={() => { setLoi(''); setBa(true); }}>3D</button>
        <button type="button" className="btn-line slim" aria-pressed={!ba} onClick={() => setBa(false)}>2D</button>
        {ba && <><button type="button" className="btn-line slim" aria-label="Phóng to" onClick={() => canh.current?.gan(0.82)}>+</button><button type="button" className="btn-line slim" aria-label="Thu nhỏ" onClick={() => canh.current?.gan(1.22)}>−</button><span className="stage-empty">Kéo để xoay</span></>}
        {loi && <span role="status">{loi}</span>}
      </div>
    </div>
  );
}
