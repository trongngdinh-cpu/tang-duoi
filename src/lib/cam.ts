/**
 * Luật của đề: bài nào có câu "không dùng ..." thì khai ở đây, máy chấm sẽ đọc code và bắt.
 * Cách viết: `sorted` là một tên, `.sort` là method, `import heapq` là thư viện, `np.linalg` là một phần của module,
 * Riêng tim-top-k chỉ cấm `for` ở phần tính điểm, đã có test tốc độ lo. `for`, `while`, `class`, `global`, `if`, `and/or`, `**`, `+`, `/`, `@` là cú pháp. Hàm đọc ở src/lib/py/soi.py
 */
const NUMPY = ['import numpy'], SK = ['import sklearn'], XEP = ['sorted', '.sort', 'import heapq'];
export const CAM: Record<string, string[]> = {
  'loop-mini': ['import asyncio'], 'tap-con': ['import itertools'], 'hoan-vi': ['import itertools'], 'nghich-dao-2': NUMPY, 'chuyen-vi': [...NUMPY, 'zip'],
  'giai-thua': ['for', 'while', 'import math'], 'luy-thua': ['**', 'pow', '.pow'], 'sua-gop': ['sorted', '.sort'], 'roc-auc': SK, 'gioi-han-dong-thoi': ['asyncio.Semaphore', 'Semaphore', 'asyncio.BoundedSemaphore'],
  cosine: NUMPY, 'chon-so-chieu': SK, 'gradient-hoi-quy': ['for', 'while'], 'ma-tran-jacobi': ['for', 'while'], 'loss-ben-voi-so-la': ['for', 'while'],
  'may-dem': ['class', 'global'], 'bang-bam': ['dict', 'set', 'import collections'], 'heap-tu-viet': ['import heapq', '.sort', 'sorted', 'min'], 'khu-gauss': NUMPY, 'hang-ma-tran': ['np.linalg', 'numpy.linalg'],
  'duong-cong': ['np.polyfit', 'numpy.polyfit'], 'lru-cache': ['import collections'], 'lon-nhat': ['max', 'sorted', '.index', '.sort'], 'sigmoid-an-toan': NUMPY, 'nhan-ma-tran': NUMPY, 'tich-tru-minh': ['/'],
  'tach-url': ['import urllib'], 'merge-sort': XEP, 'tron-k-day': XEP, 'doi-nhi-phan': ['bin', 'format', '.format'], 'tu-nhi-phan': ['int'], 'truyen-rong': NUMPY, 'khoang-cach-cap': ['for', 'while'],
  perceptron: NUMPY, 'bo-cong': ['if', 'and/or'], 'phan-vi': NUMPY, 'hang-doi-vong': ['import collections', '.insert'], 'quick-sort-ngau-nhien': XEP, 'gan-bang': ['math.isclose', 'isclose'],
  'can-nguyen': ['math.sqrt', 'math.isqrt', '**', 'pow'], 'nhan-lap': ['np.linalg.eig', 'np.linalg.eigh', 'np.linalg.eigvals', 'np.linalg.svd'], 'chuan-vector': NUMPY, 'lang-gieng': ['for', 'while'], 'to-hop': NUMPY,
  'chia-thung': ['np.histogram', 'numpy.histogram', '.hist'], 'tong-chan': ['sum'], 'tong-chu-so': ['str'], 'bam-mat-khau': ['hashlib.pbkdf2_hmac', 'pbkdf2_hmac'],
};
const TEN: Record<string, string> = { for: 'vòng for', while: 'vòng while', class: 'class', global: 'global', if: 'if', 'and/or': 'and, or' };
/** Câu hiện trong bảng test */
export const tenCam = (c: string[]) => [...new Set(c.map((x) => TEN[x] ?? x.replace(/^import /, '').replace(/^\./, '')))].join(', ');
