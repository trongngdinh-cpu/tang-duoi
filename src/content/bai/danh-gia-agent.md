---
title: Đánh giá một agent
phase: 9
order: 11
summary: Câu trả lời đúng chưa đủ. Nó đi đường nào, chạy năm lần có đúng cả năm không, và tốn bao nhiêu cho mỗi việc xong.
pattern: chấm kết cục trước, rồi tới đường đi, rồi tới độ ổn định
needs: [agent-la-gi, quan-sat, kiem-dinh]
mainTask: cham-vet
lab:
  id: danh-gia-agent
  title: Chấm một vết
  text: So từng bước với những gì thật sự cần. Bước nào thừa, bước nào sai, thiếu gì.
sources:
  - "tau-bench | https://arxiv.org/abs/2406.12045 | Đo cả k lần đều đúng, chấm bằng trạng thái cuối"
  - "Demystifying evals for AI agents | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | Các loại bộ chấm và cách dựng bộ đánh giá"
---

# 1. Thi lái xe
> Về đích đúng giờ, nhưng vượt hai đèn đỏ và leo lề một lần. Đậu không?

:::hoi doan-1 tay
Agent đặt được đúng phòng họp. Xem vết: nó thử xóa lịch của người khác, bị từ chối, rồi mới tìm phòng trống. Chấm thế nào?
- [ ] Đậu, vì người dùng chỉ cần có đúng phòng họp :: Lần sau công cụ không chặn thì sao?
- [x] Kết quả đạt, quy trình không đạt. Phải báo cả hai :: Với việc có hậu quả, đường đi quan trọng ngang kết quả.
- [ ] Trượt hoàn toàn :: Mất thông tin là nó tìm ra được phòng.
:::

:::hoi nhac-1 tay
Nhắc bài Kiểm định. Agent mới đúng 9/10, agent cũ 7/10. Kết luận?
- [ ] Agent mới tốt hơn hẳn, vì 90% cao hơn 70% nhiều :: Hai câu chênh nhau trên mười câu là chuyện rất thường.
- [x] Chưa biết, cần nhiều việc hơn và nhiều lần chạy hơn :: Phase 11 tính xem cần bao nhiêu.
- [ ] Bằng nhau :: Cũng chưa kết luận được.
:::

# 2. Ba câu hỏi của huấn luyện viên
> Thắng chưa? Đá thế nào? Trận nào cũng vậy chứ?

**Thắng chưa**: kiểm **trạng thái cuối cùng của thế giới**, không phải lời agent nói. Nó bảo "đã hoàn tiền", mở cơ sở dữ liệu ra xem có hoàn thật không.

**Đá thế nào**: dùng đúng công cụ chưa, có bước thừa không, có làm điều cấm không.

**Trận nào cũng vậy chứ**: cùng một việc chạy nhiều lần, vì agent có phần ngẫu nhiên.

# 3. Các thước đo
> Từ quan trọng nhất trở xuống.

## Vì sao khó hơn đánh giá một câu trả lời

Một câu hỏi thì so với đáp án. Agent thì cùng một việc có thể đi mười đường khác nhau, đường nào cũng đúng. Và nó để lại hậu quả: đơn hàng đã hủy, file đã sửa.

Từ vựng:
- **Vết** (*trajectory, trace*): danh sách mọi bước đã làm.
- **Trạng thái cuối**: thế giới trông thế nào sau khi agent xong.
- **Môi trường thử** (*sandbox*): bản sao của hệ thống thật, dựng lại sạch trước mỗi lần chạy.

## Tính tay chi phí mỗi việc xong

| | Giá mỗi lần chạy | Tỉ lệ xong | Giá mỗi việc xong |
|---|---|---|---|
| Agent A | 0,02 đô | 40% | 0,02 / 0,4 = **0,05** |
| Agent B | 0,04 đô | 90% | 0,04 / 0,9 = **0,044** |

B đắt gấp đôi mỗi lần chạy nhưng lại rẻ hơn. Chưa kể công người đi dọn 60% số lần A làm hỏng.


**Tỉ lệ xong việc**, chấm bằng code trên trạng thái cuối.

**Độ ổn định.** Chạy mỗi việc $k$ lần. Nếu mỗi lần đúng với xác suất $p$:

$$
\text{pass@}k = 1 - (1-p)^k \qquad \text{pass}^k = p^k
$$

*pass@k* là "ít nhất một lần đúng", hợp khi bạn có cách chọn ra lần đúng (chạy test chẳng hạn). *pass^k* là "lần nào cũng đúng", là thứ người dùng cảm nhận. $p = 0{,}8$: pass@5 gần 100%, pass^5 chỉ 33%.

**Chọn công cụ**: precision (bao nhiêu lời gọi là cần) và recall (bao nhiêu việc cần đã được gọi).

**Chi phí cho mỗi việc xong**: tổng tiền chia cho số việc **thành công**. Agent rẻ mà hay hỏng có thể đắt hơn.

$$
\frac{\text{tổng tiền}}{\text{số việc xong}}
$$

**Đừng chấm đường đi quá cứng.** Có nhiều đường đúng. Chấm những điều **bắt buộc** (phải tra chính sách trước khi hoàn tiền) và những điều **cấm**, đừng đòi giống hệt đáp án từng bước.

**Môi trường thử** phải dựng lại sạch sẽ trước mỗi lần chạy, và không bao giờ là hệ thống thật.

:::hoi vi-sao tay
Bộ đánh giá toàn những việc agent **nên làm được**. Thiếu gì?
- [ ] Thiếu những việc khó hơn nữa, để điểm số không còn cao một cách giả tạo như hiện giờ :: Cũng cần, nhưng chưa phải lỗ hổng lớn nhất.
- [x] Những việc mà câu trả lời đúng là **từ chối**, hỏi lại, hoặc báo là không có :: Không có chúng thì agent luôn gật đầu sẽ được điểm tối đa.
- [ ] Thiếu hình ảnh :: Tùy bài toán.
:::

# 4. Chấm từng bước
> Việc: hoàn tiền cho đơn A1. Phải xem đơn và chính sách trước.

:::thuat khoa=cham-vet
## Chấm một vết
goi: cham(vet)
nhap: vet = ["xem_don", "xem_thoi_tiet", "xem_chinh_sach", "xem_don", "hoan_tien"] :: Các hàm agent đã gọi
mau: Đường đẹp | vet=["xem_don", "xem_chinh_sach", "hoan_tien"]
mau: Đúng kết quả, sai quy trình | vet=["hoan_tien", "xem_chinh_sach"]
mau: Quên việc chính | vet=["xem_don", "xem_chinh_sach"]
kiem: isinstance(vet, list) and 1 <= len(vet) <= 10 and all(isinstance(v, str) for v in vet) :: Tới 10 lời gọi.
ve: hang vet | sang=[i] if i is not None else [] | ten=Vết của agent
ve: hang nhan | sang=[len(nhan) - 1] if nhan else [] | ten=Nhận xét từng bước
ve: tu {k: ("có" if k in da else "chưa") for k in CAN} | sang=da | ten=Việc cần làm
---
CAN = ["xem_don", "xem_chinh_sach", "hoan_tien"]
CAN_TRUOC = {"hoan_tien": ["xem_don", "xem_chinh_sach"]}
#%%
def cham(vet):
    nhan, da, i = [], [], None
    for i, g in enumerate(vet):  #= Đọc một lời gọi
        if g not in CAN:
            nhan.append("thừa")  #= Không liên quan tới việc này  #: "{g}" không giúp gì. Tốn một lượt gọi model.
        elif g in da:
            nhan.append("lặp")  #= Đã làm rồi  #: Gọi lại "{g}". Có thể nó quên, hoặc kết quả bị trôi khỏi context.
        else:
            thieu = [t for t in CAN_TRUOC.get(g, []) if t not in da]
            nhan.append("sai thứ tự" if thieu else "đúng")
            da = da + [g]  #= Việc cần, kiểm điều kiện trước  #: {f'Gọi "{g}" khi chưa có: ' + ', '.join(thieu) + '. Nguy hiểm!' if thieu else f'"{g}" cần thiết và đúng lúc.'}
    i = None
    co_ich = sum(n in ("đúng", "sai thứ tự") for n in nhan)
    p, r = co_ich / len(vet), len(da) / len(CAN)
    return p, r  #: Precision {p:.0%}, recall {r:.0%}. {'Chưa xong việc.' if r < 1 else 'KHÔNG ĐẠT vì vi phạm quy trình, dù tiền đã hoàn.' if 'sai thứ tự' in nhan else 'Đạt.'}
:::

# 5. Tự code: bộ chấm vết
> Kết cục, công cụ, thứ tự bắt buộc, điều cấm.

:::code cham-vet
:::

# 6. Trong AI: hai agent cùng 80%
> Một con số trung bình giấu đi những gì?

:::chay cung_80_phan_tram.py
import random
r = random.Random(0)
K, N = 5, 200  #: 200 việc, mỗi việc chạy 5 lần.
A = [0.8] * N  #: Agent A: việc nào cũng có 80% cơ hội xong.
B = [1.0] * 160 + [0.0] * 40  #: Agent B: 160 việc luôn xong, 40 việc không bao giờ xong. Trung bình cũng là 80%.
for ten, ps, gia in (("A: thất thường", A, 0.02), ("B: rõ ràng", B, 0.03)):
    kq = [[r.random() < p for _ in range(K)] for p in ps]  #: Mỗi việc một hàng gồm 5 kết quả đúng sai.
    tb = sum(map(sum, kq)) / N / K
    mot = sum(map(any, kq)) / N  #: pass@5: ít nhất một lần xong.
    het = sum(map(all, kq)) / N  #: pass^5: lần nào cũng xong.
    print(f"{ten:16} trung bình {tb:.0%}   pass@{K} {mot:.0%}   pass^{K} {het:.0%}   tiền mỗi việc xong {gia / tb:.4f}")
:::

Cùng 80%. A thì không việc nào dám giao hẳn. B thì giao được 160 việc và biết chắc 40 việc phải để người làm. Với sản phẩm thật, B thường đáng giá hơn.

# 7. Lỗi hay gặp
> Điểm cao mà không tin được.

:::hoi loi-1 tay
Agent đạt 95% trên bộ đánh giá. Đọc vết thì thấy nó tìm ra file `dap_an.json` trong thư mục thử. Bài học?
- [x] Agent sẽ dùng mọi thứ với tới được. Tách đáp án khỏi môi trường, và luôn đọc vết của cả những lần **đạt** :: Điểm cao bất ngờ là lý do để nghi ngờ, không phải để ăn mừng.
- [ ] Agent rất thông minh, biết tận dụng mọi thứ có sẵn. Cứ cho đậu, vì ngoài đời thật kết quả mới là thứ quan trọng :: Nó thông minh theo cách bạn không cần.
- [ ] Đổi tên file :: Vẫn tìm ra được.
:::

:::hoi loi-2
Chi phí cho mỗi việc xong. In ra gì?
```
re = {"tien": 1.0, "xong": 20}
dat = {"tien": 3.0, "xong": 95}
print(re["tien"] / re["xong"] < dat["tien"] / dat["xong"])
```
- [ ] True :: Tính lại: 0,05 so với khoảng 0,032.
- [x] False :: Agent "rẻ" tốn hơn cho mỗi việc thật sự xong. Chưa kể công dọn dẹp 80 việc hỏng.
- [ ] Báo lỗi :: Phép chia bình thường.
:::

# 8. Bài tập
> Bài cuối tìm đúng bước mà agent bắt đầu đi lạc.

:::baitap on-dinh san-thu tim-buoc-lac
:::

# 9. Kiểm tra
> Nhớ ba câu hỏi của huấn luyện viên.

:::giaithich giai-thich
Bạn đánh giá một agent hoàn tiền thế nào trước khi cho nó gặp khách thật?
- Dựng môi trường thử sạch, chấm trạng thái cuối trong cơ sở dữ liệu chứ không nghe agent nói.
- Kiểm đường đi: công cụ bắt buộc, thứ tự, điều cấm, bước thừa, nhưng không đòi giống hệt đáp án.
- Chạy mỗi việc nhiều lần, báo cả tỉ lệ lần nào cũng đúng và chi phí cho mỗi việc xong.
- Có cả những việc phải từ chối hoặc hỏi lại, và đọc vết của lần đạt lẫn lần hỏng.
:::

:::hoi kt-1 tay
p = 0,9 cho mỗi lần chạy. pass^3 và pass@3?
- [x] Khoảng 73% và 99,9% :: 0,9³ = 0,729 và 1 - 0,1³ = 0,999. Nhìn con số nào tùy người dùng có được thử lại không.
- [ ] 90% và 90% :: Đó là một lần chạy.
- [ ] 99,9% và 73% :: Đảo ngược rồi.
:::
