/** Tin mới: đọc RSS, chọn tối đa 5 tin mỗi ngày, gắn với phase. Hàm thuần, phần gọi mạng nằm ở scripts/fetch-news.mjs */
export type Kind = 'paper' | 'lab' | 'release' | 'video';
export interface Raw { title: string; url: string; time: number; text: string; source: string; kind: Kind; votes?: number }
export interface NewsItem { title: string; url: string; time: number; source: string; kind: Kind; phase: number; what: string; vi: boolean }
export interface NewsDay { date: string; items: NewsItem[] }
export interface NewsFile { updated: string; days: NewsDay[] }

const ENTITY: Record<string, string> = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', '#39': "'" };
const decode = (s: string) => s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1').replace(/&(#x?[0-9a-f]+|\w+);/gi, (m, e: string) => ENTITY[e] ?? (/^#x/i.test(e) ? String.fromCodePoint(parseInt(e.slice(2), 16)) : /^#\d/.test(e) ? String.fromCodePoint(Number(e.slice(1))) : m));
export const plain = (s: string) => decode(decode(s)).replace(/<(style|script)[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const tag = (x: string, ...names: string[]) => { for (const n of names) { const m = x.match(new RegExp(`<${n}(?:\\s[^>]*)?>([\\s\\S]*?)</${n}>`, 'i')); if (m) return m[1]; } return ''; };

/** Đọc cả RSS lẫn Atom. Mục nào thiếu tên, link hoặc ngày thì bỏ */
export function parseFeed(xml: string, source: string, kind: Kind): Raw[] {
  return [...xml.matchAll(/<(item|entry)(?:\s[^>]*)?>([\s\S]*?)<\/\1>/gi)].flatMap(([, , x]) => {
    const link = x.match(/<link[^>]*rel=["']alternate["'][^>]*href=["']([^"']+)["']/i)?.[1] ?? x.match(/<link[^>]*href=["']([^"']+)["']/i)?.[1] ?? plain(tag(x, 'link'));
    const time = Date.parse(plain(tag(x, 'published', 'pubDate', 'updated', 'dc:date'))), title = plain(tag(x, 'title')), url = decode(link).trim();
    return title && /^https?:\/\//.test(url) && !Number.isNaN(time) ? [{ title, url, time, text: plain(tag(x, 'description', 'summary', 'media:description', 'content')), source, kind }] : [];
  });
}

/** Từ khóa để biết tin thuộc phase nào. Xếp từ cụ thể tới chung chung, khớp cái nào trước thì lấy */
const RULES: [number, RegExp][] = [
  [10, /\b(rag|retrieval|vector (search|database)|rerank\w*|embedding models?)\b/i],
  [9, /\b(agents?|agentic|tool use|tool calling|multi-agent|mcp)\b/i],
  [11, /\b(evals?|evaluat\w+|benchmark\w*|red.?team\w*|leaderboard)\b/i],
  [12, /\b(inference|serving|deploy\w*|latency|throughput|vllm|production)\b/i],
  [7, /\b(llms?|language models?|transformers?|attention|tokeni[sz]\w+|fine.?tun\w+|gpt|gemini|claude|llama|reasoning models?|rlhf|quanti[sz]\w+)\b/i],
  [6, /\b(neural|deep learning|diffusion|vision|image|video generation|pytorch|convolution\w*|backprop\w*)\b/i],
  [5, /\b(machine learning|regression|classification|clustering|random forest|xgboost|scikit)\b/i],
  [4, /\b(linear algebra|calculus|probability|matri(x|ces)|gradient|statistics|bayes\w*)\b/i],
  [3, /\b(algorithms?|leetcode|data structures?|dynamic programming|graph theory|binary search)\b/i],
  [2, /\b(operating systems?|databases?|sql|linux|gpus?|cuda|networking)\b/i],
  [1, /\bpython\b/i],
];
export const phaseOf = (x: { title: string; text: string }) => RULES.find(([, r]) => r.test(x.title))?.[0] ?? RULES.find(([, r]) => r.test(x.text.slice(0, 400)))?.[0] ?? 0;
/** Bản thử, quảng cáo và tin không dính tới lộ trình */
const NOISE = /\d(a|b|rc)\d|\b(rc\d+|alpha|beta|nightly|webinar|hiring|podcast|#shorts|shorts|livestream)\b/i;
const day = 86_400_000, LIMIT: Record<Kind, number> = { release: 1, lab: 2, paper: 2, video: 1 }, FRESH: Record<Kind, number> = { release: 4, lab: 2, paper: 3, video: 4 };

export function choose(raw: Raw[], now: number, seen: Set<string>, max = 5): Raw[] {
  const used: Partial<Record<Kind, number>> = {}, byPhase: Record<number, number> = {}, titles = new Set<string>(), out: Raw[] = [];
  const score = (x: Raw) => ({ release: 30, lab: 20, paper: 10 + Math.min(12, (x.votes ?? 0) / 10), video: 14 })[x.kind] - ((now - x.time) / day) * 2;
  for (const x of raw.filter((x) => !seen.has(x.url) && x.time <= now + day && now - x.time <= FRESH[x.kind] * day && !NOISE.test(x.title) && phaseOf(x)).sort((a, b) => score(b) - score(a) || a.url.localeCompare(b.url))) {
    const t = x.title.toLowerCase(), p = phaseOf(x);
    if (out.length === max) break;
    // Không để một chủ đề đang nóng chiếm hết cả ngày
    if ((used[x.kind] ?? 0) >= LIMIT[x.kind] || (byPhase[p] ?? 0) >= 2 || titles.has(t)) continue;
    byPhase[p] = (byPhase[p] ?? 0) + 1;
    used[x.kind] = (used[x.kind] ?? 0) + 1; titles.add(t); out.push(x);
  }
  return out;
}
/** Nhận câu của model nếu đúng là một câu tiếng Việt gọn, sai thì trả null */
export function viSentence(s: string): string | null {
  const t = s.replace(/<think>[\s\S]*?<\/think>/g, '').replace(/\*\*/g, '').trim().replace(/^["“]|["”]$/g, '').trim();
  return t.length >= 25 && t.length <= 320 && !t.includes('\n') && /[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđư]/i.test(t) ? t : null;
}
/** Trích vài chữ đầu để biết chuyện gì, không chép cả đoạn */
export const excerpt = (s: string, words = 24) => { const w = s.split(' '); return w.length <= words ? s : w.slice(0, words).join(' ') + '…'; };

export function addDay(old: NewsFile | null, date: string, items: NewsItem[], keep = 45): NewsFile {
  const days = (old?.days ?? []).filter((d) => d.date !== date);
  return { updated: date, days: (items.length ? [{ date, items }, ...days] : days).sort((a, b) => b.date.localeCompare(a.date)).slice(0, keep) };
}
export function parseNews(x: unknown): NewsFile | null {
  const f = x as NewsFile;
  return f && typeof f.updated === 'string' && Array.isArray(f.days) && f.days.every((d) => typeof d.date === 'string' && Array.isArray(d.items) && d.items.every((i) => typeof i.title === 'string' && /^https?:\/\//.test(i.url))) ? f : null;
}
