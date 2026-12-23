/** ⟦chữ|mã⟧ là thuật ngữ chưa dạy, tuDien.ts đánh dấu lúc dựng web, scripts/tu-dien.ts lo phần bấm vào */
const TN = ({ s }: { s: string }) => <>{s.split(/(⟦[^⟧]+⟧)/).map((x, i) => { const m = x.match(/^⟦([^|]+)\|(.+)⟧$/); return m ? <button key={i} type="button" className="tn" data-tn={m[2]} aria-expanded="false">{m[1]}</button> : x; })}</>;
/** Hiện `code`, **chữ đậm** và *chữ nghiêng* trong một dòng chữ. Trong chữ đậm vẫn dùng được `code`. */
export const Rich = ({ text }: { text: string }) => (
  <>{text.split(/(\*\*[^*\s](?:`[^`]*`|[^*`])*\*\*|`[^`]+`|(?<![\w*])\*[^*\s][^*]*(?<!\s)\*(?![\w*]))/).map((s, i) => (/^`.+`$/.test(s) ? <code key={i}>{s.slice(1, -1)}</code> : /^\*\*.+\*\*$/.test(s) ? <strong key={i}><Rich text={s.slice(2, -2)} /></strong> : /^\*.+\*$/.test(s) ? <em key={i}>{s.slice(1, -1)}</em>  : s.includes('⟦') ? <TN key={i} s={s} /> : s))}</>
);
