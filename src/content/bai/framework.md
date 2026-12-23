---
title: LangChain và LlamaIndex bên dưới là gì
phase: 8
order: 13
summary: Bạn đã tự viết gần hết những gì chúng làm. Giờ đọc chúng như đọc code của đồng nghiệp, và biết khi nào nên dùng.
pattern: mọi thứ là một khối có cùng cách gọi, nối lại bằng dấu gạch đứng
needs: [rag-dau-tien, quan-sat, type-hints]
mainTask: day-chuyen
lab:
  id: framework
  title: Dữ liệu chảy qua dây chuyền
  text: Tuần tự, song song, dự phòng. Xem mỗi khối nhận gì, đưa ra gì.
videos:
  - "sVcwVQRHIc8 | Learn RAG From Scratch – Python AI Tutorial from a LangChain Engineer | freeCodeCamp.org | Lướt để thấy cùng một việc viết bằng LangChain | So từng phần với bản không framework của bạn. | Dòng LangChain nào che mất điều bạn cần biết khi gỡ lỗi?"
sources:
  - "LangChain Docs, Philosophy | https://docs.langchain.com/oss/python/langchain/philosophy | Người viết nói mục tiêu và lịch sử của họ"
  - "LlamaIndex Docs | https://developers.llamaindex.ai/python/framework/ | Tổng quan các thành phần"
  - "Building effective agents | https://www.anthropic.com/engineering/building-effective-agents | Lời khuyên bắt đầu từ API trước framework"
---

# 1. Mua bánh mì hay tự nướng
> Bạn vừa học nướng bánh suốt mười hai bài. Từ giờ có mua ngoài tiệm nữa không?

:::hoi doan-1 tay
Vì sao web này bắt bạn tự viết RAG trước khi cho đụng tới LangChain?
- [ ] Vì LangChain viết dở, không ai dùng cho việc thật :: Rất nhiều người dùng nó chạy thật.
- [x] Để khi nó hỏng, bạn biết hỏng ở khâu nào :: Framework giấu prompt, giấu số lần gọi, giấu cách cắt đoạn. Chưa từng tự làm thì không biết phải mở nắp ở đâu.
- [ ] Để tiết kiệm bộ nhớ :: Không liên quan.
:::

:::hoi nhac-1
Nhắc bài Class. `a | b` với đối tượng của bạn gọi hàm nào?
```
class K:
    def __init__(self, t): self.t = t
    def __or__(self, k): return K(f"({self.t} rồi {k.t})")
print((K("a") | K("b") | K("c")).t)
```
- [x] ((a rồi b) rồi c) :: `__or__`. Dấu gạch đứng của LangChain chỉ là chừng này.
- [ ] (a rồi (b rồi c)) :: Python đọc từ trái sang phải.
- [ ] Báo lỗi vì K không phải số :: Bạn vừa dạy nó cách làm.
:::

# 2. Đầu nối ống nước
> Vòi, ống, bộ lọc, máy bơm của mười hãng khác nhau vẫn vặn vào nhau được.

Vì tất cả theo **một cỡ ren**. Không ai phải biết bên trong máy bơm có gì, chỉ cần biết cỡ ren.

Framework LLM là một bộ quy ước cỡ ren: model của OpenAI, Anthropic hay chạy tại chỗ đều gọi bằng cùng một hàm. Kho vector nào cũng có cùng hàm tìm. Đổi hãng thì thay một khúc ống.

Giá phải trả: ren chung chỉ có những gì **mọi hãng đều có**. Tính năng riêng, mới ra tuần trước, thường không vặn vừa.

# 3. Bốn ý tưởng dưới nắp
> Nhìn thấy bốn thứ này thì đọc tài liệu nào cũng nhanh.

## Framework giúp gì, giấu gì

Bạn đã tự viết: gọi API có thử lại, prompt, đọc JSON, gọi hàm, stream, tìm kiếm, RAG, trace. Framework chính là những thứ đó, viết sẵn, và ghép được với nhau.

Cái lợi: đổi nhà cung cấp model chỉ sửa một dòng, có sẵn hàng trăm bộ nối.

Cái giá: khi hỏng, lỗi nằm dưới năm lớp class của người khác. Prompt thật sự gửi đi bị giấu. Câu hỏi đầu tiên khi dùng framework luôn là *làm sao in ra được đúng thứ đã gửi cho model?*

## Mẹo Python đứng sau dấu |

:::chay dau_gach_dung.py
class Khoi:
    def __init__(self, f):
        self.f = f
    def __or__(self, sau):  #: Python gọi hàm này khi gặp `a | b`. Ta trả về một khối mới, chạy `a` rồi đưa kết quả cho `b`.
        return Khoi(lambda x: sau.f(self.f(x)))
hoa = Khoi(str.upper)
them = Khoi(lambda s: s + "!")
noi = hoa | them  #: Chưa chạy gì cả, mới chỉ ghép.
print(noi.f("xin chào"))  #: Giờ mới chạy, từ trái sang phải.
:::

Cả cú pháp `prompt | model | parser` nổi tiếng của LangChain chỉ dựa trên một hàm này.


**1. Một giao diện chung.** Mọi thứ là một khối có `goi(x)`, `goi_nhieu(xs)` và `chay_dan(x)` (stream). LangChain gọi là *Runnable* với `invoke`, `batch`, `stream`.

**2. Nối khối.** `prompt | model | doc_json` tạo ra một khối mới, cũng có `goi`. Có thêm khối song song (một đầu vào, nhiều nhánh) và khối dự phòng (hỏng thì sang khối khác).

**3. Kho đồ có sẵn.** Hàng trăm bộ đọc file, bộ cắt đoạn, kho vector. Đây thường là lý do chính đáng nhất để dùng. LlamaIndex mạnh ở phần đọc và đánh chỉ mục tài liệu.

**4. Móc quan sát.** Mỗi khối báo khi bắt đầu, kết thúc, lỗi. Đúng là các span của bài trước.

**Khi nào dùng?**

| Tình huống | Nên |
| --- | --- |
| Một prompt, một model, vài hàm | SDK của hãng, không framework |
| Phải đọc 15 loại file | Dùng bộ đọc của LlamaIndex, phần còn lại tự viết |
| Agent dài hơi, cần dừng và chạy tiếp | Xem LangGraph, sau khi học xong Phase 9 |
| Thử ý tưởng trong một buổi chiều | Framework nào quen tay |
| Phần lõi quyết định chất lượng sản phẩm | Tự viết, để sửa được từng chữ trong prompt |

Các thư viện này đổi API rất nhanh. Ví dụ trên mạng cách đây một năm có thể đã không chạy. **Ý tưởng** ở bài này thì vẫn vậy.

:::hoi vi-sao tay
Dấu hiệu nào cho thấy framework đang cản đường bạn?
- [ ] Phải viết thêm vài dòng cấu hình lúc cài đặt, và tài liệu của nó thì dài hơn một trang :: Bình thường.
- [x] Muốn đổi một câu trong prompt mà phải kế thừa ba lớp và đọc mã nguồn cả buổi :: Lúc đó hãy thay riêng khối ấy bằng code của mình. Khối nào cũng chỉ là một hàm nhận vào và trả ra.
- [ ] Nó chạy chậm hơn 1 mili giây :: Không ai nhận ra bên cạnh 2 giây chờ model.
:::

# 4. Dây chuyền chạy
> Thử mẫu có khối hỏng để xem dự phòng.

:::thuat khoa=day-chuyen
## Chạy một dây chuyền
goi: chay(chuoi, x)
nhap: chuoi = ["viết hoa", ["đếm chữ", "đảo ngược"], "nối"] :: Các khối, ngoặc vuông là chạy song song
nhap: x = "phở bò" :: Đầu vào
mau: Khối hỏng có dự phòng | chuoi=["viết hoa", "hỏng?thêm !", "nối"]
mau: Khối hỏng không dự phòng | chuoi=["viết hoa", "hỏng", "thêm !"]
mau: Ba nhánh | chuoi=[["viết hoa", "đếm chữ", "thêm !"], "nối"]
kiem: 1 <= len(chuoi) <= 5 and isinstance(x, str) and len(x) <= 20 and all(k.split("?")[0] in KHOI and k.split("?")[-1] in KHOI for m in chuoi for k in (m if isinstance(m, list) else [m])) :: Khối có: viết hoa, đếm chữ, đảo ngược, thêm !, nối, hỏng. Viết a?b là a hỏng thì dùng b.
ve: hang [" // ".join(m) if isinstance(m, list) else m for m in chuoi] | sang=[i] if i is not None else [] | ten=Dây chuyền
ve: tu {"đang chảy qua": str(x)} | sang=["đang chảy qua"] | ten=Dữ liệu
ve: bang vet | cot=["khối", "ra"] | o=(len(vet) - 1, 1) if vet else None | ten=Vết, thứ mà framework tự ghi cho bạn
---
def hong(x): raise TimeoutError
KHOI = {"viết hoa": lambda x: str(x).upper(), "đếm chữ": lambda x: len(str(x)), "đảo ngược": lambda x: str(x)[::-1], "thêm !": lambda x: f"{x}!", "nối": lambda x: " + ".join(map(str, x)) if isinstance(x, list) else str(x), "hỏng": hong}
#%%
def chay(chuoi, x):
    vet, i = [], None
    for i, m in enumerate(chuoi):  #= Lấy khối kế tiếp
        if isinstance(m, list):  #= Một khối hay nhiều nhánh  #: || {len(m)} nhánh, mỗi nhánh nhận CÙNG đầu vào. || Một khối: "{m}".
            x = [KHOI[k](x) for k in m]  #= Chạy các nhánh, gom kết quả thành list  #: Ra {x}.
            vet += [[k, str(v)] for k, v in zip(m, x)]
            continue
        chinh, _, phu = m.partition("?")
        try:
            x = KHOI[chinh](x)  #= Đầu ra khối này là đầu vào khối sau  #: "{chinh}" đưa ra {x}.
            vet.append([chinh, str(x)])
        except TimeoutError:
            vet.append([chinh, "LỖI"])  #= Khối này hỏng  #: "{chinh}" ném TimeoutError. {'Có khối dự phòng.' if phu else 'Không có dự phòng, cả dây chuyền dừng.'}
            if not phu:
                return None
            x = KHOI[phu](x)  #= Chuyển sang khối dự phòng, cùng đầu vào  #: "{phu}" đưa ra {x}.
            vet.append([phu, str(x)])
    i = None
    return x  #: Kết quả: {x}.
:::

# 5. Tự code: LangChain bỏ túi
> Khoảng 40 dòng là có dấu gạch đứng, nhánh song song và dự phòng.

:::code day-chuyen
:::

# 6. Trong AI: RAG viết bằng dây chuyền của bạn
> Giống hệt ví dụ đầu tiên trong tài liệu của các framework, nhưng bạn biết từng dòng.

:::chay rag_day_chuyen.py
class Khoi:
    def __init__(self, f):
        self.f = f
    def goi(self, x):
        return self.f(x)
    def __or__(self, k):  #: Nối hai khối thành một.
        return Khoi(lambda x: k.goi(self.goi(x)))
def song_song(**nhanh):  #: Đưa cùng một đầu vào cho nhiều nhánh, gom kết quả thành dict.
    return Khoi(lambda x: {t: k.goi(x) for t, k in nhanh.items()})
KHO = [
    "Thư viện mở cửa từ 7 giờ tới 21 giờ",
    "Sinh viên nghỉ quá 6 buổi thì bị cấm thi",
    "Học lại phải đăng ký trước tuần thứ hai",
]
def tim_doan(cau):  #: Tìm đoạn có nhiều từ chung nhất với câu hỏi.
    tu = set(cau.lower().split())
    return max(KHO, key=lambda d: len(tu & set(d.lower().split())))
def model_gia(p):  #: Thay cho LLM thật: chép lại dòng tài liệu.
    return {"content": "Theo tài liệu: " + p.split("\n")[0].removeprefix("Tài liệu: ") + "."}
tim = Khoi(tim_doan)
giu = Khoi(lambda c: c)  #: Khối không làm gì, chỉ chuyển câu hỏi đi tiếp.
prompt = Khoi(lambda d: f"Tài liệu: {d['tai_lieu']}\nCâu hỏi: {d['cau_hoi']}")
model = Khoi(model_gia)
chu = Khoi(lambda m: m["content"])  #: Lấy phần chữ ra khỏi response.
rag = song_song(tai_lieu=tim, cau_hoi=giu) | prompt | model | chu  #: Cả pipeline RAG trong một dòng.
for c in ("thư viện mở mấy giờ", "nghỉ mấy buổi thì cấm thi"):
    print(f"{c}\n   {rag.goi(c)}")
xem_prompt = song_song(tai_lieu=tim, cau_hoi=giu) | prompt  #: Dừng giữa chừng để xem prompt thật.
print("\ndừng giữa dây chuyền để xem prompt thật:\n" + xem_prompt.goi("thư viện mở mấy giờ"))
:::

Dòng cuối là thói quen quý nhất khi dùng framework: **luôn tìm cách in ra prompt cuối cùng**.

# 7. Lỗi hay gặp
> Khi tiện quá mà quên nhìn.

:::hoi loi-1 tay
Dùng "agent dựng sẵn" của một framework. Hỏi một câu đơn giản mà tốn 40 nghìn token. Việc đầu tiên?
- [x] Bật nhật ký, xem nó gọi model mấy lần và mỗi lần gửi gì :: Hay gặp: prompt mẫu rất dài, lịch sử gửi lại toàn bộ, hoặc nó âm thầm thử lại khi đọc JSON lỗi.
- [ ] Đổi ngay sang framework khác, vì cái này viết quá tốn token :: Có thể gặp lại đúng vấn đề đó.
- [ ] Tăng ngân sách :: Chưa biết tiền đi đâu.
:::

:::hoi loi-2
Lambda trong vòng lặp khi nối khối. In ra gì?
```
f = [lambda x: x + i for i in range(3)]
print([g(0) for g in f])
```
- [ ] [0, 1, 2] :: Các lambda dùng chung biến i.
- [x] [2, 2, 2] :: i được đọc lúc **chạy**, khi đó đã là 2. Khi tự viết framework nhỏ rất hay dính. Sửa bằng `lambda x, i=i: x + i`.
- [ ] Báo lỗi :: Chạy bình thường.
:::

# 8. Bài tập
> Bài cuối là bộ đếm số lần gọi, để không bao giờ bị bất ngờ.

:::baitap song-song-that du-phong dem-goi
:::

# 9. Kiểm tra
> Nhớ cỡ ren ống nước.

:::giaithich giai-thich
LangChain hay LlamaIndex thật ra làm gì? Khi nào bạn dùng, khi nào bạn tự viết?
- Chúng đặt một giao diện chung cho model, kho vector, bộ đọc file để nối và thay thế dễ dàng.
- Nối khối là đầu ra khối này thành đầu vào khối sau, thêm chạy song song, dự phòng và móc quan sát.
- Đáng dùng khi cần nhiều bộ đọc có sẵn hoặc thử nhanh ý tưởng.
- Tự viết khi hệ thống nhỏ hoặc phần đó quyết định chất lượng, và luôn phải xem được prompt thật.
:::

:::hoi kt-1 tay
Người mới hỏi: "Học LangChain trước hay học API trước?". Trả lời?
- [x] API trước, một hai tuần là đủ, rồi đọc LangChain như đọc code của người khác :: Biết bên dưới rồi thì học framework nào cũng nhanh, và biết khi nào không cần nó.
- [ ] LangChain trước, vì nó đã gói sẵn API ở bên trong nên học một được hai :: Phỏng vấn tốt sẽ hỏi bên dưới nó là gì.
- [ ] Không cần học cái nào :: Thực tế sẽ gặp cả hai.
:::
