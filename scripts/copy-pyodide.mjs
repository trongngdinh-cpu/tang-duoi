// Chép Pyodide từ node_modules sang public để trang không phụ thuộc CDN.
import { cp, mkdir } from 'node:fs/promises';
const from = new URL('../node_modules/pyodide/', import.meta.url);
const to = new URL('../public/pyodide/', import.meta.url);
await mkdir(to, { recursive: true });
for (const f of ['pyodide.mjs', 'pyodide.asm.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json']) {
  await cp(new URL(f, from), new URL(f, to));
}
