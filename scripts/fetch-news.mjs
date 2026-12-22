// Lấy tin mỗi ngày. Chạy: node scripts/fetch-news.mjs <file ra> [file cũ]
// Nguồn nào hỏng thì bỏ qua nguồn đó. Mọi nguồn đều hỏng thì thoát với lỗi và không ghi gì, trang vẫn giữ tin lần trước.
import { readFile, writeFile } from 'node:fs/promises';
import { addDay, choose, excerpt, parseFeed, parseNews, phaseOf, plain, viSentence } from '../src/lib/news.ts';
const [, , to = 'tin.json', from = to] = process.argv;
const yt = (id) => `https://www.youtube.com/feeds/videos.xml?channel_id=${id}`;
const FEEDS = [
  ['Hugging Face', 'lab', 'https://huggingface.co/blog/feed.xml'], ['OpenAI', 'lab', 'https://openai.com/news/rss.xml'], ['Google DeepMind', 'lab', 'https://deepmind.google/blog/rss.xml'], ['Google Research', 'lab', 'https://research.google/blog/rss/'], ['PyTorch', 'lab', 'https://pytorch.org/feed/'],
  ['Python', 'release', 'https://blog.python.org/feeds/posts/default?alt=rss'], ['PyTorch', 'release', 'https://github.com/pytorch/pytorch/releases.atom'], ['Transformers', 'release', 'https://github.com/huggingface/transformers/releases.atom'],
  ['3Blue1Brown', 'video', yt('UCYO_jab_esuFRV4b17AJtAw')], ['Andrej Karpathy', 'video', yt('UCXUPKJO5MZQN11PqgIvyuvQ')], ['StatQuest', 'video', yt('UCtYLUTtgS3k1Fg4y5tAhLbw')], ['NeetCode', 'video', yt('UC_mYaQAE6-71rjSN6CeCA-g')], ['Corey Schafer', 'video', yt('UCCezIgC97PvUuR4_gbFUs5g')], ['freeCodeCamp', 'video', yt('UC8butISFwT-Wl7EV0hUK0BQ')],
];
const get = async (u) => { const r = await fetch(u, { signal: AbortSignal.timeout(25_000), headers: { 'user-agent': 'tang-duoi-news (+https://github.com/trongngdinh-cpu/tang-duoi)' } }); if (!r.ok) throw new Error(`HTTP ${r.status}`); return r; };
const papers = async () => (await (await get('https://huggingface.co/api/daily_papers?limit=50')).json()).map((x) => ({ title: x.title ?? x.paper?.title, url: `https://arxiv.org/abs/${x.paper?.id}`, time: Date.parse(x.publishedAt ?? x.paper?.publishedAt), text: String(x.paper?.summary ?? x.summary ?? '').replace(/\s+/g, ' '), source: 'arXiv', kind: 'paper', votes: x.paper?.upvotes ?? 0 })).filter((x) => x.title && x.time);
const jobs = [['Hugging Face Papers', papers], ...FEEDS.map(([source, kind, u]) => [`${source} (${kind})`, async () => {
  const r = parseFeed(await (await get(u)).text(), source, kind);
  // Atom của GitHub có cả nhãn dựng tự động, chỉ giữ nhãn dạng v1.2.3
  return kind === 'release' && source !== 'Python' ? r.flatMap((x) => { const v = x.url.match(/\/tag\/v(\d+\.\d+(?:\.\d+)?)$/)?.[1]; return v ? [{ ...x, title: `${source} ${v}` }] : []; }) : r;
}])];
let ok = 0;
const raw = (await Promise.all(jobs.map(async ([name, fn]) => { try { const r = await fn(); ok++; console.log(`${name}: ${r.length} mục, mới nhất ${r.length ? new Date(Math.max(...r.map((x) => x.time))).toISOString().slice(0, 10) : 'không có'}`); return r; } catch (e) { console.log(`${name}: HỎNG, ${e.message}`); return []; } }))).flat();
if (!ok) { console.error('Mọi nguồn đều hỏng, giữ nguyên tin cũ'); process.exit(1); }

const old = parseNews(JSON.parse(await readFile(from, 'utf8').catch(() => 'null')));
const now = Date.now(), date = new Date(now + 7 * 3600_000).toISOString().slice(0, 10);
const picked = choose(raw, now, new Set((old?.days ?? []).filter((d) => d.date !== date).flatMap((d) => d.items.map((i) => i.url))));

/** Nguồn nào không kèm giới thiệu thì lấy câu mô tả của trang */
for (const x of picked) if (x.text.length < 40) x.text = await get(x.url).then((r) => r.text()).then((h) => plain(h.match(/<meta[^>]+(?:property|name)=["'](?:og:)?description["'][^>]+content=(["'])([\s\S]*?)\1/i)?.[2] ?? '')).catch(() => '') || x.text;

/** Tóm tắt một câu tiếng Việt bằng một model mở chạy ngay trên máy của GitHub Actions (Ollama), không tốn tiền. Không chạy được thì dùng vài chữ đầu bằng tiếng Anh. */
async function vietnamese(items) {
  if (!process.env.OLLAMA_MODEL || !items.length) return [];
  const out = [];
  for (const x of items) {
    const ask = `Viết đúng một câu tiếng Việt tự nhiên, tối đa 30 từ, nói tin này có chuyện gì, cho sinh viên năm 2 ngành AI. Chỉ dùng thông tin có trong tin, không thêm số liệu, không khen. Giữ nguyên thuật ngữ và tên riêng tiếng Anh. Chỉ trả lời câu đó.\n\nTiêu đề: ${x.title}\nNội dung: ${x.text.slice(0, 900)}`;
    const r = await fetch('http://127.0.0.1:11434/api/chat', { method: 'POST', signal: AbortSignal.timeout(180_000), body: JSON.stringify({ model: process.env.OLLAMA_MODEL, stream: false, options: { temperature: 0.2, num_predict: 160 }, messages: [{ role: 'user', content: ask }] }) });
    if (!r.ok) throw new Error(`HTTP ${r.status} ${(await r.text()).slice(0, 160)}`);
    out.push(viSentence((await r.json()).message.content));
  }
  return out;
}
const vi = await vietnamese(picked).catch((e) => { console.log(`Tóm tắt tiếng Việt: HỎNG, ${e.message}`); return []; });
const items = picked.map((x, i) => ({ title: x.title, url: x.url, time: x.time, source: x.source, kind: x.kind, phase: phaseOf(x), what: vi[i] ?? excerpt(x.text), vi: !!vi[i] }));
await writeFile(to, JSON.stringify(addDay(old, date, items), null, 1) + '\n');
console.log(`\n${date}: chọn ${items.length} tin`); for (const i of items) console.log(`- [Phase ${i.phase}] ${i.source}: ${i.title}\n  ${i.what}`);
