/** Bấm vào thuật ngữ có gạch chân thì hiện nghĩa ngay cạnh nó. Dữ liệu của trang nằm trong <script id="tu-dien"> */
const D: Record<string, [string, string, string, string]> = JSON.parse(document.getElementById('tu-dien')?.textContent ?? '{}');
const hop = document.createElement('div'); hop.className = 'tn-hop'; hop.hidden = true; hop.setAttribute('role', 'note'); hop.tabIndex = -1; document.body.append(hop);
let nut: HTMLElement | null = null;
const dong = (ve = false) => { if (!nut) return; hop.hidden = true; nut.setAttribute('aria-expanded', 'false'); if (ve) nut.focus(); nut = null; };
const dat = () => {
  if (!nut) return; const r = nut.getBoundingClientRect(), w = Math.min(360, innerWidth - 24); hop.style.width = `${w}px`;
  hop.style.left = `${Math.max(12, Math.min(innerWidth - w - 12, r.left - 12)) + scrollX}px`;
  const duoi = r.bottom + 8 + hop.offsetHeight < innerHeight || r.top < hop.offsetHeight + 8; hop.style.top = `${(duoi ? r.bottom + 8 : r.top - hop.offsetHeight - 8) + scrollY}px`;
  // Hộp nở ra từ chính chữ vừa bấm
  hop.style.transformOrigin = `${Math.max(0, r.left + r.width / 2 - parseFloat(hop.style.left) + scrollX)}px ${duoi ? '0' : '100%'}`;
};
addEventListener('click', (e) => {
  const b = (e.target as Element).closest?.<HTMLElement>('.tn');
  if (!b) { if (!(e.target as Element).closest?.('.tn-hop')) dong(); return; }
  if (b === nut) return dong();
  dong(); const d = D[b.dataset.tn!]; if (!d) return;
  nut = b; b.setAttribute('aria-expanded', 'true');
  const ten = document.createElement('b'), nghia = document.createElement('p'), a = document.createElement('a'); ten.textContent = d[0]; nghia.textContent = d[1]; a.href = d[3]; a.textContent = `Dạy kỹ ở bài ${d[2]}`;
  hop.replaceChildren(ten, nghia, a); hop.hidden = false; dat(); hop.focus({ preventScroll: true });
});
addEventListener('keydown', (e) => { if (e.key === 'Escape' && nut) { e.stopPropagation(); dong(true); } }, true);
addEventListener('resize', dat);
