import { useEffect, useMemo, useRef, useState } from 'react';
import data from '../data/traces.json';
import { runPython } from '../lib/py/client';
import type { BaseFrame } from '../lib/types';
import { Dock, Stage, usePlayer } from './Player';

interface VmFrame extends BaseFrame { phase: 'doc' | 'dich' | 'chay'; pc: number; line: number; shown: number; ran: number; stack: string[]; names: string[][]; changed: string; out: string; error: boolean }
interface Trace { version: string; source: string[]; ops: { op: string; arg: string; line: number }[]; frames: VmFrame[]; error: string | null }
const SAMPLES = data as unknown as { name: string; source: string; trace: Trace }[];
const PHASES = [['doc', 'Đọc file'], ['dich', 'Dịch ra bytecode'], ['chay', 'Máy ảo chạy']] as const;

export default function BytecodeLab() {
  const [trace, setTrace] = useState<Trace>(SAMPLES[0].trace);
  const [code, setCode] = useState(SAMPLES[0].source);
  const [editing, setEditing] = useState(false);
  const [busy, setBusy] = useState('');
  const [error, setError] = useState('');
  const frames = useMemo(() => trace.frames, [trace]);
  const p = usePlayer(frames);
  const f = p.frame;
  const list = useRef<HTMLOListElement>(null);

  useEffect(() => {
    const box = list.current, row = box?.querySelector<HTMLElement>('.now:last-of-type') ?? box?.querySelector<HTMLElement>('.now');
    if (box && row) box.scrollTop = row.offsetTop - box.clientHeight / 2;
  }, [f]);

  const load = (s: (typeof SAMPLES)[number]) => { setTrace(s.trace); setCode(s.source); setEditing(false); setError(''); };
  const compile = async () => {
    setError('');
    try {
      const t = await runPython<Trace>({ kind: 'trace', code: code.replace(/\s+$/, '') }, (s) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang dịch'));
      if (t.error) setError(t.error); else { setTrace(t); setEditing(false); }
    } catch { setError('Không chạy được. Tải lại trang rồi thử lần nữa.'); }
    setBusy('');
  };
  const isNow = (k: number) => (f.phase === 'chay' ? k === f.pc : f.phase === 'dich' && f.line > 0 && trace.ops[k].line === f.line);

  return (
    <Stage label="Minh họa Python chạy code" onKeyDown={p.onKeyDown}>
      <div className="stage-data">
        <div className="presets" role="group" aria-label="Chương trình mẫu">
          {SAMPLES.map((s) => <button key={s.name} type="button" className="btn-line slim" onClick={() => load(s)}>{s.name}</button>)}
          <button type="button" className="btn-line slim" aria-expanded={editing} onClick={() => setEditing(!editing)}>Dùng code của tôi</button>
        </div>
        {editing && (
          <div className="own-code">
            <label htmlFor="vm-code">Tối đa 12 dòng. Dùng được phép gán, + - * // % / và print.</label>
            <textarea id="vm-code" className="mono" rows={5} spellCheck={false} autoCapitalize="off" value={code} onChange={(e) => setCode(e.target.value)} />
            <button type="button" className="btn-hot" disabled={!!busy} onClick={compile}>{busy || 'Dịch code này'}</button>
          </div>
        )}
        {error && <p className="stage-note bad" role="alert">{error}</p>}
      </div>

      <ol className="phases">{PHASES.map(([k, name]) => <li key={k} className={f.phase === k ? 'now' : ''} aria-current={f.phase === k ? 'step' : undefined}>{name}</li>)}</ol>

      <h2 className="sr">Từng lệnh trong máy ảo</h2>
      <div className="vm">
        <div>
          <h3>Source code</h3>
          <ol className="lines code num">{trace.source.map((s, k) => <li key={k} className={f.line === k + 1 ? 'now' : ''}>{s || ' '}</li>)}</ol>
        </div>
        <div>
          <h3>Bytecode</h3>
          <ol className="ops" ref={list} tabIndex={0} aria-label="Danh sách lệnh bytecode">
            {f.shown === 0 && <li className="stage-empty">Chưa dịch</li>}
            {trace.ops.slice(0, f.shown).map((o, k) => <li key={k} className={`${isNow(k) ? 'now' : ''} ${f.phase === 'chay' && k < f.pc ? 'past' : ''}`}><span>{o.op}</span><span>{o.arg}</span></li>)}
          </ol>
        </div>
        <div className="machine">
          <h3>Stack</h3>
          <div className="stack">{f.stack.length === 0 ? <span className="stage-empty">trống</span> : f.stack.map((v, k) => <span key={k} className={k === f.stack.length - 1 ? 'top' : ''}>{v}</span>)}</div>
          <h3>Bảng tên</h3>
          {f.names.length === 0 ? <p className="names stage-empty">chưa có tên nào</p> : <dl className="names">{f.names.map(([k, v]) => <div key={k} className={k === f.changed ? 'moved' : ''}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>}
          <h3>Kết quả in ra</h3>
          <pre className="out">{f.out || ' '}</pre>
        </div>
      </div>
      <Dock p={p} id="vm" />
      <p className="stage-foot">Bytecode thật của CPython {trace.version}. Phiên bản khác có thể ra lệnh khác.</p>
    </Stage>
  );
}
