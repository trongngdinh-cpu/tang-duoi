/** Thanh đầu trang: nền sáng tối, menu trên điện thoại, số thẻ tới hạn, ô tìm kiếm. Không dùng React để trang nào cũng nhẹ */
import { KINDS, complete, group, pieces, prepare, search, type Entry, type Ready } from '../lib/search';

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const root = document.documentElement, top = document.querySelector<HTMLElement>('.top')!;

const dark = matchMedia('(prefers-color-scheme: dark)'), theme = $('theme');
const now = () => root.dataset.theme ?? (dark.matches ? 'dark' : 'light');
const label = () => { theme.textContent = now() === 'dark' ? 'Nền sáng' : 'Nền tối'; };
theme.addEventListener('click', () => { const t = now() === 'dark' ? 'light' : 'dark'; root.dataset.theme = t; try { localStorage.setItem('tang-duoi:theme', t); } catch { /* trình duyệt chặn lưu */ } label(); });
dark.addEventListener('change', label); label();

const menu = $('menu');
const openMenu = (on: boolean) => { top.toggleAttribute('data-mo', on); menu.setAttribute('aria-expanded', String(on)); menu.textContent = on ? 'Đóng' : 'Menu'; };
menu.addEventListener('click', () => openMenu(!top.hasAttribute('data-mo')));
top.addEventListener('keydown', (e) => { if (e.key === 'Escape' && top.hasAttribute('data-mo')) { openMenu(false); menu.focus(); } });

interface Saved { current?: string; lessons?: Record<string, { at: number; last: number }>; cards?: Record<string, { s: { due: number } }> }
const saved = (): Saved => { try { return JSON.parse(localStorage.getItem('tang-duoi:progress') ?? '{}') ?? {}; } catch { return {}; } };
const badge = $('toi-han');
const count = () => { const n = Object.values(saved().cards ?? {}).filter((c) => c?.s?.due <= Date.now()).length; badge.hidden = !n; badge.innerHTML = n ? `${n}<span class="sr"> thẻ tới hạn</span>` : ''; };
count(); addEventListener('storage', count); addEventListener('tang-duoi:doi', count); addEventListener('pageshow', count);

const box = $<HTMLDialogElement>('tim'), input = $<HTMLInputElement>('tim-o'), list = $('tim-ds'), say = $('tim-noi');
let ready: Ready[] | null = null, loading: Promise<void> | null = null, at = 0;
const load = () => loading ??= fetch(box.dataset.src!).then((r) => (r.ok ? r.json() : Promise.reject(r.status))).then((x: Entry[]) => { ready = prepare(x); }).catch(() => { loading = null; });

const el = (tag: string, cls = '', text = '') => { const e = document.createElement(tag); if (cls) e.className = cls; e.textContent = text; return e; };
const paint = (e: HTMLElement, text: string, q: string) => { for (const p of pieces(text, q)) e.append(p.on ? el('mark', '', p.t) : p.t); return e; };
const rows = () => [...list.querySelectorAll<HTMLElement>('[role=option]')];
function select(k: number) {
  const r = rows(); if (!r.length) { input.removeAttribute('aria-activedescendant'); return; }
  at = (k + r.length) % r.length;
  r.forEach((x, i) => x.setAttribute('aria-selected', String(i === at)));
  input.setAttribute('aria-activedescendant', r[at].id); r[at].scrollIntoView({ block: 'nearest' });
}
function show(blocks: { name: string; items: Entry[] }[], q: string) {
  list.replaceChildren(); let n = 0;
  for (const { name, items } of blocks) {
    const g = el('div', 'tim-nhom'), h = el('p', 'soft', name); g.setAttribute('role', 'group'); h.id = `tim-n${n}`; g.setAttribute('aria-labelledby', h.id); g.append(h);
    for (const x of items) {
      const a = el('a') as HTMLAnchorElement; a.id = `tim-${n++}`; a.setAttribute('role', 'option'); a.tabIndex = -1;
      // Cụm nằm giữa bài thì nhờ trình duyệt cuộn tới và tô sáng đúng cụm đó
      a.href = x.kind === 'buoc' ? `${x.href}#:~:text=${encodeURIComponent(x.title).replace(/-/g, '%2D')}` : x.href;
      a.append(paint(el('b'), x.title, q), paint(el('span'), x.sub, q)); g.append(a);
    }
    list.append(g);
  }
  select(0);
}
function draw() {
  const q = input.value;
  if (!ready) { list.replaceChildren(); say.textContent = loading ? 'Đang mở danh mục' : 'Không tải được danh mục. Kiểm tra mạng rồi mở lại ô tìm.'; return; }
  if (!q.trim()) {
    const by = new Map(ready.flatMap(({ e }) => (e.id ? [[e.id, e] as const] : []))), { lessons: mine = {}, current } = saved();
    const recent = Object.entries(mine).filter(([k, l]) => by.has(k) && l.at).sort((a, b) => Number(b[0] === current) - Number(a[0] === current) || b[1].at - a[1].at).slice(0, 4).map(([k, l]) => { const e = by.get(k)!; return { ...e, sub: `Bước ${l.last}. ${e.sub}`, href: e.href.replace(/\d+\/$/, `${l.last}/`) }; });
    say.textContent = '';
    show([...(recent.length ? [{ name: 'Vừa học', items: recent }] : []), { name: 'Trang', items: ready.filter(({ e }) => e.kind === 'trang').map(({ e }) => e) }], '');
    return;
  }
  const hits = search(ready, q, 40);
  show(group(hits).map((g) => ({ name: KINDS[g.kind], items: g.hits })), q);
  say.textContent = hits.length ? (complete(hits[0], q) ? `${rows().length} kết quả` : 'Không chỗ nào có đủ các chữ này. Đây là những chỗ gần nhất.') : `Không có gì khớp với "${q.trim()}". Thử một từ ngắn hơn, tiếng Anh hoặc tiếng Việt đều được.`;
}
const open = () => { if (box.open) return; openMenu(false); box.showModal(); input.select(); draw(); void load().then(() => box.open && draw()); };
$('tim-mo').addEventListener('click', open);
addEventListener('keydown', (e) => {
  const t = e.target as HTMLElement, typing = t.closest('input:not([type=radio], [type=checkbox], [type=range]), textarea, [contenteditable=true], select');
  if ((e.ctrlKey || e.metaKey) && !e.shiftKey && !e.altKey && e.key.toLowerCase() === 'k') { e.preventDefault(); if (box.open) box.close(); else open(); }
  else if (e.key === '/' && !typing && !box.open) { e.preventDefault(); open(); }
});
input.addEventListener('input', draw);
input.addEventListener('keydown', (e) => {
  if (e.isComposing) return; // đang gõ dấu tiếng Việt bằng bộ gõ
  if (e.key === 'ArrowDown') { e.preventDefault(); select(at + 1); }
  else if (e.key === 'ArrowUp') { e.preventDefault(); select(at - 1); }
  else if (e.key === 'Escape') { e.preventDefault(); box.close(); } // không thì trình duyệt chỉ xóa chữ trong ô
  else if (e.key === 'Enter') { e.preventDefault(); root.dataset.phim = ''; rows()[at]?.click(); }
});
list.addEventListener('pointermove', (e) => { const k = rows().indexOf((e.target as HTMLElement).closest('[role=option]') as HTMLElement); if (k >= 0 && k !== at) select(k); });
list.addEventListener('click', (e) => { if ((e.target as HTMLElement).closest('a')) box.close(); });
box.addEventListener('click', (e) => { if (e.target === box) box.close(); });
$('tim-dong').addEventListener('click', () => box.close());
