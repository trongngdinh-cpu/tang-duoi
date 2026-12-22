import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { book, source, video } from './lib/front';

const link = z.preprocess(source, z.object({ title: z.string(), url: z.url(), note: z.string(), checked: z.string().regex(/^\d{4}-\d{2}-\d{2}$/) }));
const bai = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/bai' }),
  schema: z.object({
    title: z.string(), phase: z.number().int().min(1).max(12), order: z.number(), minutes: z.number().positive().default(70),
    summary: z.string(), pattern: z.string(), needs: z.array(z.string()).default([]), mainTask: z.string(),
    /** Minh họa có trang riêng ở Phòng thí nghiệm */
    lab: z.object({ id: z.string(), title: z.string(), text: z.string() }).optional(),
    videos: z.array(z.preprocess(video, z.object({ id: z.string().length(11), title: z.string(), channel: z.string().default('Corey Schafer'), start: z.number().int().min(0).default(0), range: z.string(), why: z.string(), ask: z.string() }))).max(2).default([]),
    /** Phần nên đọc trong Python Crash Course, dạng "Chương 3 | vì sao" */
    pcc: z.string().includes(' | ').optional(),
    books: z.array(z.preprocess(book, z.object({ title: z.string(), author: z.string(), part: z.string(), why: z.string(), url: z.url() }))).default([]),
    sources: z.array(link).min(1),
  }).strict(),
});
const duAn = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/du-an' }),
  schema: z.object({ title: z.string(), phase: z.number().int().min(1).max(12), hours: z.string(), summary: z.string(), needs: z.array(z.string()).default([]), sources: z.array(link).min(1) }).strict(),
});
const sach = defineCollection({
  loader: glob({ pattern: '*.json', base: './src/content/sach' }),
  schema: z.object({
    title: z.string(), author: z.string(), edition: z.string(), url: z.url(), checked: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
    verdict: z.enum(['đọc hết', 'đọc chọn lọc', 'tra cứu', 'bỏ qua']),
    /** Là sách chính của những phase nào. Mỗi phase chỉ có một */
    main: z.array(z.number().int().min(1).max(12)),
    who: z.string(), before: z.string(), good: z.array(z.string()).min(1), bad: z.array(z.string()).min(1), skip: z.string(), instead: z.string(),
    read: z.array(z.object({ phase: z.number().int().min(1).max(12), part: z.string() })).min(1),
    free: z.object({ url: z.url(), text: z.string() }).optional(),
  }).strict(),
});
export const collections = { bai, duAn, sach };
