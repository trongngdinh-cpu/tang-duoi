---
title: Nhiều agent cùng làm
phase: 9
order: 10
summary: Khi nào chia việc cho nhiều agent có lợi, khi nào chỉ tốn gấp mấy lần tiền để cãi nhau.
pattern: một người điều phối, việc độc lập, giao hàng rõ ràng
needs: [research-agent, dong-thoi]
mainTask: dieu-phoi
lab:
  id: da-agent
  title: Một người hay ba người
  text: Cùng khối lượng việc, đổi mức phụ thuộc lẫn nhau. Xem thời gian và token.
sources:
  - "How we built our multi-agent research system | https://www.anthropic.com/engineering/multi-agent-research-system | Số liệu thật về lợi ích và chi phí"
  - "Don't Build Multi-Agents | https://cognition.com/blog/dont-build-multi-agents | Góc nhìn ngược lại, về việc chia sẻ context"
---

# 1. Chín bà bầu
> Một người mang thai 9 tháng. Chín người thì 1 tháng?

:::hoi doan-1 tay
Việc nào chia cho năm người thì nhanh gần gấp năm?
- [ ] Viết một cuốn tiểu thuyết :: Chương 5 phụ thuộc chương 4.
- [x] Đọc 50 hồ sơ xin việc theo cùng một bảng tiêu chí :: Hồ sơ này không cần biết hồ sơ kia. Đó là điều kiện quyết định.
- [ ] Sửa một lỗi khó :: Năm người cùng sửa một file là thảm họa.
:::

:::hoi nhac-1 tay
Nhắc bài Đồng thời. Hai thread cùng đọc rồi cùng ghi một biến thì sao?
- [x] Mất một lần ghi :: Hai agent cùng sửa một file cũng y hệt, chỉ khác là khó phát hiện hơn.
- [ ] Python tự xếp hàng :: Không, trừ khi bạn dùng khóa.
- [ ] Biến có hai giá trị :: Chỉ còn một, và thiếu một lần cập nhật.
:::

# 2. Trưởng nhóm và nhân viên
> Giao việc dở: "Em tìm hiểu về xe điện nhé". Ba người cùng đi tìm giá xe.

Giao việc tốt có bốn phần: **mục tiêu**, **ranh giới** (phần nào là của người khác), **nguồn và công cụ** nên dùng, và **dạng kết quả** muốn nhận lại.

Nhân viên không ngồi trong đầu trưởng nhóm. Agent phụ cũng vậy: nó **chỉ** thấy những gì bạn viết trong lời giao việc.

# 3. Được gì, mất gì
> Ba lý do chính đáng, và một hóa đơn.

**Lý do chính đáng:**

1. **Song song** những việc độc lập.
2. **Context sạch**: mỗi agent phụ đọc 50 trang trong context riêng, chỉ trả về nửa trang. Người điều phối không bị ngập.
3. **Vai trò cần tách**: người viết và người chấm không nên là một.

**Hóa đơn.** Đội của Anthropic đo được: agent dùng khoảng 4 lần token của chat, hệ nhiều agent khoảng 15 lần. Đổi lại, hệ của họ hơn hẳn một agent đơn ở bài toán **nghiên cứu theo chiều rộng**. Họ cũng nói rõ là phần lớn việc viết code không hợp, vì ít phần chạy song song được.

**Ba kiểu phổ biến:**

- **Điều phối và thợ**: một agent chia việc, gom kết quả. Hợp nhất cho người mới.
- **Chuyền tay** (*handoff*): agent tổng đài chuyển cả cuộc trò chuyện cho agent chuyên hoàn tiền. Mỗi lúc chỉ một agent làm chủ.
- **Bảng chung**: các agent đọc và ghi vào một danh sách việc chung, ai rảnh thì nhận.

**Hỏi trước khi chia**: một agent với công cụ tốt hơn có làm được không? Thường là có.

:::hoi vi-sao tay
Hai agent phụ: một viết hàm `luu()`, một viết hàm `doc()` cho cùng một file dữ liệu. Ghép lại thì hỏng. Vì sao?
- [ ] Model kém :: Model giỏi hơn cũng vậy.
- [x] Mỗi bên tự quyết định định dạng file mà không biết bên kia chọn gì :: Mọi hành động đều chứa quyết định ngầm. Việc có chung quyết định thì phải chốt trước, hoặc giao cho **một** agent.
- [ ] Thiếu bộ nhớ :: Thiếu thông tin, không thiếu bộ nhớ.
:::

# 4. Một người hay ba người
> Mỗi việc 4 phút. Kéo mức phụ thuộc để xem lợi ích tan biến.

:::thuat khoa=dieu-phoi
## Chia việc
goi: lam(viec, tho)
nhap: viec = {"giá xe": [], "tiền sạc": [], "bảo dưỡng": [], "tổng hợp": ["giá xe", "tiền sạc", "bảo dưỡng"]} :: Việc và những việc nó cần
nhap: tho = 3 :: Số agent phụ
mau: Một agent làm hết | tho=1
mau: Việc nối đuôi nhau | viec={"thiết kế": [], "viết code": ["thiết kế"], "sửa lỗi": ["viết code"], "viết test": ["sửa lỗi"]}
kiem: isinstance(viec, dict) and 1 <= len(viec) <= 8 and all(c in viec for cs in viec.values() for c in cs) and 1 <= tho <= 4 :: Tới 8 việc, 1 tới 4 agent.
ve: bang lich | cot=["phút"] + [f"agent {k + 1}" for k in range(tho)] | tu=[(len(lich) - 1, c + 1) for c in range(tho)] if lich else [] | ten=Lịch làm việc
ve: tu {"phút": phut, "token (nghìn)": token, "lúc ngồi chơi": choi} | sang=["token (nghìn)"] | ten=Hóa đơn
---
#%%
def lam(viec, tho):
    xong, lich, phut, token, choi = [], [], 0, 0, 0
    while len(xong) < len(viec):
        du = [v for v in viec if v not in xong and all(c in xong for c in viec[v])]
        if not du:
            return None  #= Vòng tròn, không ai làm được gì
        dot = du[:tho]  #= Tìm việc đã đủ điều kiện, chia cho các agent  #: Có {len(du)} việc làm được, {tho} agent. Giao: {', '.join(dot)}.
        lich.append([f"{phut} tới {phut + 4}"] + dot + ["(chờ)"] * (tho - len(dot)))
        phut += 4
        token += sum(10 + (5 if tho > 1 else 0) + 2 * len(viec[v]) for v in dot)
        choi += tho - len(dot)
        xong += dot  #= Chờ cả nhóm xong, gom kết quả  #: Phút {phut}: xong {len(xong)}/{len(viec)} việc. {f'{tho - len(dot)} agent ngồi chơi.' if len(dot) < tho else ''}
    mot = 4 * len(viec)
    return phut  #: {phut} phút so với {mot} phút nếu một agent. {'Nhanh ' + str(round(mot / phut, 1)) + ' lần, tốn thêm token để giải thích việc cho từng agent.' if phut < mot else 'Không nhanh hơn chút nào.'}
:::

# 5. Tự code: người điều phối
> Giao việc, giới hạn ngân sách, chịu được thợ hỏng, gom kết quả.

:::code dieu-phoi
:::

# 6. Trong AI: khi nào hòa vốn
> Đổi tỉ lệ phần độc lập, đúng tinh thần định luật Amdahl.

:::chay hoa_von.py
def mot(n, doc, lam): t = tok = 0; ctx = 2; return n * (doc + lam), sum(ctx + (doc + lam) * k for k in range(1, n + 1))          # context dài dần
def nhieu(n, doc, lam, phan, tho=5):
    song, noi = round(n * phan), n - round(n * phan)
    t = -(-song // tho) * (doc + lam) + noi * (doc + lam) + 2 + .5 * song                                                         # chia việc, đọc kết quả gửi về
    tok = song * (2 + 3 + doc + lam) + sum(5 + (doc + lam) * k for k in range(1, noi + 1)) + song * 1.5
    return t, tok
print("20 việc nhỏ, 5 agent phụ\nphần độc lập    nhanh hơn     token so với một agent")
for p in (0, .25, .5, .75, .9, 1):
    a, b = mot(20, 3, 1), nhieu(20, 3, 1, p); print(f"{p:9.0%} {a[0] / b[0]:11.1f} lần {b[1] / a[1]:15.0%}")
:::

Bất ngờ nhỏ: khi mọi việc độc lập, nhiều agent có thể **rẻ hơn** một agent, vì một agent phải cõng context của việc cũ sang từng việc mới. Nhưng đó là khi agent phụ không lạc đường và không làm trùng nhau. Ngoài đời, các con số đo được thường đắt hơn nhiều.

# 7. Lỗi hay gặp
> Họp nhiều hơn làm.

:::hoi loi-1 tay
Agent A chuyển khách cho B, B thấy không phải việc mình nên chuyển lại A. Chuyện gì xảy ra và phòng thế nào?
- [x] Chuyền qua lại mãi. Ghi lại các lần chuyền, quá hai ba lần thì chuyển cho người :: Kèm lý do ở mỗi lần chuyền để bên nhận biết vì sao.
- [ ] Hệ thống tự dừng :: Không ai dừng nếu bạn không viết.
- [ ] A sẽ nhận ra :: A không nhớ là mình đã chuyển, trừ khi bạn ghi vào context.
:::

:::hoi loi-2
Chia việc theo cách này thì mỗi agent nhận gì? In ra gì?
```
viec, tho = list(range(7)), 3
print([viec[i::tho] for i in range(tho)])
```
- [x] [[0, 3, 6], [1, 4], [2, 5]] :: Chia xen kẽ. Tốt khi việc to nhỏ như nhau, còn việc nặng nhẹ khác nhau thì để thợ rảnh tự lấy việc kế.
- [ ] [[0, 1, 2], [3, 4], [5, 6]] :: Đó là chia theo khúc liền nhau.
- [ ] [[0, 1, 2], [3, 4, 5], [6]] :: Cũng là chia khúc.
:::

# 8. Bài tập
> Bài cuối là bảng việc chung có hạn giữ chỗ.

:::baitap giao-viec chuyen-tay bang-viec
:::

# 9. Kiểm tra
> Nhớ trưởng nhóm và ba nhân viên.

:::giaithich giai-thich
Khi nào bạn chia việc cho nhiều agent? Khi nào thì không? Giao việc thế nào cho tốt?
- Chia khi các phần độc lập, cần đọc nhiều thứ mà một context không chứa nổi, hoặc cần tách người làm với người chấm.
- Không chia khi các phần phụ thuộc nhau hoặc phải chung quyết định ngầm.
- Lời giao việc phải có mục tiêu, ranh giới, công cụ và dạng kết quả, vì agent phụ chỉ biết những gì được viết ra.
- Tốn nhiều token hơn đáng kể nên phải đo so với một agent có công cụ tốt.
:::

:::hoi kt-1 tay
Ý tưởng: bốn agent đóng vai CEO, thiết kế, lập trình, kiểm thử, họp với nhau để làm một trang web nhỏ. Nhận xét?
- [ ] Rất hay, giống công ty thật :: Công ty chia vai vì một người không làm hết được. Một model thì làm được cả bốn việc.
- [x] Phần lớn token dùng để họp. Một agent có công cụ và test thường làm tốt hơn :: Tách riêng người chấm thì có lý, ba vai còn lại chỉ là đóng kịch.
- [ ] Không thể làm được :: Làm được, chỉ là phí.
:::
