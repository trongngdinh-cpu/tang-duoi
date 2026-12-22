/** Máy stack tí hon để chấm bài "xếp lệnh": chạy thứ tự người học xếp rồi xem kết quả. */
export interface Op { op: string; arg?: string; val?: number }
export type PuzzleResult = { ok: boolean; message: string };

export function runOps(ops: Op[], names: Record<string, number>): { names: Record<string, number>; stack: number[]; error?: string } {
  const env = { ...names };
  const stack: number[] = [];
  for (const [i, o] of ops.entries()) {
    const at = `Lệnh ${i + 1} (${o.op}${o.arg ? ' ' + o.arg : ''})`;
    if (o.op === 'LOAD_SMALL_INT') stack.push(o.val!);
    else if (o.op === 'LOAD_NAME') {
      if (!(o.arg! in env)) return { names: env, stack, error: `${at}: chưa có tên ${o.arg}.` };
      stack.push(env[o.arg!]);
    } else if (o.op === 'BINARY_OP') {
      if (stack.length < 2) return { names: env, stack, error: `${at}: cần 2 giá trị trên stack nhưng mới có ${stack.length}.` };
      const b = stack.pop()!, a = stack.pop()!;
      stack.push(o.arg === '*' ? a * b : a + b);
    } else if (o.op === 'STORE_NAME') {
      if (!stack.length) return { names: env, stack, error: `${at}: stack đang rỗng, không có gì để gắn tên.` };
      env[o.arg!] = stack.pop()!;
    }
  }
  return { names: env, stack };
}

/** Thử với nhiều giá trị x để không ăn may */
export function checkPuzzle(ops: Op[], fn: (x: number) => number): PuzzleResult {
  for (const x of [5, 0, -3, 12]) {
    const r = runOps(ops, { x });
    if (r.error) return { ok: false, message: r.error };
    if (!('y' in r.names)) return { ok: false, message: 'Chạy xong mà chưa có tên y.' };
    if (r.stack.length) return { ok: false, message: `Chạy xong mà stack vẫn còn ${r.stack.length} giá trị chưa ai dùng.` };
    if (r.names.y !== fn(x)) return { ok: false, message: `Với x = ${x}, thứ tự này cho y = ${r.names.y}, đúng ra phải là ${fn(x)}.` };
  }
  return { ok: true, message: 'Đúng. Đây cũng là một thứ tự mà máy ảo chạy ra đúng kết quả.' };
}
