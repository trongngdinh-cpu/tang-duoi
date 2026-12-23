---
title: Từ bản demo tới sản phẩm có người dùng
phase: 12
order: 12
summary: Demo chạy được là mới xong một phần nhỏ. Bài cuối ghép mọi thứ lại, sẵn sàng cho lúc nó hỏng, vì chắc chắn sẽ hỏng.
pattern: hứa bằng con số, hỏng thì giảm nhẹ trước, tìm nguyên nhân sau
needs: [cloud, giam-sat]
mainTask: thoi-gian-su-co
lab:
  id: len-production
  title: Một đêm có sự cố
  text: Cùng một lỗi. Có cảnh báo và nút lùi thì 9 phút, không có thì 4 tiếng.
videos:
  - "tEylFyxbDLE | SLIs, SLOs, SLAs, oh my! (class SRE implements DevOps) | Google Cloud Tech | Cả video | Người của Google phân biệt ba khái niệm hay bị lẫn. | SLO 99,9% cho phép hỏng bao nhiêu phút một tháng?"
sources:
  - "Google SRE Book, Postmortem Culture | https://sre.google/sre-book/postmortem-culture/ | Viết lại sự cố mà không đổ lỗi cho ai"
  - "Google SRE Book, Service Level Objectives | https://sre.google/sre-book/service-level-objectives/ | Hứa bao nhiêu là vừa"
---

# 1. Quán ăn khai trương
> Nấu ngon cho 4 người bạn là một chuyện. Mở quán: 100 khách mỗi tối, có hôm mất điện, có khách dị ứng, và đầu bếp cũng phải được ngủ.

:::hoi doan-1 tay
Bản demo RAG trả lời đúng 9 trên 10 câu trong buổi trình bày. Còn thiếu gì để cho 5 000 người dùng thật?
- [ ] Gần xong rồi: 9 trên 10 là 90%, chỉ cần thuê thêm máy đủ mạnh cho 5 000 người rồi mở cửa :: Buổi trình bày chỉ hỏi những câu bạn đã thử.
- [x] Gần như mọi thứ của Phase 11 và 12: đo chất lượng, đăng nhập, quyền, giới hạn, hàng đợi, giám sát, cách lùi, người trực :: Demo trả lời câu "có làm được không". Sản phẩm trả lời câu "có dựa vào được không".
- [ ] Đổi sang model to hơn :: Có thể tăng thêm vài phần trăm, không giải quyết những thứ kia.
:::

:::hoi nhac-1 tay
Nhắc bài Giám sát. Ngân sách lỗi dùng để làm gì?
- [x] Biến câu "ổn định hay làm nhanh" thành con số: còn ngân sách thì cứ phát hành, hết thì dừng lại sửa độ ổn định :: Không ai phải cãi nhau bằng cảm giác.
- [ ] Trả lương cho người trực :: Không phải ngân sách kiểu đó.
- [ ] Đếm số bug mỗi người gây ra trong tháng, ai vượt ngân sách thì tháng sau không được phát hành nữa :: Nó đếm phần trải nghiệm hỏng của khách, không đếm bug.
:::

# 2. Phòng cấp cứu
> Bác sĩ cấp cứu cầm máu trước, chưa hỏi vì sao ngã.

Khi có sự cố, thứ tự là: **biết** có chuyện, **giảm nhẹ** cho khách (lùi bản, tắt tính năng, chuyển sang chế độ đơn giản), rồi mới **tìm nguyên nhân** và sửa tận gốc. Người mới hay làm ngược: ngồi đọc log hai tiếng trong khi khách vẫn đang gặp lỗi.

# 3. Danh sách trước khi mở cửa
> In ra, dán lên tường.

## Demo và sản phẩm khác nhau ở đâu

| | Demo | Sản phẩm |
|---|---|---|
| Ai dùng | Bạn, đã biết phải gõ gì | Người lạ, gõ đủ thứ |
| Hỏng thì | Chạy lại | Khách mất việc, mất tiền |
| Chạy | Lúc bạn ngồi trước máy | 3 giờ sáng chủ nhật |
| Đo | "Nhìn có vẻ ổn" | SLO, bộ vàng, cảnh báo |

- **SLO** (*service level objective*): con số mình tự hứa, đo được, ví dụ 99,5% lượt có trả lời trong 3 giây.
- **Ngân sách lỗi** (*error budget*): phần được phép hỏng. Hứa 99,5% thì mỗi tháng được hỏng 0,5%.

## Tính tay

Một tháng có $30 \times 24 \times 60 = 43\,200$ phút.

| Hứa | Được phép hỏng mỗi tháng |
|---|---|
| 99% | 432 phút, hơn 7 tiếng |
| 99,9% | 43 phút |
| 99,99% | 4,3 phút |

Mỗi số 9 thêm vào là khó gấp mười. Bốn phút thì con người chưa kịp mở máy tính, nên phải tự động hoàn toàn. Với một chatbot trường học, 99,5% là quá đủ, và phần công sức tiết kiệm được nên dành cho chất lượng câu trả lời.


**Hứa cái gì?** Chọn một hai con số khách cảm nhận được (*SLO*): "99,5% lượt chat có chữ đầu tiên trong 3 giây". Đừng hứa 100%: vài thứ nối tiếp nhau thì độ tin cậy **nhân** với nhau.

$$
0{,}999 \times 0{,}995 \times 0{,}99 = 0{,}984
$$

Web, database và API LLM đều "khá tốt", cả chuỗi hỏng gần 12 tiếng mỗi tháng. Muốn hơn thì phải có đường dự phòng.

**Hỏng thì sao?** Với mỗi thứ mình dựa vào, trả lời: nó chết thì khách thấy gì? Một thang giảm dần: model tốt → model nhỏ → câu trả lời đã nhớ sẵn → chỉ tìm kiếm, không có LLM → trang báo lỗi tử tế có số điện thoại.

**Ai được gọi dậy?** Mỗi cảnh báo có một trang hướng dẫn (*runbook*): triệu chứng, cách kiểm, cách giảm nhẹ, từng lệnh một. Viết cho người đang buồn ngủ lúc 3 giờ sáng.

**Đã tập chưa?** Tắt thử database ở môi trường thử. Khôi phục thử từ bản sao lưu. Bản sao lưu chưa từng được khôi phục thử thì coi như **không có**.

**Sau sự cố**, viết lại: chuyện gì xảy ra lúc mấy giờ, vì sao, việc gì sẽ làm để không lặp lại. **Không đổ lỗi cho người**. "Minh bấm nhầm" không phải nguyên nhân. "Một cú bấm nhầm mà xóa được cả database" mới là nguyên nhân.

:::hoi vi-sao tay
Vì sao không viết tên người gây lỗi như một nguyên nhân?
- [ ] Để giữ thể diện cho người đó trước cả công ty. Trong nhóm thì ai cũng biết là ai, nên không ghi ra cũng không mất thông tin gì :: Không phải lý do chính.
- [x] Vì ai cũng có thể bấm nhầm. Sửa hệ thống thì cả trăm người sau được bảo vệ, còn mắng một người thì lần sau họ giấu :: Lỗi bị giấu là lỗi sẽ quay lại to hơn.
- [ ] Vì không biết ai làm :: Thường là biết.
:::

# 4. Cùng một lỗi, bốn đêm khác nhau
> 1 giờ sáng, bản mới làm hỏng 30% lượt chat.

:::thuat
## Từ lúc hỏng tới lúc ổn
goi: dem(co_canh_bao, co_nut_lui)
nhap: co_canh_bao = True :: Có cảnh báo tự động
nhap: co_nut_lui = True :: Lùi được bản trong vài phút
mau: Không có cảnh báo | co_canh_bao=False
mau: Có cảnh báo nhưng không lùi được | co_nut_lui=False
mau: Không có gì cả | co_canh_bao=False | co_nut_lui=False
kiem: co_canh_bao in (True, False) and co_nut_lui in (True, False) :: Mỗi ô là True hoặc False.
ve: bang nk | cot=["phút thứ", "chuyện gì", "khách đang hỏng"] | o=(len(nk) - 1, 1) if nk else None | ten=Dòng thời gian
ve: tu {"lượt hỏng tới giờ": hong, "ngân sách tháng này còn": con} | ten=Thiệt hại (100 lượt mỗi phút, hứa 99,5%)
---
MOI_PHUT, TI_LE = 100, 0.3
NGAN_SACH = round(30 * 24 * 60 * MOI_PHUT * 0.005)
#%%
def dem(co_canh_bao, co_nut_lui):
    nk, hong, t, con = [], 0, 0, "100%"
    nk.append([t, "bản mới lên", "30%"])  #= Sự cố bắt đầu  #: 1 giờ sáng. Chưa ai biết.
    them = 4 if co_canh_bao else 150
    t += them
    hong += round(them * MOI_PHUT * TI_LE)
    con = f"{1 - hong / NGAN_SACH:.0%}"
    nk.append([t, "điện thoại người trực kêu" if co_canh_bao else "khách gọi tổng đài, tổng đài gọi bạn", "30%"])  #= Biết là có chuyện  #: Sau {them} phút. {'Tỉ lệ lỗi vượt ngưỡng nên máy tự gọi.' if co_canh_bao else 'Khách biết trước bạn hai tiếng rưỡi.'}
    them = 5 if co_nut_lui else 90
    t += them
    hong += round(them * MOI_PHUT * TI_LE)
    con = f"{1 - hong / NGAN_SACH:.0%}"
    nk.append([t, "bấm lùi về bản cũ" if co_nut_lui else "tìm ra lỗi, sửa, build, lên lại", "0%"])  #= Cầm máu  #: Sau thêm {them} phút khách hết gặp lỗi. {'Chưa biết vì sao hỏng, và lúc này chưa cần biết.' if co_nut_lui else 'Sửa code lúc 3 giờ sáng, trong khi khách vẫn đang hỏng.'}
    nk.append(["hôm sau", "tìm nguyên nhân, viết lại, thêm một ca vào bộ vàng", "0%"])
    return hong  #= Sửa tận gốc, sau khi đã ngủ  #: Tổng {t} phút, {hong} lượt hỏng, ngân sách lỗi cả tháng còn {con}. Cùng một lỗi trong code, khác nhau ở thứ bạn chuẩn bị từ trước.
:::

# 5. Tự code: đọc lại một sự cố
> Từ dòng log rời rạc ra các mốc thời gian và cái giá phải trả.

:::code thoi-gian-su-co
:::

# 6. Trong AI: thang giảm dần
> Một năm chạy, API LLM thỉnh thoảng chết. Có thang dự phòng thì khách thấy gì?

:::chay thang_giam_dan.py
import random
r = random.Random(0)
GIO = 24 * 365
def nam(hong, tb):  #: Một năm của một dịch vụ, từng giờ một. Hỏng `hong` phần thời gian, mỗi đợt kéo dài trung bình `tb` giờ.
    ds, h = [], False
    for _ in range(GIO):
        if h:  #: Đang hỏng thì mỗi giờ có cơ hội sống lại. Đang sống thì mỗi giờ có một chút nguy cơ hỏng.
            h = r.random() > 1 / tb
        else:
            h = r.random() < hong / tb / (1 - hong)
        ds.append(h)
    return ds
chinh, phu, tim = nam(0.01, 3), nam(0.02, 5), nam(0.002, 2)
BAC = [  #: Thang giảm dần: tên, giúp được bao nhiêu phần khách, và lúc nào thì dùng được.
    ("model chính", 0.90, lambda i: not chinh[i]),
    ("model nhỏ của hãng khác", 0.78, lambda i: not phu[i]),
    ("chỉ tìm kiếm, đưa trích đoạn", 0.45, lambda i: not tim[i]),
    ("xin lỗi, gọi số này", 0.05, lambda i: True),
]
def chon(thang, i):  #: Bậc đầu tiên còn sống ở giờ thứ `i`.
    return next(b for b in thang if b[2](i))
for ten, thang in (("chỉ có model chính", [BAC[0], BAC[3]]), ("đủ bốn bậc", BAC)):
    dem = {b[0]: 0 for b in thang}
    ich = 0
    for i in range(GIO):  #: Từng giờ một trong năm: hôm đó dùng được bậc nào, và giúp được bao nhiêu khách.
        b = chon(thang, i)
        dem[b[0]] += 1
        ich += b[1]
    print(f"{ten}: hữu ích trung bình {ich / GIO:.1%}")
    for k, v in dem.items():
        print(f"    {k:32}{v:6} giờ")
hong = [i for i in range(GIO) if chinh[i]]  #: Chỉ nhìn riêng những giờ model chính chết.
co = sum(chon(BAC, i)[1] for i in hong) / len(hong)
print(f"\nriêng {len(hong)} giờ model chính chết: không có thang thì giúp được 5% số khách, có thang thì {co:.0%}")
:::

Tính trung bình cả năm thì chênh chưa tới 1%, trông như không đáng làm. Nhìn riêng những giờ hỏng thì khác nhau một trời một vực. Và khách nhớ những giờ đó.

# 7. Lỗi hay gặp
> Kế hoạch chỉ có trên giấy.

:::hoi loi-1 tay
Hệ thống có database dự phòng ở vùng khác, chưa ai từng thử chuyển sang. Đêm sự cố, chuyển sang thì lỗi vì mật khẩu cũ từ 8 tháng trước. Bài học?
- [x] Thứ không được tập thì không tồn tại. Lên lịch tập mỗi quý, và tập **vào giờ hành chính** :: Tập lúc mọi người tỉnh táo thì hỏng cũng vui, vì vừa tìm ra lỗi mà không mất gì.
- [ ] Nên đổi sang hãng cloud khác, nơi database dự phòng tự cập nhật mật khẩu mà không cần ai để ý :: Hãng nào cũng cần tập.
- [ ] Đừng dùng dự phòng :: Vấn đề là không tập.
:::

:::hoi loi-2
Thử lại lồng nhau. In ra gì?
```
dem = 0
def goi_model():
    global dem; dem += 1; raise ConnectionError
def thu(f, n):
    for i in range(n):
        try: return f()
        except ConnectionError: pass
    raise ConnectionError
try: thu(lambda: thu(lambda: thu(goi_model, 3), 3), 3)
except ConnectionError: print(dem)
```
- [x] 27 :: Ba tầng, tầng nào cũng thử lại 3 lần: một lượt của khách thành 27 lượt đập vào dịch vụ đang ốm. Chỉ thử lại ở **một** tầng.
- [ ] 9 :: Có ba tầng: 3 mũ 3.
- [ ] 3 :: Mỗi tầng nhân thêm 3.
:::

# 8. Bài tập
> Bài cuối của cả khóa: cố tình phá hệ thống để tìm ra tổ hợp hỏng nhỏ nhất.

:::baitap do-san-sang suy-giam hon-loan
:::

# 9. Kiểm tra
> Bạn đã đi từ `print("xin chào")` tới đây.

:::giaithich giai-thich
Người bạn khoe: "Tao làm chatbot RAG xong rồi, mai cho cả trường dùng." Bạn hỏi lại những gì?
- Đo chất lượng bằng gì, trên bộ câu hỏi nào, sửa prompt thì có biết hỏng chỗ khác không.
- Ai được xem gì, dữ liệu cá nhân nằm ở đâu, có người cố phá thì sao.
- Đông gấp mười thì nghẽn ở đâu, API LLM chết thì khách thấy gì, mỗi ngày tốn bao nhiêu và có trần không.
- Hỏng thì ai biết trước, lùi thế nào, đã tập chưa, và sau đó học được gì.
:::

:::hoi kt-1 tay
2 giờ sáng, cảnh báo kêu: tỉ lệ lỗi 40%, bắt đầu đúng lúc phát hành 20 phút trước. Việc đầu tiên?
- [ ] Đọc diff của bản mới để tìm đúng dòng gây lỗi, sửa xong rồi phát hành lại :: Sẽ làm, sau khi khách hết gặp lỗi.
- [x] Lùi về bản trước ngay, báo cho mọi người biết, rồi mới tìm nguyên nhân :: Lùi nhầm thì mất 5 phút. Không lùi thì mỗi phút là vài trăm khách.
- [ ] Gọi người viết đoạn code đó :: Lùi bản không cần đợi ai cả.
:::
