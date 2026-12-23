import { useEffect, useMemo, useState, type CSSProperties } from 'react';
import { BS_STEPS, binarySearchFrames, parseNumbers, worstCompares } from '../lib/algos/binarySearch';
import { canOpenSolution } from '../lib/progress';
import { loadSolution } from '../lib/solutions';
import { useTask } from '../lib/useProgress';
import { Narration, Stage, Transport, usePlayer } from './Player';
import GrowthChart from './GrowthChart';

const SAMPLE = '3, 8, 12, 17, 21, 26, 34, 41, 47, 55, 63, 72';
const PRESETS = [['Mặc định', SAMPLE, '41'], ['Xấu nhất', SAMPLE, '72'], ['Không có', SAMPLE, '40'], ['Một ô', '7', '7'], ['Rỗng', '', '5'], ['Trùng nhau', '4, 4, 4, 4, 4, 9', '4']];
/** Dòng Python ứng với từng bước bằng lời */
const PY_LINES: Record<number, number[]> = { 1: [2], 3: [4], 4: [5, 6], 5: [7, 8], 6: [9, 10], 7: [11] };

export default function BinarySearchLab({ chart = true }: { chart?: boolean }) {
  const [text, setText] = useState(SAMPLE);
  const [target, setTarget] = useState('41');
  const [tab, setTab] = useState<'steps' | 'python'>('steps');
  const [code, setCode] = useState('');
  const unlocked = canOpenSolution(useTask('binary-search', 'binary-search'));

  const { values: a, note } = useMemo(() => parseNumbers(text), [text]);
  const x = Number(target.trim() === '' ? NaN : target);
  const valid = Number.isFinite(x);
  const frames = useMemo(() => binarySearchFrames(a, valid ? x : 0), [a, x, valid]);
  const p = usePlayer(frames);
  const f = p.frame;
  useEffect(() => { if (unlocked && tab === 'python' && !code) loadSolution('binary-search').then(setCode); }, [unlocked, tab, code]);

  const cols = { '--n': Math.max(1, a.length) } as CSSProperties;
  return (
    <>
      <Stage label="Minh họa Binary Search" onKeyDown={p.onKeyDown}>
        <div className="stage-data">
          <div className="field grow"><label htmlFor="bs-arr">Dãy số của bạn</label><input id="bs-arr" className="mono" value={text} autoComplete="off" onChange={(e) => setText(e.target.value)} /></div>
          <div className="field small"><label htmlFor="bs-x">Số cần tìm</label><input id="bs-x" className="mono" inputMode="numeric" autoComplete="off" value={target} onChange={(e) => setTarget(e.target.value)} /></div>
          <div className="presets" role="group" aria-label="Dữ liệu mẫu">
            {PRESETS.map(([name, t, v]) => <button key={name} type="button" className="btn-line slim" onClick={() => { setText(t); setTarget(v); }}>{name}</button>)}
          </div>
          {(note || !valid) && <p className="stage-note" role="status">{valid ? note : 'Số cần tìm chưa hợp lệ, đang tạm tìm số 0.'}</p>}
        </div>

        <div className="stage-body">
          <div className="stage-view">
            {a.length === 0 ? <p className="stage-empty">Dãy rỗng, không có ô nào để vẽ.</p> : (
              <>
                <div className="cells" style={cols}>
                  {a.map((v, k) => {
                    const mid = k === f.mid, on = k >= f.lo && k <= f.hi;
                    const tags = [k === f.lo && 'lo', k === f.hi && 'hi'].filter(Boolean) as string[];
                    const kind = mid && f.found ? 'found' : mid ? 'mid' : on ? 'on' : 'off';
                    return (
                      <div className="cell" key={k}>
                        <span className="cell-top">{kind === 'found' ? 'thấy' : mid ? 'mid' : ''}</span>
                        <span className={`cell-box ${kind}`} data-state={kind}>{v}</span>
                        <span className="cell-i">{k}</span>
                        <span className={`cell-tag ${f.moved && tags.includes(f.moved) ? 'moved' : ''}`}>{tags.join(' ')}</span>
                      </div>
                    );
                  })}
                </div>
                <p className="stage-caption">Vùng còn phải tìm ở mỗi vòng</p>
                <div className="rounds">
                  {Array.from({ length: worstCompares(a.length) }, (_, r) => {
                    const seg = f.rounds[r];
                    return <div key={r} className="round" style={cols}>{seg && <span style={{ gridColumn: `${seg[0] + 1} / ${seg[1] + 2}` }}>{seg[1] - seg[0] + 1} ô</span>}</div>;
                  })}
                </div>
              </>
            )}
          </div>

          <div className="stage-side">
            <div className="tabs" role="tablist" aria-label="Cách xem các bước">
              <button type="button" role="tab" id="bs-tab-1" aria-selected={tab === 'steps'} aria-controls="bs-panel" onClick={() => setTab('steps')}>Các bước</button>
              <button type="button" role="tab" id="bs-tab-2" aria-selected={tab === 'python'} aria-controls="bs-panel" onClick={() => setTab('python')}>Python</button>
            </div>
            <div role="tabpanel" id="bs-panel" aria-labelledby={tab === 'steps' ? 'bs-tab-1' : 'bs-tab-2'}>
              {tab === 'steps' ? (
                <ol className="lines">{BS_STEPS.map((s, k) => <li key={s} className={`${k > 1 && k < 6 ? 'in' : ''} ${f.line === k + 1 ? 'now' : ''}`} aria-current={f.line === k + 1 ? 'step' : undefined}>{s}</li>)}</ol>
              ) : !unlocked ? (
                <p className="locked">Bản Python chính là lời giải của bước 5. Nó mở khi bạn đã nộp một lần thử và viết ra cách nghĩ.</p>
              ) : (
                <ol className="lines code">{code.trimEnd().split('\n').map((s, k) => <li key={k} className={PY_LINES[f.line]?.includes(k + 1) ? 'now' : ''}>{s}</li>)}</ol>
              )}
            </div>
            <dl className="vars">
              <div className="edge"><dt>lo</dt><dd>{a.length ? f.lo : '-'}</dd></div>
              <div className="edge"><dt>hi</dt><dd>{a.length ? f.hi : '-'}</dd></div>
              <div className="hot"><dt>mid</dt><dd>{f.mid ?? '-'}</dd></div>
              <div><dt>so sánh</dt><dd data-testid="compares">{f.compares}</dd></div>
            </dl>
          </div>
        </div>
        <Narration p={p} />
        <Transport p={p} id="bs" />
      </Stage>
      {chart && <GrowthChart n={a.length} />}
    </>
  );
}
