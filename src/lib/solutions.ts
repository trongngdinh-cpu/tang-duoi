/** Lời giải nằm ở file riêng và chỉ được tải khi đã mở khóa */
const files = import.meta.glob<string>('../solutions/*.py', { query: '?raw', import: 'default' });
export const loadSolution = (id: string) => files[`../solutions/${id}.py`]();
