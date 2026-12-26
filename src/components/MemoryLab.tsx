import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { runPython } from '../lib/py/client';
import type { BaseFrame } from '../lib/types';
import { Dock, Stage, usePlayer } from './Player';

type Ref = { v?: string; r?: number };
interface Obj { t: string; name?: string; items?: Ref[]; keys?: [string, Ref][]; attrs?: [string, Ref][]; more?: number }
interface MemFrame extends BaseFrame { kind: string; line: number; ran: number; calls: { name: string; line: number; vars: [string, Ref][] }[]; heap: Record<string, Obj>; out: string; value?: Ref | null }
interface Trace { source: string[]; frames: MemFrame[]; error: string | null }
export interface Sample { name: string; source: string; trace: Trace }

const files = import.meta.glob<{ default: Sample[][] }>('../data/mem/*.json');

const Val = ({ r, from }: { r: Ref; from: string }) => (r.r ? <span className="ptr" data-from={from} data-to={r.r}>#{r.r}<i aria-hidden="true" /></span> : <span className="prim">{r.v}</span>);

function Box({ n, o, old }: { n: string; o: Obj; old?: Obj }) {
  const changed = !!old && JSON.stringify(old) !== JSON.stringify(o);
  const rows = o.keys ?? o.attrs;
  return (
    <div className={`obj ${changed ? 'moved' : ''}`} data-obj={n}>
      <p><b>#{n}</b> {o.t}{o.name ? ` ${o.name}` : ''}</p>
      {o.items && (o.items.length === 0 ? <span className="stage-empty">rỗng</span> : (
        <div className="obj-row">{o.items.map((r, i) => <span key={i}>{(o.t === 'list' || o.t === 'tuple') && <small>{i}</small>}<Val r={r} from={`o${n}-${i}`} /></span>)}{!!o.more && <span className="stage-empty">+{o.more}</span>}</div>
      ))}
      {rows && rows.length === 0 && o.keys && <span className="stage-empty">rỗng</span>}
      {rows && rows.length > 0 && <dl>{rows.map(([k, r], i) => <div key={k}><dt>{k}</dt><dd><Val r={r} from={`o${n}-${i}`} /></dd></div>)}{!!o.more && <div className="stage-empty">+{o.more}</div>}</dl>}
    </div>
  );
}

/** Vẽ mũi tên từ mỗi chỗ trỏ tới object, đo theo vị trí thật trên màn hình */
function Arrows({ frame }: { frame: MemFrame }) {
  const svg = useRef<SVGSVGElement>(null);
  const [paths, setPaths] = useState<string[]>([]);
  useLayoutEffect(() => {
    const box = svg.current!.parentElement!;
    const draw = () => {
      const o = box.getBoundingClientRect();
      setPaths([...box.querySelectorAll<HTMLElement>('.ptr')].flatMap((p) => {
        const target = box.querySelector<HTMLElement>(`[data-obj="${p.dataset.to}"]`);
        if (!target) return [];
        const a = p.querySelector('i')!.getBoundingClientRect(), b = target.getBoundingClientRect();
        const x1 = a.left + a.width / 2 - o.left, y1 = a.top + a.height / 2 - o.top;
        const inside = !!p.closest('.obj'), under = inside || b.left < a.right;
        const x2 = under ? Math.min(Math.max(x1, b.left - o.left + 14), b.right - o.left - 14) : b.left - o.left, y2 = under ? (b.top > a.top ? b.top : b.bottom) - o.top : b.top - o.top + 16;
        const bend = Math.max(18, Math.abs(under ? y2 - y1 : x2 - x1) * 0.45);
        return [under ? `M${x1} ${y1}C${x1} ${y1 + (y2 > y1 ? bend : -bend)} ${x2} ${y2 - (y2 > y1 ? bend : -bend)} ${x2} ${y2}` : `M${x1} ${y1}C${x1 + bend} ${y1} ${x2 - bend} ${y2} ${x2} ${y2}`];
      }));
    };
    draw();
    const ro = new ResizeObserver(draw);
    ro.observe(box);
    return () => ro.disconnect();
  }, [frame]);
  return (
    <svg ref={svg} className="arrows" aria-hidden="true">
      <defs><marker id="mem-tip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" /></marker></defs>
      {paths.map((d, i) => <path key={i} d={d} markerEnd="url(#mem-tip)" />)}
    </svg>
  );
}

function View({ sample, custom }: { sample: Sample; custom: boolean }) {
  const { trace } = sample;
  const frames = useMemo(() => trace.frames, [trace]);
  const p = usePlayer(frames), f = p.frame, before = p.at > 0 ? frames[p.at - 1] : undefined;
  const code = useRef<HTMLOListElement>(null);
  useEffect(() => {
    const box = code.current, row = box?.querySelector<HTMLElement>('.now');
    if (box && row && box.scrollHeight > box.clientHeight) box.scrollTop = row.offsetTop - box.clientHeight / 2;
  }, [f]);
  const old = (c: number, k: string) => before?.calls[c]?.vars.find(([n]) => n === k)?.[1];
  const objects = Object.entries(f.heap).filter(([, o]) => o);
  return (
    <div onKeyDown={p.onKeyDown} className="lab-inner">
      <h2 className="sr">Từng bước trong bộ nhớ</h2>
      <div className="mem">
        <div className="mem-code"><h3>{custom ? 'Code của bạn' : 'Code'}</h3>
          <ol className="lines code num" ref={code} tabIndex={0} aria-label="Code đang chạy">{trace.source.map((s, k) => <li key={k} className={f.line === k + 1 ? 'now' : f.ran === k + 1 ? 'ran' : ''}>{s || ' '}</li>)}</ol>
          <h3>Kết quả in ra</h3><pre className="out">{f.out || ' '}</pre>
        </div>
        <div className="mem-map">
          <div className="mem-calls"><h3>Tên</h3>{f.calls.map((c, i) => (
            <div key={i} className={`call ${i === f.calls.length - 1 ? 'cur' : ''}`}><p>{c.name}</p>
              {c.vars.length === 0 ? <span className="stage-empty">chưa có tên nào</span> : <dl>{c.vars.map(([k, r]) => <div key={k} className={before && JSON.stringify(old(i, k)) !== JSON.stringify(r) ? 'moved' : ''}><dt>{k}</dt><dd><Val r={r} from={`c${i}-${k}`} /></dd></div>)}</dl>}
              {f.kind === 'return' && i === f.calls.length - 1 && f.value && <p className="ret">trả về <Val r={f.value} from="ret" /></p>}
            </div>
          ))}</div>
          <div className="mem-heap"><h3>Object trong bộ nhớ</h3>{objects.length === 0 ? <span className="stage-empty">chưa có list, dict hay object nào</span> : objects.map(([n, o]) => <Box key={n} n={n} o={o} old={before?.heap[n]} />)}</div>
          <Arrows frame={f} />
        </div>
      </div>
      <Dock p={p} id="mem" />
    </div>
  );
}

/** Minh họa bộ nhớ: chạy code thật từng dòng, thấy tên nào trỏ tới đâu, hàm nào đang gọi hàm nào */
export default function MemoryLab({ lesson, index = 0, count }: { lesson: string; index?: number; count: number }) {
  const [samples, setSamples] = useState<Sample[] | null>(null);
  const [at, setAt] = useState(0);
  const [own, setOwn] = useState<Sample | null>(null);
  const [editing, setEditing] = useState(false);
  const [code, setCode] = useState('');
  const [busy, setBusy] = useState('');
  const [error, setError] = useState('');
  useEffect(() => { files[`../data/mem/${lesson}.json`]?.().then((m) => setSamples(m.default[index])); }, [lesson, index]);
  const run = async () => {
    setError('');
    try {
      const source = code.replace(/\s+$/, '');
      const trace = await runPython<Trace>({ kind: 'mem', code: source }, (s) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang chạy'));
      if (trace.error) setError(trace.error); else { setOwn({ name: 'Code của bạn', source, trace }); setEditing(false); }
    } catch { setError('Không chạy được. Thử code ngắn hơn, không dùng input().'); }
    setBusy('');
  };
  const sample = own ?? samples?.[at];
  return (
    <Stage label="Minh họa bộ nhớ" onKeyDown={() => {}}>
      <div className="stage-data">
        <div className="presets" role="group" aria-label="Chương trình mẫu">
          {(samples ?? Array.from({ length: count }, () => ({ name: '…' }))).map((s, i) => <button key={i} type="button" className="btn-line slim" aria-pressed={!own && i === at} onClick={() => { setAt(i); setOwn(null); setEditing(false); setError(''); }}>{s.name}</button>)}
          <button type="button" className="btn-line slim" aria-expanded={editing} aria-pressed={!!own} onClick={() => { if (!editing) setCode(sample?.source ?? ''); setEditing(!editing); }}>Dùng code của tôi</button>
        </div>
        {editing && <div className="own-code"><label htmlFor="mem-code">Tối đa 45 dòng, không dùng input()</label><textarea id="mem-code" className="mono" rows={8} spellCheck={false} autoCapitalize="off" value={code} onChange={(e) => setCode(e.target.value)} /><button type="button" className="btn-hot" disabled={!!busy} onClick={run}>{busy || 'Chạy từng dòng'}</button></div>}
        {error && <p className="stage-note bad" role="alert">{error}</p>}
      </div>
      {sample ? <View key={own ? 'own' + sample.source : at} sample={sample} custom={!!own} /> : <p className="stage-empty mem-wait">Đang mở minh họa</p>}
    </Stage>
  );
}
