import { useState } from 'react';
import { TimeoutError, runPython } from '../lib/py/client';
import type { PyError } from '../lib/types';
import CodeEditor from './CodeEditor';

export default function RunSnippet({ code: initial, title }: { code: string; title: string }) {
  const [code, setCode] = useState(initial.trimEnd());
  const [busy, setBusy] = useState('');
  const [res, setRes] = useState<{ out: string; error: PyError | null } | null>(null);
  const [message, setMessage] = useState('');
  const run = async () => {
    setMessage('');
    try { setRes(await runPython({ kind: 'run', code, stdin: '[]' }, (s) => setBusy(s === 'loading' ? 'Đang tải Python, lần đầu hơi lâu' : 'Đang chạy'))); }
    catch (e) { setMessage(e instanceof TimeoutError ? 'Chạy quá 5 giây nên đã dừng.' : 'Không tải được Python. Kiểm tra mạng rồi thử lại.'); }
    setBusy('');
  };
  return (
    <section className="code-box" aria-label={title}>
      <header><span>{title}</span><span>Sửa được</span></header>
      <CodeEditor value={code} onChange={setCode} label={title} rows={initial.trimEnd().split('\n').length} />
      <div className="code-actions"><button type="button" className="btn-hot" disabled={!!busy} onClick={run}>Chạy</button><span role="status">{busy}</span></div>
      {res && <div className="trial"><pre className="out" aria-label="Kết quả">{res.out || ' '}</pre>{res.error && <p className="problem"><b>{res.error.type}</b>: {res.error.message}. {res.error.friendly}</p>}</div>}
      {message && <p className="problem" role="alert">{message}</p>}
    </section>
  );
}
