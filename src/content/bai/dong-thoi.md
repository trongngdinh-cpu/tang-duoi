---
title: Đồng thời và race condition
phase: 2
order: 6
summary: Hai người cùng sửa một con số thì mất tiền. Khóa, deadlock, và vì sao thread trong Python không cộng nhanh hơn.
pattern: đọc sửa ghi phải liền nhau, khóa theo thứ tự
needs: [tien-trinh, asyncio]
mainTask: khoa-theo-thu-tu
lab:
  id: dong-thoi
  title: Race condition
  text: Hai luồng cùng rút tiền. Đổi thứ tự xen kẽ để thấy lúc nào mất tiền.
books:
  - "Operating Systems: Three Easy Pieces | Remzi và Andrea Arpaci-Dusseau | Phần Concurrency, chương Locks và Common Concurrency Problems | Ví dụ ngắn, có cả bốn điều kiện gây deadlock. Miễn phí. | https://pages.cs.wisc.edu/~remzi/OSTEP/"
videos:
  - "IEEhzQoKtQU | Python Threading Tutorial: Run Code Concurrently Using the Threading Module | Corey Schafer | Cả video | Chạy thật bằng Python, thấy rõ lợi ích khi việc chủ yếu là chờ. | Nếu việc là tính toán nặng chứ không phải chờ, thread có giúp không?"
sources:
  - "threading | https://docs.python.org/3/library/threading.html | Lock, RLock và ghi chú về GIL"
  - "Python support for free threading | https://docs.python.org/3/howto/free-threading-python.html | Bản CPython không có GIL, vẫn là bản cài riêng"
---

# 1. Hai người, một tài khoản
> Tài khoản còn 100. Vợ rút 80 ở ATM này, chồng rút 80 ở ATM kia, cùng một giây.

:::hoi doan-1 tay
Cả hai máy cùng đọc số dư là 100, thấy đủ, cùng đưa 80, rồi cùng ghi lại 20. Chuyện gì vừa xảy ra?
- [ ] Không sao, tài khoản còn 20 là đúng :: Đã đưa ra 160 đồng từ tài khoản chỉ có 100.
- [x] Ngân hàng mất 60 :: Mỗi máy làm đúng từng bước. Lỗi nằm ở chỗ hai chuỗi bước **xen vào nhau**. Đây là *race condition*.
- [ ] Máy thứ hai sẽ báo lỗi :: Nó đã đọc số dư trước khi máy thứ nhất ghi.
:::

:::hoi nhac-1 tay
Nhắc bài Tiến trình. Cái gì dùng chung bộ nhớ với nhau?
- [ ] Hai tiến trình :: Mỗi tiến trình có bộ nhớ riêng.
- [x] Hai luồng trong cùng một tiến trình :: Tiện khi chia sẻ dữ liệu, và cũng là nơi race condition sinh ra.
- [ ] Hai máy tính :: Càng không.
:::

# 2. Đồng thời khác song song
> Một đầu bếp nấu ba món, hay ba đầu bếp mỗi người một món.

**Đồng thời** (concurrency): nhiều việc cùng đang dở, xen kẽ nhau. Một người vẫn làm được: đặt nồi cơm xong thì quay sang thái rau.

**Song song** (parallelism): nhiều việc thật sự chạy cùng một lúc. Phải có nhiều nhân.

`asyncio` là đồng thời mà không song song. GPU là song song. Race condition xảy ra được ở **cả hai**, vì chỉ cần các bước xen vào nhau.

# 3. Vì sao một dòng code cũng xen vào được
> `so_du -= 80` trông như một bước, thật ra là ba.

## Vùng nguy hiểm

**Race condition** là khi kết quả phụ thuộc vào việc ai chạy trước, mà bạn không điều khiển được ai chạy trước. Cần đủ ba điều kiện: có dữ liệu **chung**, có ít nhất một bên **sửa**, và việc sửa gồm **nhiều bước**. Bỏ được một trong ba là hết bệnh.

Đoạn code đụng vào dữ liệu chung gọi là **vùng găng** (*critical section*). Mục tiêu là làm cho nó thật ngắn, và mỗi lúc chỉ một người ở trong.

:::chay mat_tien.py
import threading, time
so_du = 0
khoa = threading.Lock()  #: Một cái chìa. Ai cầm thì người khác phải đứng chờ.
def nap(co_khoa):
    global so_du
    for _ in range(20):
        if co_khoa:
            khoa.acquire()  #: Xin chìa. Chưa có thì đứng đây.
        cu = so_du  #: Bước 1: đọc.
        time.sleep(0.0001)  #: Giả làm chỗ bị ngắt giữa chừng. Trên máy thật, hệ điều hành ngắt lúc nào tùy ý nó.
        so_du = cu + 1  #: Bước 3: ghi. Nếu trong lúc ngủ có người khác đã ghi, kết quả của họ bị đè mất.
        if co_khoa:
            khoa.release()  #: Trả chìa. Quên dòng này là cả chương trình treo, nên code thật dùng `with khoa:`.
for co_khoa in (False, True):
    so_du = 0
    try:
        ds = [threading.Thread(target=nap, args=(co_khoa,)) for _ in range(5)]  #: Năm luồng, mỗi luồng cộng 20 lần. Đáp án đúng là 100.
        for t in ds: t.start()  #: Bắt đầu chạy.
        for t in ds: t.join()  #: Chờ luồng đó xong.
        print("có khóa " if co_khoa else "không khóa", so_du)
    except RuntimeError:  #: Trình duyệt không cho Python tạo luồng. Chép đoạn này ra máy bạn để thấy số thật.
        print("trang web này không tạo được luồng, hãy chạy trên máy bạn")
        break
:::

**Deadlock** là khi A cầm chìa 1 chờ chìa 2, còn B cầm chìa 2 chờ chìa 1. Cả hai đứng mãi. Cách tránh đơn giản nhất: mọi người luôn lấy chìa theo **cùng một thứ tự**.


1. Đọc `so_du`
2. Trừ 80
3. Ghi lại

Hệ điều hành có thể dừng luồng của bạn ở **bất kỳ** chỗ nào giữa ba bước. Cách sửa là làm cho cả nhóm bước thành một khối không ai chen vào được:

- **Khóa** (lock): ai muốn vào phải cầm chìa. Chỉ có một chìa.
- **Để một người lo**: mọi yêu cầu gửi vào queue, một luồng duy nhất xử lý. Không cần khóa.
- **Nhờ database**: giao dịch (transaction) làm đúng việc này, bài SQL sẽ nói.

Còn **GIL**: CPython có một khóa chung để mỗi lúc chỉ một luồng chạy được bytecode. Nó bảo vệ bên trong Python, **không** bảo vệ ba bước đọc, trừ, ghi của bạn.

:::hoi vi-sao tay
Có GIL rồi thì dùng luồng trong Python được ích gì?
- [ ] Không ích gì cả :: Vẫn có ích khi chờ mạng, chờ file.
- [x] Có ích khi các luồng chủ yếu ngồi chờ, vì lúc chờ thì chúng nhả GIL ra :: Còn việc tính toán thuần Python thì nhiều luồng không nhanh hơn một. NumPy cũng nhả GIL khi đang tính.
- [ ] Nhanh gấp số nhân của CPU, vì mỗi luồng được giao cho một nhân riêng để tính :: Chỉ đúng với bản Python đặc biệt không có GIL.
:::

# 4. Xen kẽ thế nào thì mất tiền
> Chuỗi số là thứ tự hai luồng được chạy, mỗi lần một bước.

:::thuat
## Không khóa
goi: chay(so_du, thu_tu)
nhap: so_du = 100 :: Số dư ban đầu
nhap: thu_tu = [1, 2, 1, 2, 1, 2] :: Luồng nào chạy ở mỗi bước
mau: Xong người này mới tới người kia | thu_tu=[1, 1, 1, 2, 2, 2]
mau: Chen vào giữa | thu_tu=[1, 2, 2, 2, 1, 1]
kiem: sorted(thu_tu) == [1, 1, 1, 2, 2, 2] :: Mỗi luồng chạy đúng 3 bước: ba số 1 và ba số 2.
ve: thu [{"role": f"luồng {a}", "content": b} for a, b in nhat_ky] | ten=Nhật ký
ve: tu {"số dư trong bộ nhớ": nho["so_du"], "luồng 1 đang nhớ": rieng[1], "luồng 2 đang nhớ": rieng[2], "tiền đã đưa ra": nho["dua"]} | ten=Trạng thái
---
def chay(so_du, thu_tu):
    nho, rieng, buoc, nhat_ky = {"so_du": so_du, "dua": 0}, {1: "-", 2: "-"}, {1: 0, 2: 0}, []  #: Số dư {so_du}. Hai luồng cùng muốn rút 80.
    for i in thu_tu:
        buoc[i] += 1
        if buoc[i] == 1:
            rieng[i] = nho["so_du"]
            nhat_ky.append((i, f"đọc số dư: {rieng[i]}"))  #: Luồng {i} đọc số dư, được {rieng[i]}.
        elif buoc[i] == 2:
            du = rieng[i] >= 80
            rieng[i] = rieng[i] - 80 if du else "thôi"
            nho["dua"] += 80 if du else 0
            nhat_ky.append((i, f"đủ tiền, đưa ra 80, tính còn {rieng[i]}" if du else "không đủ, từ chối"))  #: Luồng {i} kiểm tra số nó đang nhớ. {"Đủ, đưa ra 80." if du else "Không đủ, từ chối."}
        elif rieng[i] != "thôi":
            nho["so_du"] = rieng[i]
            nhat_ky.append((i, f"ghi số dư: {rieng[i]}"))  #: Luồng {i} ghi {rieng[i]} vào bộ nhớ{", đè lên số cũ" if len(nhat_ky) > 4 else ""}.
    return nho  #: Đưa ra {nho["dua"]}, còn lại {nho["so_du"]}, tổng {nho["dua"] + nho["so_du"]}. {"Đúng bằng ban đầu." if nho["dua"] + nho["so_du"] == so_du else f"Ban đầu chỉ có {so_du}!"}
## Có khóa
goi: chay(so_du, thu_tu)
nhap: so_du = 100 :: Số dư ban đầu
nhap: thu_tu = [1, 2, 1, 2, 1, 2] :: Luồng nào được gọi ở mỗi bước
mau: Chen vào giữa | thu_tu=[1, 2, 2, 2, 1, 1]
kiem: sorted(thu_tu) == [1, 1, 1, 2, 2, 2] :: Mỗi luồng chạy đúng 3 bước: ba số 1 và ba số 2.
ve: thu [{"role": f"luồng {a}", "content": b} for a, b in nhat_ky] | ten=Nhật ký
ve: tu {"số dư": nho["so_du"], "ai cầm khóa": khoa, "đang chờ khóa": cho, "tiền đã đưa ra": nho["dua"]} | ten=Trạng thái
---
def chay(so_du, thu_tu):
    nho, khoa, cho, buoc, nhat_ky = {"so_du": so_du, "dua": 0}, "không ai", "không ai", {1: 0, 2: 0}, []  #: Số dư {so_du}. Muốn đọc hay ghi đều phải cầm khóa.
    viec = list(thu_tu)
    while viec:
        i = viec.pop(0)
        if khoa not in ("không ai", i):
            cho = i  #: Luồng {i} muốn chạy nhưng khóa đang ở luồng {khoa}. Phải đứng chờ.
            viec.append(i)
            continue
        khoa, buoc[i] = i, buoc[i] + 1
        cho = "không ai" if cho == i else cho
        if buoc[i] == 1:
            rieng = nho["so_du"]
            nhat_ky.append((i, f"cầm khóa, đọc số dư: {rieng}"))  #: Luồng {i} cầm khóa, đọc được {rieng}.
        elif buoc[i] == 2:
            du = rieng >= 80
            nho["dua"] += 80 if du else 0
            nhat_ky.append((i, "đủ tiền, đưa ra 80" if du else "không đủ, từ chối"))  #: Luồng {i}: {"đủ, đưa ra 80" if du else "không đủ, từ chối"}. Không ai chen vào được.
        else:
            nho["so_du"] = rieng - 80 if du else rieng
            khoa = "không ai"
            nhat_ky.append((i, f"ghi {nho['so_du']}, nhả khóa"))  #: Luồng {i} ghi {nho["so_du"]} rồi nhả khóa.
    return nho  #: Đưa ra {nho["dua"]}, còn lại {nho["so_du"]}, tổng {nho["dua"] + nho["so_du"]}. Đúng bằng ban đầu.
:::

Đổi thứ tự ở chương trình đầu: có thứ tự đúng, có thứ tự sai. Đó là điều đáng sợ của race condition: test chạy một trăm lần vẫn qua, tới khi đông khách mới sai.

# 5. Tự code: chuyển tiền không deadlock
> Hai khóa thì phải nghĩ về thứ tự cầm.

A chuyển cho B: cầm khóa A, rồi khóa B. Cùng lúc B chuyển cho A: cầm khóa B, rồi khóa A. Mỗi bên cầm một khóa và chờ khóa kia. **Mãi mãi.** Đó là *deadlock*.

Cách sửa đơn giản nhất: mọi người luôn cầm khóa theo **cùng một thứ tự**, ví dụ số tài khoản nhỏ trước.

:::code khoa-theo-thu-tu
:::

# 6. Trong AI: race condition khi gọi LLM song song
> asyncio chỉ có một luồng mà vẫn dính.

:::chay dem_token.py
import asyncio

ngan_sach = 100  #: Tài nguyên dùng chung. Mỗi lần gọi tốn 80.

async def goi_llm(ten, khoa=None):  #: `khoa=None` để chạy thử cả hai kiểu.
    global ngan_sach
    async def lam():  #: Phần việc thật, viết một lần rồi dùng cho cả hai kiểu.
        global ngan_sach
        if ngan_sach >= 80:  #: **Kiểm tra**.
            await asyncio.sleep(0.01)  #: Đi vắng. Trong lúc này task kia cũng kiểm tra, và cũng thấy còn 100.
            ngan_sach -= 80  #: **Hành động**, dựa trên một kiểm tra đã cũ.
            return f"{ten} được gọi"
        return f"{ten} bị từ chối"
    if khoa:
        async with khoa:  #: Cả kiểm tra lẫn hành động nằm trong khóa, không ai chen vào giữa được.
            return await lam()
    return await lam()

async def main():
    global ngan_sach
    print(await asyncio.gather(goi_llm("A"), goi_llm("B")), "còn", ngan_sach)  #: Không khóa: cả hai đều được gọi, còn -60. Tiêu quá tay.
    ngan_sach, khoa = 100, asyncio.Lock()  #: Đặt lại ngân sách và tạo khóa.
    print(await asyncio.gather(goi_llm("A", khoa), goi_llm("B", khoa)), "còn", ngan_sach)  #: Có khóa: người thứ hai kiểm tra lại, thấy còn 20 nên bị từ chối.

asyncio.run(main())
:::

Với asyncio, các task chỉ đổi lượt ở chỗ có `await`. Giữa lúc kiểm tra và lúc trừ có một `await`, nên người khác chen vào được. Trừ tiền **trước** khi chờ cũng là một cách sửa.

# 7. Lỗi hay gặp
> Khóa sai chỗ thì bằng không khóa.

:::hoi loi-1 tay
Code dưới có khóa mà vẫn sai. Vì sao?
```
def rut(tien):
    global so_du
    with khoa:
        hien_co = so_du
    if hien_co >= tien:
        with khoa:
            so_du = hien_co - tien
```
- [ ] Phải dùng hai khóa khác nhau, một khóa không cầm được hai lần :: Hai khóa khác nhau còn tệ hơn.
- [x] Giữa hai lần cầm khóa, người khác kịp sửa số dư :: Từng bước được bảo vệ nhưng cả nhóm thì không. Phải giữ một khóa từ lúc đọc tới lúc ghi xong.
- [ ] `with` không nhả khóa :: Nó nhả đúng, và đó chính là vấn đề.
:::

:::hoi loi-2 tay
Thêm `print` vào để tìm race condition thì lỗi biến mất. Nên nghĩ gì?
- [ ] Lỗi đã được sửa, vì `print` bắt các luồng phải chờ nhau theo thứ tự :: `print` không sửa gì.
- [x] `print` làm đổi nhịp chạy nên hai luồng tình cờ không giẫm nhau nữa :: Loại lỗi này gọi vui là heisenbug. Đừng tin vào "chạy thử thấy ổn", hãy tìm chỗ đọc và ghi không được bảo vệ.
- [ ] Máy đã đủ RAM :: Không liên quan.
:::

# 8. Bài tập
> Bài đầu là viết công cụ tìm race condition.

:::baitap tim-xen-ke-sai phat-hien-deadlock gioi-han-dong-thoi
:::

# 9. Kiểm tra
> Kể bằng ví dụ rút tiền.

:::giaithich giai-thich
Race condition là gì, và khóa giúp thế nào?
- Nhiều luồng cùng đọc, sửa, ghi một dữ liệu, và các bước xen vào nhau.
- Kết quả phụ thuộc thứ tự chạy ngẫu nhiên, nên lúc đúng lúc sai.
- Khóa bắt cả nhóm bước đọc, sửa, ghi phải làm xong thì người khác mới được vào.
- Phải giữ khóa suốt cả nhóm bước, và mọi nơi dùng dữ liệu đó đều phải qua cùng một khóa.
:::

:::hoi kt-1 tay
Cách nào tránh được deadlock khi cần nhiều khóa?
- [ ] Dùng nhiều luồng hơn :: Thêm luồng chỉ dễ kẹt hơn.
- [x] Mọi nơi đều cầm khóa theo cùng một thứ tự :: Khi đó không thể có vòng người này chờ người kia.
- [ ] Cầm hết mọi khóa ngay từ đầu chương trình và giữ tới cuối :: Càng giữ lâu càng dễ kẹt và càng chậm.
:::
