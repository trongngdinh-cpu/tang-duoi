/** Các gói phải tải thêm, dò theo dòng import. Gói nằm ở vendor/pyodide, lấy từ bản phát hành chính thức của Pyodide 314.0.8 */
const SIZE: Record<string, [string, number]> = { numpy: ['numpy', 3], pandas: ['pandas', 8], sklearn: ['scikit-learn', 22], scipy: ['scipy', 17], pydantic: ['pydantic', 2], httpx: ['httpx', 1], starlette: ['starlette', 1], fastapi: ['fastapi', 3], matplotlib: ['matplotlib', 13] };
export const packagesIn = (text: string) => Object.keys(SIZE).filter((m) => new RegExp(`\\b(?:import|from)\\s+${m}\\b`).test(text)).map((m) => SIZE[m][0]);
/** Các module nặng mà đoạn code sẽ import, ví dụ sklearn.linear_model */
export const modulesIn = (text: string) => [...new Set([...text.matchAll(/\b(?:import|from)\s+((?:numpy|pandas|sklearn|scipy|pydantic|httpx|starlette|fastapi|matplotlib)(?:\.\w+)*)/g)].map((m) => m[1]))];
export const megabytes = (text: string) => Math.max(0, ...Object.keys(SIZE).filter((m) => packagesIn(text).includes(SIZE[m][0])).map((m) => SIZE[m][1]));
