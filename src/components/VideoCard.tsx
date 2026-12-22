import { useState } from 'react';
export interface Video { id: string; title: string; channel: string; start: number; range: string; why: string; ask: string }
/** Chỉ tải player của YouTube khi người học bấm */
export default function VideoCard({ v }: { v: Video }) {
  const [on, setOn] = useState(false);
  return (
    <article className="video">
      <div className="video-frame">
        {on ? <iframe title={v.title} src={`https://www.youtube-nocookie.com/embed/${v.id}?start=${v.start}&autoplay=1&rel=0`} allow="autoplay; encrypted-media; picture-in-picture; fullscreen" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen />
          : <button type="button" onClick={() => setOn(true)}><span aria-hidden="true" className="play" />Mở video<small>Tải từ YouTube khi bấm</small></button>}
      </div>
      <div>
        <h3><a href={`https://www.youtube.com/watch?v=${v.id}`}>{v.title}</a></h3>
        <p className="soft">{v.channel}. {v.range}</p>
        <p>{v.why}</p>
        <p><b>Xem xong phải trả lời được:</b> {v.ask}</p>
      </div>
    </article>
  );
}
