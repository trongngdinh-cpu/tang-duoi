import { fn, lesson, type T } from './_make';
/** Cây viết theo từng tầng như LeetCode, None là chỗ trống */
const pre = 'from collections import deque\nN = ns["Nut"]\ndef cay(a):\n    if not a or a[0] is None: return None\n    g = N(a[0]); q = deque([g]); i = 1\n    while q and i < len(a):\n        n = q.popleft()\n        for ben in ("left", "right"):\n            if i < len(a):\n                if a[i] is not None:\n                    c = N(a[i]); setattr(n, ben, c); q.append(c)\n                i += 1\n    return g\ndef ve(g):\n    ra, q = [], deque([g])\n    while q:\n        n = q.popleft(); ra.append(n.val if n else None)\n        if n: q.append(n.left); q.append(n.right)\n    while ra and ra[-1] is None: ra.pop()\n    return ra\n';
export const t = (name: string, show: string, want: string, code: string): T => [name, show, want, `${pre}${code}\nassert got == want, f"ra {got}, đúng là {want}"`];
export const nut = 'class Nut:\n    def __init__(self, val, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n\n';
export default lesson('cay', [
  fn('do-sau', 'Chiều sâu của cây', undefined, 'do_sau(goc)', ['Trả về số tầng của cây. Cây rỗng (`None`) có 0 tầng, cây một nút có 1 tầng.'],
    [t('Như mẫu', '[3, 9, 20, None, None, 15, 7]', '3', 'got, want = fn(cay([3, 9, 20, None, None, 15, 7])), 3'), t('Rỗng', 'None', '0', 'got, want = fn(None), 0'), t('Một nút', '[1]', '1', 'got, want = fn(cay([1])), 1'), t('Lệch một bên', '[1, None, 2, None, 3]', '3', 'got, want = fn(cay([1, None, 2, None, 3])), 3')],
    ['Cây rỗng thì trả về bao nhiêu? Đó là trường hợp dừng.', 'Nếu biết chiều sâu của cây con trái và phải thì chiều sâu của cả cây là gì?', 'Lấy bên sâu hơn, cộng thêm 1 cho chính nút này.'],
    { starter: nut + 'def do_sau(goc):\n    ...\n', example: ['[3, 9, 20, None, None, 15, 7]', '3'], trial: 'do_sau(Nut(1, Nut(2)))' }),
  fn('lat-cay', 'Lật cây như soi gương', 'Dễ', 'lat(goc)', ['Đổi chỗ con trái và con phải ở **mọi** nút rồi trả về gốc.'],
    [t('Như mẫu', '[4, 2, 7, 1, 3, 6, 9]', '[4, 7, 2, 9, 6, 3, 1]', 'got, want = ve(fn(cay([4, 2, 7, 1, 3, 6, 9]))), [4, 7, 2, 9, 6, 3, 1]'), t('Rỗng', 'None', 'None', 'got, want = fn(None), None'), t('Chỉ có một con', '[1, 2]', '[1, None, 2]', 'got, want = ve(fn(cay([1, 2]))), [1, None, 2]')],
    ['Ở một nút, việc cần làm chỉ là đổi hai mũi tên.', 'Rồi làm y như vậy cho từng con.', 'Nhớ trả về gốc, kể cả khi cây rỗng.'],
    { starter: nut + 'def lat(goc):\n    ...\n', example: ['[4, 2, 7, 1, 3, 6, 9]', '[4, 7, 2, 9, 6, 3, 1]'], trial: 'lat(Nut(1, Nut(2))).right.val' }),
  fn('duyet-tang', 'Duyệt theo từng tầng', 'Vừa', 'cac_tang(goc)', ['Trả về list các tầng, mỗi tầng là list giá trị từ trái sang phải.'],
    [t('Như mẫu', '[3, 9, 20, None, None, 15, 7]', '[[3], [9, 20], [15, 7]]', 'got, want = fn(cay([3, 9, 20, None, None, 15, 7])), [[3], [9, 20], [15, 7]]'), t('Rỗng', 'None', '[]', 'got, want = fn(None), []'), t('Lệch', '[1, None, 2]', '[[1], [2]]', 'got, want = fn(cay([1, None, 2])), [[1], [2]]')],
    ['Dùng queue. Khi bắt đầu một tầng, queue đang chứa đúng những nút nào?', 'Ghi lại độ dài của queue trước khi xử lý tầng đó.', 'Lấy ra đúng bấy nhiêu nút, thêm con của chúng vào cuối.'],
    { starter: nut + 'def cac_tang(goc):\n    ...\n', example: ['[3, 9, 20, None, None, 15, 7]', '[[3], [9, 20], [15, 7]]'], trial: 'cac_tang(Nut(1, Nut(2)))' }),
  fn('duong-kinh-cay', 'Đường đi dài nhất trong cây', 'Khó', 'duong_kinh(goc)', ['Đường đi giữa hai nút bất kỳ, tính bằng số **cạnh**. Trả về độ dài lớn nhất. Đường đi không nhất thiết qua gốc. Phải là O(n).'],
    [t('Như mẫu', '[1, 2, 3, 4, 5]', '3', 'got, want = fn(cay([1, 2, 3, 4, 5])), 3'), t('Không qua gốc', '[1, 2, None, 3, 4, 5, None, None, 6]', '4', 'got, want = fn(cay([1, 2, None, 3, 4, 5, None, None, 6])), 4'), t('Một nút', '[1]', '0', 'got, want = fn(cay([1])), 0'), t('Rỗng', 'None', '0', 'got, want = fn(None), 0'), t('16 000 nút', 'cây đầy đủ 14 tầng', '26', 'got, want = fn(cay(list(range(2**14 - 1)))), 26')],
    ['Đường dài nhất có điểm cao nhất ở nút x thì dài bằng tổng chiều cao hai nhánh của x.', 'Gọi hàm tính chiều cao cho từng nút là O(n²) với cây lệch. Có thể tính cả hai thứ trong một lượt.', 'Hàm phụ trả về chiều cao, và tiện tay cập nhật kết quả lớn nhất ở biến ngoài.'],
    { starter: nut + 'def duong_kinh(goc):\n    ...\n', example: ['[1, 2, 3, 4, 5]', '3'], trial: 'duong_kinh(Nut(1, Nut(2)))' }),
]);
