import { useEffect, useMemo, useRef, useState } from 'react';
import { pretty, unfold, type AlgoData, type AlgoRun } from '../lib/algoTypes';
import { canOpenSolution } from '../lib/progress';
import { runPython } from '../lib/py/client';
import { useTask } from '../lib/useProgress';
import { AlgoView } from './AlgoViews';
import Growth from './Growth';
import { Narration, Stage, Transport, usePlayer } from './Player';

const files = import.meta.glob<{ default: AlgoData[][] }>('../data/algo/*.json');
function View({ data, run, lock, lesson, id }: { data: AlgoData; run: AlgoRun; lock?: string; lesson: string; id: string }) {
  const frames = useMemo(() => unfold(run.frames), [run]), p = usePlayer(frames), f = p.frame;
  const locked = !canOpenSolution(useTask(lesson, lock ?? '')) && !!lock, words = data.steps.length > 0;
  const [tab, setTab] = useState<'steps' | 'python'>(words && lock ? 'steps' : 'python');
  const now = data.steps.reduce((a, s, i) => (s[0] <= f.line ? i : a), -1), box = useRef<HTMLOListElement>(null);
  useEffect(() => { const b = box.current, r = b?.querySelector<HTMLElement>('.now'); if (b && r && b.scrollHeight > b.clientHeight) b.scrollTop = r.offsetTop - b.clientHeight / 2; }, [f, tab]);
  const counts = Object.entries(f.counts);
  return (
    <div onKeyDown={p.onKeyDown} className="lab-inner">
      <div className="stage-body">
        <div className="stage-view views">{data.spec.views.map((s, i) => <AlgoView key={i} spec={s} v={f.views[i]} id={`${id}-${i}`} />)}</div>
        <div className="stage-side">
          {words && <div className="tabs" role="tablist" aria-label="Cách xem các bước">{(['steps', 'python'] as const).map((t) => <button key={t} type="button" role="tab" id={`${id}-t-${t}`} aria-selected={tab === t} aria-controls={`${id}-panel`} onClick={() => setTab(t)}>{t === 'steps' ? 'Các bước' : 'Python'}</button>)}</div>}
          <div role={words ? 'tabpanel' : undefined} id={`${id}-panel`} aria-labelledby={words ? `${id}-t-${tab}` : undefined}>
            {tab === 'steps' ? <ol className="lines" ref={box}>{data.steps.map(([, d, s], k) => <li key={k} className={`${d > 1 ? 'in' : ''} ${k === now ? 'now' : ''}`} aria-current={k === now ? 'step' : undefined}>{s}</li>)}</ol>
              : locked ? <p className="locked">Bản Python chính là lời giải của bước 5. Nó mở khi bạn đã nộp một lần thử và viết ra cách nghĩ.</p>
              : <ol className="lines code num algo-code" ref={box} tabIndex={0} aria-label="Code đang chạy">{data.code.slice(data.skip).map((s, k) => <li key={k} className={f.line === k + 1 + data.skip ? 'now' : ''}>{s || ' '}</li>)}</ol>}
          </div>
          {(f.vars.length > 0 || counts.length > 0) && <dl className="vars">{f.vars.map(([k, v]) => <div key={k}><dt>{k}</dt><dd className={v.length > 9 ? 'long' : ''}>{v}</dd></div>)}{counts.map(([k, v]) => <div key={k} className="hot"><dt>{k}</dt><dd>{v}</dd></div>)}</dl>}
        </div>
      </div>
      <Narration p={p} />
      <Transport p={p} id={id} />
    </div>
  );
}

/** Minh họa dùng chung cho mọi thuật toán. Dữ liệu mẫu đã chạy sẵn lúc dựng web, dữ liệu tự nhập thì chạy ngay trong trang. */
export default function AlgoLab({ lesson, index = 0, names, lock }: { lesson: string; index?: number; names: string[]; lock?: string }) {
  const [all, setAll] = useState<AlgoData[] | null>(null), [prog, setProg] = useState(0), [preset, setPreset] = useState(0), [own, setOwn] = useState<AlgoRun | null>(null), [texts, setTexts] = useState<Record<string, string>>({}), [busy, setBusy] = useState(''), [error, setError] = useState('');
  useEffect(() => { files[`../data/algo/${lesson}.json`]?.().then((m) => setAll(m.default[index])); }, [lesson, index]);
  const d = all?.[prog], keys = Object.keys(d?.spec.inputs ?? {}), id = `al${index}`;
  const load = (g: number, k: number) => { setProg(g); setPreset(k); setOwn(null); setError(''); const s = all![g].spec; setTexts(Object.fromEntries(Object.entries(s.inputs).map(([n, v]) => [n, pretty(s.presets[k].set[n] ?? v)]))); };
  useEffect(() => { if (all) load(0, 0); }, [all]);
  const go = async () => {
    setError('');
    try {
      const r = await runPython<AlgoRun>({ kind: 'algo', spec: JSON.stringify(d!.spec), texts: JSON.stringify(texts) }, (s) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang chạy'));
      if (r.error || !r.frames.length) setError(r.error ?? 'Dữ liệu này không tạo ra bước nào.'); else { setOwn(r); setPreset(-1); }
    } catch { setError('Không chạy được dữ liệu này. Thử dữ liệu ngắn hơn.'); }
    setBusy('');
  };
  const run = own ?? d?.runs[Math.max(0, preset)], last = run?.frames.at(-1), size = d && keys.length ? texts[keys[0]]?.split(',').filter((x) => x.trim()).length ?? 0 : 0;
  return (
    <>
      <Stage label={`Minh họa ${names[prog]}`} onKeyDown={() => {}}>
        <div className="stage-data">
          {names.length > 1 && <div className="presets" role="group" aria-label="Chương trình">{names.map((n, i) => <button key={n} type="button" className="btn-line slim" aria-pressed={i === prog} onClick={() => all && load(i, 0)}>{n}</button>)}</div>}
          {keys.map((k) => <div key={k} className={`field ${/^-?[\d.]+$/.test(d!.spec.inputs[k]) || /^".{0,8}"$/.test(d!.spec.inputs[k]) ? 'small' : 'grow'}`}><label htmlFor={`${id}-${k}`}>{d!.spec.labels[k]}</label><input id={`${id}-${k}`} className="mono" autoComplete="off" autoCapitalize="off" spellCheck={false} value={texts[k] ?? ''} onChange={(e) => setTexts({ ...texts, [k]: e.target.value })} onKeyDown={(e) => { if (e.key === 'Enter') go(); }} /></div>)}
          {keys.length > 0 && <button type="button" className="btn-line" disabled={!!busy} onClick={go}>{busy || 'Dùng dữ liệu này'}</button>}
          {d && d.spec.presets.length > 1 && <div className="presets" role="group" aria-label="Dữ liệu mẫu">{d.spec.presets.map((x, i) => <button key={x.name} type="button" className="btn-line slim" aria-pressed={i === preset} onClick={() => load(prog, i)}>{x.name}</button>)}</div>}
          {error && <p className="stage-note bad" role="alert">{error}</p>}
        </div>
        {d && run ? <View key={`${prog}-${preset}-${own ? JSON.stringify(texts) : ''}`} data={d} run={run} lock={prog === 0 ? lock : undefined} lesson={lesson} id={id} /> : <p className="stage-empty mem-wait">Đang mở minh họa</p>}
      </Stage>
      {d?.growth && d.growth.length > 1 && <Growth points={d.growth} now={last && size ? [size, Object.values(last.counts).reduce((a, b) => a + b, 0)] : undefined} />}
    </>
  );
}
