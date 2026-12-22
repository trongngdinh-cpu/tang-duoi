import { useRef, useState } from 'react';
import { store, syncer, useProgress, useSync } from '../lib/useProgress';
import { dayKey } from '../lib/progress';

const ago = (t: number) => { const m = Math.round((Date.now() - t) / 60000); return m < 1 ? 'vừa xong' : m < 60 ? `${m} phút trước` : 'hơn một giờ trước'; };
export default function SyncPanel() {
  const s = useSync();
  useProgress();
  // Đọc thẳng từ ô nhập: người học có thể dán token trước khi JavaScript của trang tải xong
  const token = useRef<HTMLInputElement>(null);
  const [msg, setMsg] = useState('');
  const file = useRef<HTMLInputElement>(null);
  const on = s.state !== 'off' && (s.at > 0 || s.state === 'ok');
  const save = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([store.exportText()], { type: 'application/json' }));
    a.download = `tang-duoi-${dayKey(Date.now())}.json`; a.click(); URL.revokeObjectURL(a.href);
    setMsg('Đã tải file tiến độ về máy.');
  };
  const load = async (f?: File) => {
    if (!f) return;
    setMsg(store.importText(await f.text()) ? 'Đã gộp tiến độ. Việc đã làm ở cả hai máy đều được giữ.' : 'File này không phải tiến độ của Tầng Dưới. Chưa có gì thay đổi.');
    if (file.current) file.current.value = '';
  };
  return (
    <section className="sync" aria-labelledby="sync-h">
      <h2 id="sync-h">Học trên nhiều máy</h2>
      {!store.saved && <p className="notice bad" role="alert">Trình duyệt đang chặn lưu dữ liệu. Tiến độ sẽ mất khi đóng trang, hãy xuất file trước.</p>}
      <div className="two">
        <div>
          <h3>Tự đồng bộ qua GitHub</h3>
          {on ? (
            <><p>Đang bật. Máy này tự gửi và nhận tiến độ mỗi khi bạn học. {s.state === 'busy' ? s.message : s.at > 0 && `Lần gần nhất: ${ago(s.at)}.`}</p>
              <div className="row"><button type="button" className="btn-main" disabled={s.state === 'busy'} onClick={() => syncer.now()}>Đồng bộ ngay</button><button type="button" className="btn-quiet" onClick={() => syncer.disconnect()}>Tắt trên máy này</button></div></>
          ) : (
            <><p>Tiến độ được cất trong một gist ẩn trên chính tài khoản GitHub của bạn. Làm một lần trên mỗi máy:</p>
              <ol><li>Mở <a href="https://github.com/settings/personal-access-tokens/new">trang tạo token của GitHub</a>. Đặt tên bất kỳ, chọn ngày hết hạn.</li><li>Ở phần quyền của tài khoản, chọn <b>Gists: Read and write</b>. Không chọn thêm quyền nào khác.</li><li>Tạo token, chép rồi dán vào ô dưới đây.</li></ol>
              <form className="row" onSubmit={(e) => { e.preventDefault(); const t = token.current!.value.trim(); if (t) syncer.connect(t); }}>
                <label htmlFor="sync-token" className="sr">Token GitHub</label><input ref={token} id="sync-token" type="password" autoComplete="off" required placeholder="Dán token vào đây" />
                <button type="submit" className="btn-main" disabled={s.state === 'busy'}>{s.state === 'busy' ? s.message : 'Bật đồng bộ'}</button></form>
              <p className="soft">Token chỉ nằm trong trình duyệt này và chỉ gửi tới GitHub. Gist ẩn không hiện trong hồ sơ của bạn, nhưng ai có đúng đường link thì vẫn mở được.</p></>
          )}
          {s.state === 'error' && <p className="notice bad" role="alert">{s.message}</p>}
        </div>
        <div><h3>Chuyển bằng file</h3><p>Không muốn dùng token thì xuất file ở máy này, rồi nhập ở máy kia.</p>
          <div className="row"><button type="button" className="btn-quiet" onClick={save}>Xuất file</button><label className="btn-quiet">Nhập file<input ref={file} type="file" accept="application/json,.json" className="sr" onChange={(e) => load(e.target.files?.[0])} /></label></div>
          <p role="status" className="soft">{msg}</p></div>
      </div>
    </section>
  );
}
