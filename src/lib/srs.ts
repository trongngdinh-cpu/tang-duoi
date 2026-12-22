import { type Card, Rating, State, fsrs } from 'ts-fsrs';

/** Lịch ôn theo FSRS. Lưu ngày dưới dạng số để gộp hai máy và xuất JSON cho dễ. */
export interface CardState { due: number; stability: number; difficulty: number; elapsed: number; scheduled: number; steps: number; reps: number; lapses: number; state: number; last: number }
export type Grade = 'again' | 'hard' | 'good' | 'easy';
const RATE = { again: Rating.Again, hard: Rating.Hard, good: Rating.Good, easy: Rating.Easy } as const;
// Bỏ các bước ôn lại trong vài phút: người học không ngồi chờ, thẻ sai thì hẹn sang hôm sau.
const engine = fsrs({ enable_short_term: false, enable_fuzz: false, request_retention: 0.9 });

const toCard = (s: CardState): Card => ({ due: new Date(s.due), stability: s.stability, difficulty: s.difficulty, elapsed_days: s.elapsed, scheduled_days: s.scheduled, learning_steps: s.steps, reps: s.reps, lapses: s.lapses, state: s.state as State, ...(s.last && { last_review: new Date(s.last) }) }) as Card;
const fromCard = (c: Card): CardState => ({ due: c.due.getTime(), stability: c.stability, difficulty: c.difficulty, elapsed: c.elapsed_days ?? 0, scheduled: c.scheduled_days, steps: c.learning_steps ?? 0, reps: c.reps, lapses: c.lapses, state: c.state, last: c.last_review ? new Date(c.last_review).getTime() : 0 });

export const grade = (s: CardState, g: Grade, now: number): CardState => fromCard(engine.next(toCard(s), new Date(now), RATE[g]).card);
export const startCard = (now: number, ok: boolean): CardState =>
  grade({ due: now, stability: 0, difficulty: 0, elapsed: 0, scheduled: 0, steps: 0, reps: 0, lapses: 0, state: State.New, last: 0 }, ok ? 'good' : 'again', now);

export function parseCard(x: unknown): CardState | null {
  if (typeof x !== 'object' || x === null) return null;
  const o = x as Record<string, unknown>, keys = ['due', 'stability', 'difficulty', 'elapsed', 'scheduled', 'steps', 'reps', 'lapses', 'state', 'last'] as const;
  if (!keys.every((k) => typeof o[k] === 'number' && Number.isFinite(o[k]))) return null;
  return Object.fromEntries(keys.map((k) => [k, o[k]])) as unknown as CardState;
}
