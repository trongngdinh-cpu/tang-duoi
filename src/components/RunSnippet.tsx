import { useState } from 'react';
import { TimeoutError, runPython } from '../lib/py/client';
import type { RunResult } from '../lib/types';
import HinhVe from './HinhVe';
import type { Giang } from '../lib/giang';
import CodeEditor from './CodeEditor';
import DocCode from './DocCode';

export default function RunSnippet({ code: initial, title, giang }: { code: string; title: string; giang: Giang[] }) {
  const [code, setCode] = useState(initial.trimEnd());
  const [busy, setBusy] = useState('');
  const [res, setRes] = useState<RunResult | null>(null);
  const [message, setMessage] = useState('');
  const [copied, setCopied] = useState(false), base = initial.trimEnd();
  const copy = async () => { try { await navigator.clipboard.writeText(code); setCopied(true); setTimeout(() => setCopied(false), 1600); } catch { setMessage('Trình duyệt không cho chép. Bôi đen code rồi chép tay.'); } };
  const run = async () => {
    setMessage('');
    try { setRes(await runPython({ kind: 'run', code, stdin: '[]' }, (s) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang chạy'))); }
    catch (e) { setMessage(e instanceof TimeoutError ? 'Chạy quá lâu nên đã dừng.' : 'Không tải được Python. Kiểm tra mạng rồi thử lại.'); }
    setBusy('');
  };
  return (
    <><section className="code-box" aria-label={title}>
      <header><span>{title}</span>{code !== base && <button type="button" className="btn-chu" onClick={() => setCode(base)}>Về code mẫu</button>}<button type="button" className="btn-chu" onClick={copy}>{copied ? 'Đã chép' : 'Chép code'}</button></header>
      <CodeEditor value={code} onChange={setCode} onSubmit={() => !busy && run()} label={title} rows={initial.trimEnd().split('\n').length} />
      <div className="code-actions"><button type="button" className="btn-hot" disabled={!!busy} onClick={run}>Chạy</button><span role="status">{busy || 'Sửa được, chạy lại bao nhiêu lần cũng được'}</span></div>
      {res && <div className="trial">{(res.out || !res.anh) && <pre className="out" aria-label="Kết quả">{res.out || ' '}</pre>}<HinhVe res={res} />{res.error && <p className="problem"><b>{res.error.type}</b>: {res.error.message}. {res.error.friendly}</p>}</div>}
      {message && <p className="problem" role="alert">{message}</p>}
    </section>{giang.length > 0 && <DocCode giang={giang} />}</>
  );
}
