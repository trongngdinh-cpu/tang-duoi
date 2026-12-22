import { useMemo, useState } from 'react';
import { loopFrames } from '../lib/algos/eventLoop';
import { Narration, Stage, Transport, usePlayer } from './Player';

export default function AsyncLab() {
  const [text, setText] = useState('1.0, 2.0, 1.5');
  const [together, setTogether] = useState(false);
  const waits = useMemo(() => { const w = text.split(/[,;\s]+/).map(Number).filter((n) => n > 0 && n <= 5).slice(0, 5).map((n) => Math.round(n * 10)); return w.length ? w : [10]; }, [text]);
  const frames = useMemo(() => loopFrames(waits, together), [waits, together]);
  const p = usePlayer(frames), f = p.frame, end = Math.max(loopFrames(waits, false).at(-1)!.t, 1);
  return (
    <Stage label="Minh họa event loop" onKeyDown={p.onKeyDown}>
      <div className="stage-data">
        <div className="field grow"><label htmlFor="aw">Thời gian chờ mạng của mỗi việc, tính bằng giây</label><input id="aw" className="mono" value={text} onChange={(e) => setText(e.target.value)} /></div>
        <div className="presets" role="group" aria-label="Cách chạy"><button type="button" className="btn-line slim" aria-pressed={!together} onClick={() => setTogether(false)}>Lần lượt</button><button type="button" className="btn-line slim" aria-pressed={together} onClick={() => setTogether(true)}>asyncio.gather</button></div>
      </div>
      <div className="stage-body"><div className="stage-view">
        <div className="gantt">{waits.map((w, k) => (
          <div key={k}><b className="mono">Việc {'ABCDEF'[k]}</b><div>{f.bars.filter((b) => b.task === k).map((b, i) => <span key={i} className={b.kind} style={{ left: `${(b.from / end) * 100}%`, width: `${((Math.min(b.to, Math.max(f.t, b.from)) - b.from) / end) * 100}%` }} />)}</div><small>{f.state[k]}</small></div>
        ))}<p className="gantt-now mono">{(f.t / 10).toFixed(1)} giây</p></div>
        <p className="stage-caption"><span className="key run" /> luồng đang làm việc này <span className="key wait" /> chờ mạng, không tốn CPU</p>
      </div></div>
      <Narration p={p} /><Transport p={p} id="aio" />
    </Stage>
  );
}
