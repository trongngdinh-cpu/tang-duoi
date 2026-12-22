// Lấy tin mỗi ngày. Chạy: node scripts/fetch-news.mjs <file ra> [file cũ]
// Nguồn nào hỏng thì bỏ qua nguồn đó. Mọi nguồn đều hỏng thì thoát với lỗi và không ghi gì, trang vẫn giữ tin lần trước.
import { readFile, writeFile } from 'node:fs/promises';
import { addDay, choose, excerpt, parseFeed, parseNews, phaseOf } from '../src/lib/news.ts';
const [, , to = 'tin.json', from = to] = process.argv;
const yt = (id) => `https://www.youtube.com/feeds/videos.xml?channel_id=${id}`;
const FEEDS = [
  ['Hugging Face', 'lab', 'https://huggingface.co/blog/feed.xml'], ['OpenAI', 'lab', 'https://openai.com/news/rss.xml'], ['Google DeepMind', 'lab', 'https://deepmind.google/blog/rss.xml'], ['Google Research', 'lab', 'https://research.google/blog/rss/'], ['PyTorch', 'lab', 'https://pytorch.org/feed/'],
  ['Python', 'release', 'https://blog.python.org/feeds/posts/default?alt=rss'], ['PyTorch', 'release', 'https://github.com/pytorch/pytorch/releases.atom'], ['Transformers', 'release', 'https://github.com/huggingface/transformers/releases.atom'],
  ['3Blue1Brown', 'video', yt('UCYO_jab_esuFRV4b17AJtAw')], ['Andrej Karpathy', 'video', yt('UCXUPKJO5MZQN11PqgIvyuvQ')], ['StatQuest', 'video', yt('UCtYLUTtgS3k1Fg4y5tAhLbw')], ['NeetCode', 'video', yt('UC_mYaQAE6-71rjSN6CeCA-g')], ['Corey Schafer', 'video', yt('UCCezIgC97PvUuR4_gbFUs5g')], ['freeCodeCamp', 'video', yt('UC8butISFwT-Wl7EV0hUK0BQ')],
];
const get = async (u) => { const r = await fetch(u, { signal: AbortSignal.timeout(25_000), headers: { 'user-agent': 'tang-duoi-news (+https://github.com/trongngdinh-cpu/tang-duoi)' } }); if (!r.ok) throw new Error(`HTTP ${r.status}`); return r; };
const papers = async () => (await (await get('https://huggingface.co/api/daily_papers?limit=50')).json()).map((x) => ({ title: x.title ?? x.paper?.title, url: `https://arxiv.org/abs/${x.paper?.id}`, time: Date.parse(x.publishedAt ?? x.paper?.publishedAt), text: String(x.paper?.summary ?? x.summary ?? '').replace(/\s+/g, ' '), source: 'arXiv', kind: 'paper', votes: x.paper?.upvotes ?? 0 })).filter((x) => x.title && x.time);
const jobs = [['Hugging Face Papers', papers], ...FEEDS.map(([source, kind, u]) => [`${source} (${kind})`, async () => parseFeed(await (await get(u)).text(), source, kind).map((x) => (kind === 'release' && source !== 'Python' ? { ...x, title: `${source} ${x.title.replace(/^.*?(v?\d)/, '$1').split(/[ ,:]/)[0]}`, text: `Bản phát hành mới của ${source}. ${x.text}` } : x))])];
let ok = 0;
const raw = (await Promise.all(jobs.map(async ([name, fn]) => { try { const r = await fn(); ok++; console.log(`${name}: ${r.length} mục, mới nhất ${r.length ? new Date(Math.max(...r.map((x) => x.time))).toISOString().slice(0, 10) : 'không có'}`); return r; } catch (e) { console.log(`${name}: HỎNG, ${e.message}`); return []; } }))).flat();
if (!ok) { console.error('Mọi nguồn đều hỏng, giữ nguyên tin cũ'); process.exit(1); }

const old = parseNews(JSON.parse(await readFile(from, 'utf8').catch(() => 'null')));
const now = Date.now(), date = new Date(now + 7 * 3600_000).toISOString().slice(0, 10);
const picked = choose(raw, now, new Set((old?.days ?? []).filter((d) => d.date !== date).flatMap((d) => d.items.map((i) => i.url))));

/** Tóm tắt một câu tiếng Việt bằng GitHub Models, miễn phí trong GitHub Actions. Không gọi được thì dùng vài chữ đầu bằng tiếng Anh. */
async function vietnamese(items) {
  if (!process.env.GITHUB_TOKEN || !items.length) return [];
  const ask = `Với mỗi tin dưới đây, viết đúng một câu tiếng Việt ngắn (tối đa 30 từ) nói có chuyện gì, cho sinh viên năm 2 ngành AI. Chỉ dùng thông tin có trong tin, không thêm số liệu, không khen. Giữ thuật ngữ tiếng Anh. Trả về JSON {"cau": ["...", ...]} đúng ${items.length} câu theo thứ tự.\n\n` + items.map((x, i) => `${i + 1}. ${x.title}\n${x.text.slice(0, 900)}`).join('\n\n');
  const r = await fetch('https://models.github.ai/inference/chat/completions', { method: 'POST', signal: AbortSignal.timeout(60_000), headers: { authorization: `Bearer ${process.env.GITHUB_TOKEN}`, 'content-type': 'application/json' }, body: JSON.stringify({ model: 'openai/gpt-4.1-mini', temperature: 0.2, response_format: { type: 'json_object' }, messages: [{ role: 'user', content: ask }] }) });
  if (!r.ok) throw new Error(`HTTP ${r.status} ${(await r.text()).slice(0, 160)}`);
  const c = JSON.parse((await r.json()).choices[0].message.content).cau;
  if (!Array.isArray(c) || c.length !== items.length || c.some((s) => typeof s !== 'string' || s.length > 320)) throw new Error('trả lời sai dạng');
  return c;
}
const vi = await vietnamese(picked).catch((e) => { console.log(`Tóm tắt tiếng Việt: HỎNG, ${e.message}`); return []; });
const items = picked.map((x, i) => ({ title: x.title, url: x.url, time: x.time, source: x.source, kind: x.kind, phase: phaseOf(x), what: vi[i] ?? excerpt(x.text), vi: !!vi[i] }));
await writeFile(to, JSON.stringify(addDay(old, date, items), null, 1) + '\n');
console.log(`\n${date}: chọn ${items.length} tin`); for (const i of items) console.log(`- [Phase ${i.phase}] ${i.source}: ${i.title}\n  ${i.what}`);
