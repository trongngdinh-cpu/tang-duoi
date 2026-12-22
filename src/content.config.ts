import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const link = z.object({ title: z.string(), url: z.url(), note: z.string(), checked: z.string().regex(/^\d{4}-\d{2}-\d{2}$/) });
const bai = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/bai' }),
  schema: z.object({
    title: z.string(), phase: z.number().int().min(1).max(12), order: z.number(), minutes: z.number().positive().default(70),
    summary: z.string(), pattern: z.string(), needs: z.array(z.string()).default([]), mainTask: z.string(),
    /** Minh họa có trang riêng ở Phòng thí nghiệm */
    lab: z.object({ id: z.string(), title: z.string(), text: z.string() }).optional(),
    videos: z.array(z.object({ id: z.string().length(11), title: z.string(), channel: z.string().default('Corey Schafer'), start: z.number().int().min(0).default(0), range: z.string(), why: z.string(), ask: z.string() })).max(2).default([]),
    /** Phần nên đọc trong Python Crash Course, dạng "Chương 3 | vì sao" */
    pcc: z.string().includes(' | ').optional(),
    books: z.array(z.object({ title: z.string(), author: z.string(), part: z.string(), why: z.string(), url: z.url() })).default([]),
    sources: z.array(link).min(1),
  }).strict(),
});
const duAn = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/du-an' }),
  schema: z.object({ title: z.string(), phase: z.number().int().min(1).max(12), hours: z.string(), summary: z.string(), needs: z.array(z.string()).default([]), sources: z.array(link).min(1) }).strict(),
});
export const collections = { bai, duAn };
