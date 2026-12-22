import { fn, lesson } from './_make';
export default lesson('dong-thoi', [
  fn('khoa-theo-thu-tu', 'Chuyển tiền không deadlock', undefined, 'chuyen(tk, khoa, a, b, tien)', ['`tk` là dict số tài khoản sang số dư, `khoa` là dict số tài khoản sang khóa (dùng được với `with`). Chuyển `tien` từ `a` sang `b`. Trả về `True` nếu chuyển được, `False` nếu không đủ tiền hoặc `a == b`.', 'Phải giữ cả hai khóa khi đọc và ghi, và luôn cầm khóa của **số tài khoản nhỏ hơn trước**. Bài chấm theo dõi thứ tự cầm khóa.'],
    (() => {
      const kho = 'class K:\n    def __init__(s, n): s.n = n\n    def __enter__(s):\n        assert s.n not in giu, f"cầm khóa {s.n} hai lần, luồng sẽ tự chờ chính nó"\n        giu.append(s.n); nk.append(s.n)\n    def __exit__(s, *a): giu.remove(s.n)\nclass TK(dict):\n    def __getitem__(s, k):\n        assert k in giu, f"đọc tài khoản {k} khi chưa cầm khóa của nó"\n        return dict.__getitem__(s, k)\n    def __setitem__(s, k, v):\n        assert k in giu, f"ghi tài khoản {k} khi chưa cầm khóa của nó"\n        dict.__setitem__(s, k, v)\ngiu, nk = [], []\ntk = TK({1: 100, 2: 50}); kh = {1: K(1), 2: K(2)}\n';
      return [
        ['Chuyển được', '1 → 2, 30 đồng', 'True, còn 70 và 80', kho + 'got = fn(tk, kh, 1, 2, 30)\nassert (got, dict(tk)) == (True, {1: 70, 2: 80}), f"ra {got}, {dict(tk)}"\nassert not giu, "chưa nhả hết khóa"'],
        ['Không đủ tiền', '2 → 1, 60 đồng', 'False, không đổi', kho + 'got = fn(tk, kh, 2, 1, 60)\nassert (got, dict(tk)) == (False, {1: 100, 2: 50}), f"ra {got}, {dict(tk)}"'],
        ['Thứ tự cầm khóa', '2 → 1', 'cầm khóa 1 trước', kho + 'fn(tk, kh, 2, 1, 10)\nassert nk == [1, 2], f"cầm khóa theo thứ tự {nk}, hai người chuyển ngược chiều nhau sẽ kẹt"'],
        ['Chuyển cho chính mình', '1 → 1', 'False, không kẹt', kho + 'got = fn(tk, kh, 1, 1, 10)\nassert got is False and dict(tk) == {1: 100, 2: 50}'],
      ] as [string, string, string, string][];
    })(),
    ['Trường hợp a == b phải xử lý trước, vì cầm một khóa hai lần là tự kẹt.', 'min(a, b) và max(a, b) cho thứ tự cầm.', 'Kiểm tra số dư ở bên trong cả hai khóa, không phải trước đó.'],
    { example: ['chuyen({1: 100, 2: 50}, khoa, 1, 2, 30)', 'True'], trial: 'chuyen.__name__' }),
  fn('tim-xen-ke-sai', 'Mọi cách xen kẽ', 'Dễ', 'xen_ke(a, b)', ['Hai luồng có các bước `a` và `b`. Trả về list mọi cách xen kẽ, mỗi cách là một list, giữ đúng thứ tự trong từng luồng. Thứ tự kết quả không quan trọng.'],
    [['Hai và một', '["a1", "a2"], ["b1"]', '3 cách', 'got = fn(["a1", "a2"], ["b1"])\nassert sorted(got) == [["a1", "a2", "b1"], ["a1", "b1", "a2"], ["b1", "a1", "a2"]], f"ra {got}"'], ['Một bên rỗng', '[], ["b"]', '[["b"]]'], ['Cả hai rỗng', '[], []', '[[]]'], ['Hai luồng 3 bước', '20 cách', 'đủ, không trùng', 'got = fn([1, 2, 3], [4, 5, 6])\nassert len(got) == 20 == len(set(map(tuple, got))), f"có {len(got)} cách"']],
    ['Bước đầu tiên là của a hoặc của b.', 'Chọn a[0] thì phần còn lại là mọi cách xen kẽ của a[1:] và b.', 'Một bên hết thì chỉ còn một cách. Mười bước mỗi luồng là đã có hơn 180 000 cách: vì vậy test ngẫu nhiên khó bắt được lỗi.']),
  fn('phat-hien-deadlock', 'Ai đang chờ ai', 'Vừa', 'ket(giu, cho)', ['`giu` là dict khóa sang luồng đang giữ nó. `cho` là dict luồng sang khóa nó đang chờ. Trả về list các luồng bị kẹt trong một vòng chờ, xếp tăng dần. Luồng chờ một người đang kẹt nhưng không nằm trong vòng thì không tính.'],
    [['Hai luồng chờ nhau', '{"K1": "A", "K2": "B"}, {"A": "K2", "B": "K1"}', '["A", "B"]'], ['Chỉ chờ, không kẹt', '{"K1": "A"}, {"B": "K1"}', '[]'], ['Người thứ ba đứng ngoài vòng', '{"K1": "A", "K2": "B"}, {"A": "K2", "B": "K1", "C": "K1"}', '["A", "B"]'], ['Ba người', '{"x": "A", "y": "B", "z": "C"}, {"A": "y", "B": "z", "C": "x"}', '["A", "B", "C"]'], ['Chờ khóa không ai giữ', '{}, {"A": "x"}', '[]'], ['Tự chờ chính mình', '{"x": "A"}, {"A": "x"}', '["A"]']],
    ['Vẽ mũi tên từ luồng tới luồng: A chờ khóa do B giữ thì A → B. Mỗi luồng có nhiều nhất một mũi tên.', 'Một luồng nằm trong vòng khi đi theo mũi tên từ nó thì quay lại đúng nó.', 'Đi tối đa bằng số luồng bước là đủ biết.']),
  fn('gioi-han-dong-thoi', 'Tối đa n lần gọi cùng lúc', 'Khó', 'chay_gioi_han(viec, n)', ['`viec` là list các hàm `async` không đối số. Viết hàm **async** chạy tất cả, tại mỗi thời điểm không quá `n` việc đang chạy, và trả về list kết quả theo đúng thứ tự của `viec`. Không dùng `asyncio.Semaphore`: dùng `asyncio.Queue` và `n` người làm, hoặc cách khác của bạn.'],
    (() => {
      const pre = 'import asyncio, time\ndang = nhieu = 0\ndef lam(i, t):\n    async def f():\n        global dang, nhieu\n        dang += 1; nhieu = max(nhieu, dang)\n        await asyncio.sleep(t)\n        dang -= 1\n        return i\n    return f\n';
      return [
        ['Giữ đúng thứ tự', '3 việc, n = 2', '[0, 1, 2]', pre + 'got = asyncio.run(fn([lam(0, 0.03), lam(1, 0.01), lam(2, 0.0)], 2))\nassert got == [0, 1, 2], f"ra {got}"'],
        ['Không quá n', '8 việc, n = 3', 'nhiều nhất 3 việc cùng lúc', pre + 'asyncio.run(fn([lam(i, 0.01) for i in range(8)], 3))\nassert nhieu == 3, f"có lúc {nhieu} việc cùng chạy"'],
        ['Thật sự chạy cùng lúc', '4 việc 0,1 giây, n = 4', 'xong trong 0,3 giây', pre + 't = time.perf_counter()\nasyncio.run(fn([lam(i, 0.1) for i in range(4)], 4))\nassert time.perf_counter() - t < 0.3, "chạy lần lượt"'],
        ['Không có việc', '[], n = 3', '[]', pre + 'got = asyncio.run(fn([], 3))\nassert got == [], f"ra {got}"'],
      ] as [string, string, string, string][];
    })(),
    ['Tưởng tượng n người làm cùng lấy việc từ một chồng.', 'Mỗi người làm là một coroutine: lặp lấy việc tiếp theo, làm, ghi kết quả vào đúng chỗ.', 'Tạo list kết quả sẵn n ô. Một iterator dùng chung của enumerate(viec) là đủ làm chồng việc.'],
    { starter: 'import asyncio\n\nasync def chay_gioi_han(viec, n):\n    ...\n', example: ['await chay_gioi_han([f, g, h], 2)', '[kết quả f, kết quả g, kết quả h]'], trial: 'chay_gioi_han.__name__' }),
]);
