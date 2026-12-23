/** Hiện `code`, **chữ đậm** và *chữ nghiêng* trong một dòng chữ. Trong chữ đậm vẫn dùng được `code`. */
export const Rich = ({ text }: { text: string }) => (
  <>{text.split(/(\*\*[^*\s](?:`[^`]*`|[^*`])*\*\*|`[^`]+`|(?<![\w*])\*[^*\s][^*]*(?<!\s)\*(?![\w*]))/).map((s, i) => (/^`.+`$/.test(s) ? <code key={i}>{s.slice(1, -1)}</code> : /^\*\*.+\*\*$/.test(s) ? <strong key={i}><Rich text={s.slice(2, -2)} /></strong> : /^\*.+\*$/.test(s) ? <em key={i}>{s.slice(1, -1)}</em> : s))}</>
);
