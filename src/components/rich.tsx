/** Hiện `code` và **chữ đậm** trong một dòng chữ */
export const Rich = ({ text }: { text: string }) => (
  <>{text.split(/(`[^`]+`|\*\*[^*\s][^*]*\*\*)/).map((s, i) => (/^`.+`$/.test(s) ? <code key={i}>{s.slice(1, -1)}</code> : /^\*\*.+\*\*$/.test(s) ? <strong key={i}>{s.slice(2, -2)}</strong> : s))}</>
);
