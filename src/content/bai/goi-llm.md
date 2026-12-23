---
title: Gọi LLM qua API
phase: 8
order: 1
summary: Không có phép màu, chỉ là một request HTTP với một danh sách tin nhắn. Hiểu từng trường gửi đi và nhận về.
pattern: gửi cả hội thoại, đọc lý do dừng, tính tiền
needs: [instruct, http-api]
mainTask: goi-llm
lab:
  id: goi-llm
  title: Một lượt gọi, từng trường
  text: Xem request đi, response về, và các nhánh phải xử lý.
sources:
  - "Claude API, Python SDK | https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python | Cách gọi messages.create"
  - "Claude API, Stop reasons | https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons | Các lý do dừng và cách xử lý"
  - "OpenAI API, Responses | https://developers.openai.com/api/reference/python/resources/responses | Cách gọi responses.create"
---

# 1. Nó không nhớ bạn là ai
> Bạn gọi API: "Tôi tên Trọng." Gọi tiếp: "Tôi tên gì?"

:::hoi doan-1 tay
Lượt gọi thứ hai chỉ gửi câu "Tôi tên gì?". Model trả lời sao?
- [ ] "Bạn tên Trọng" :: Nó không giữ gì giữa hai lượt gọi.
- [x] Nó không biết :: API **không có trí nhớ**. Trang chat nhớ được là vì mỗi lần nó gửi lại **toàn bộ** hội thoại từ đầu.
- [ ] Báo lỗi vì thiếu ngữ cảnh :: Câu hỏi vẫn hợp lệ.
:::

:::hoi nhac-1 tay
Nhắc bài Từ máy viết tiếp thành trợ lý. Danh sách tin nhắn bạn gửi được đổi thành gì trước khi vào model?
- [x] Một dãy token theo chat template :: `role` và `content` chỉ là cách viết cho người đọc. Bên trong vẫn là đoán token tiếp theo.
- [ ] Một vector :: Vector là bước sau, trong model.
- [ ] Giữ nguyên JSON, model đọc thẳng được :: Model không đọc JSON của request.
:::

# 2. Gửi thư cho một người mất trí nhớ
> Rất giỏi, trả lời rất nhanh, nhưng quên ngay khi gấp thư lại.

Muốn trò chuyện tiếp, mỗi lá thư phải chép lại toàn bộ thư từ trước. Thư ngày càng dày, tiền tem ngày càng đắt. Đó là lý do hội thoại dài thì tốn hơn, dù câu hỏi mới chỉ có một dòng.

# 3. Request và response
> Dạng này gần như giống nhau ở mọi nhà cung cấp.

## API là gì trong trường hợp này

Model nằm trên máy chủ của người khác. Bạn gửi một **HTTP request** chứa JSON, họ chạy model rồi trả về một JSON khác. Không có gì bí ẩn: `requests.post` là đủ, SDK chỉ gói lại cho gọn.

Ba vai trong danh sách tin nhắn:
- `system`: lời dặn cho cả cuộc trò chuyện, người dùng không thấy.
- `user`: người dùng nói.
- `assistant`: model nói. Các lượt cũ của model cũng phải gửi lại, vì nó không nhớ gì.

:::chay doc_response.py
tra_ve = {  #: Một response thật trông như thế này, đã bỏ bớt vài trường.
    "id": "msg_01", "role": "assistant", "stop_reason": "max_tokens",
    "content": [{"type": "text", "text": "Paris là thủ đô của Pháp. Thành phố này nằm bên"}],
    "usage": {"input_tokens": 24, "output_tokens": 20},
}
chu = "".join(k["text"] for k in tra_ve["content"] if k["type"] == "text")  #: `content` là một **list** các khối, nên phải lọc lấy khối chữ rồi nối lại.
print(chu)
if tra_ve["stop_reason"] == "max_tokens":  #: Chữ nghe như bình thường, nhưng câu bị cắt ngang. Không đọc `stop_reason` thì không biết.
    print("CẢNH BÁO: câu trả lời bị cắt vì hết hạn mức token")
gia_vao, gia_ra = 3 / 1e6, 15 / 1e6  #: Giá giả định: đô la cho mỗi token vào và ra.
u = tra_ve["usage"]
print(f"tốn {u['input_tokens'] * gia_vao + u['output_tokens'] * gia_ra:.6f} đô la")
:::

**Vì sao hội thoại dài thì đắt?** Mỗi lượt thêm 200 token. Lượt thứ 10 phải gửi lại 9 lượt cũ. Tổng số token đã gửi sau 10 lượt là $200 \times (1 + 2 + \dots + 10) = 11\,000$, không phải 2000.


Với Anthropic:

```python
import os
from anthropic import Anthropic

client = Anthropic()                      # đọc khóa từ biến môi trường ANTHROPIC_API_KEY
r = client.messages.create(
    model=os.environ["MODEL"],            # tên model để ngoài code, vì nó thay đổi thường xuyên
    max_tokens=500,
    system="Trả lời ngắn gọn bằng tiếng Việt.",
    messages=[{"role": "user", "content": "Thủ đô của Pháp?"}],
)
print(r.content[0].text, r.stop_reason, r.usage.input_tokens, r.usage.output_tokens)
```

Với OpenAI: `client.responses.create(model=..., input=[...])`, chữ nằm trong `r.output_text`.

**Bốn thứ trong response phải đọc, không chỉ mỗi chữ:**

- `content` là **danh sách** khối. Có thể có nhiều khối, và không phải khối nào cũng là chữ.
- `stop_reason`: `end_turn` là nói xong. `max_tokens` là **bị cắt ngang**, câu trả lời thiếu đuôi. `tool_use` là nó muốn gọi hàm. `refusal` là nó từ chối.
- `usage`: số token vào và ra, để tính tiền.
- Mã HTTP: 429 là quá nhanh, 5xx là phía máy chủ, hai loại này thử lại được. 400 và 401 thì thử lại vô ích.

**Khóa API** không bao giờ nằm trong code, trong git, hay trong trang web gửi cho người dùng. Ai có khóa là tiêu được tiền của bạn.

**Muốn miễn phí?** Ollama chạy model mở trên máy bạn, cùng kiểu gọi HTTP, không cần khóa. Notebook ở bước 6 dùng cách này.

:::hoi vi-sao tay
Vì sao phải đặt `max_tokens`?
- [ ] Để model viết ngắn gọn hơn và tự biết dừng đúng chỗ hết ý :: Nó không biết con số này khi viết, chỉ bị cắt khi chạm trần.
- [x] Để chặn trần chi phí và thời gian nếu nó viết mãi :: Muốn ngắn thì phải **dặn** trong prompt. Trần chỉ là cầu chì.
- [ ] Để tăng độ chính xác :: Không liên quan.
:::

# 4. Từng nhánh phải xử lý
> Đổi tình huống để xem code đi đường nào.

:::thuat khoa=goi-llm
## Gọi có thử lại
goi: hoi(ma)
nhap: ma = [429, 200] :: Mã trả về của từng lần gọi. Thêm "cắt" sau 200 nếu bị cắt ngang
mau: Lỗi máy chủ rồi được | ma=[500, 503, 200]
mau: Sai khóa | ma=[401]
mau: Bị cắt vì max_tokens | ma=[200, "cắt"]
mau: Hỏng mãi | ma=[500, 500, 500, 500]
kiem: 1 <= len(ma) <= 5 and ma[0] in (200, 400, 401, 429, 500, 503) :: 1 tới 5 mã, trong 200, 400, 401, 429, 500, 503.
ve: day ma | tro={"lan": lan} if lan is not None else {} | ten=Máy chủ trả về
ve: hang nhat_ky | sang=[len(nhat_ky) - 1] if nhat_ky else [] | ten=Nhật ký
bien: lan, cho
---
#%%
def hoi(ma):
    nhat_ky, lan, cho, moc = [], None, 0, 0
    for lan in range(3):  #= Tối đa 3 lần
        m = ma[min(lan, len(ma) - 1)]
        nhat_ky.append(f"lần {lan + 1}: {m}")  #= Gửi request, nhận mã HTTP  #: Lần {lan + 1}: máy chủ trả {m}.
        if m == 200:  #= Thành công?  #: || Có kết quả, đọc tiếp lý do dừng. || Chưa được, xem có nên thử lại không.
            if "cắt" in ma:
                return "thiếu đuôi"  #= Bị cắt ngang thì phải biết, đừng coi là xong  #: stop_reason là max_tokens. Câu trả lời thiếu đuôi: tăng trần hoặc chia nhỏ việc.
            return "xong"  #= Nói xong thì trả kết quả  #: stop_reason là end_turn. Đọc chữ và cộng tiền theo usage.
        if m in (400, 401):  #= Lỗi do mình thì dừng ngay  #: || Lỗi {m} là do request sai hoặc sai khóa. Gửi lại y nguyên thì vẫn sai. || Lỗi {m} là tạm thời, thử lại được.
            return "sửa request"
        cho = 2 ** lan
        nhat_ky.append(f"chờ {cho} giây")  #= Chờ lâu dần rồi thử lại  #: Chờ {cho} giây (thêm chút ngẫu nhiên) rồi gọi lại.
    return "bỏ cuộc"  #= Hết lượt thì báo lỗi rõ ràng  #: Ba lần đều hỏng. Báo cho người dùng, đừng im lặng.
:::

# 5. Tự code: client của bạn
> Viết thứ nằm bên trong SDK. Máy chủ giả được đưa vào để chấm.

:::code goi-llm
:::

# 6. Trong AI: gọi model thật
> Notebook gọi một model chạy tại chỗ bằng HTTP thuần, không SDK.

:::notebook llm-api
:::

# 7. Lỗi hay gặp
> Hai lỗi tốn tiền thật.

:::hoi loi-1 tay
Code lấy `r.content[0].text` chạy tốt cả tháng, rồi một hôm báo lỗi `has no attribute 'text'`. Vì sao?
- [ ] SDK tự cập nhật nên cách lấy chữ đã đổi sang tên khác :: SDK không đổi.
- [x] Khối đầu tiên hôm đó không phải khối chữ :: `content` là danh sách khối, có thể là khối suy nghĩ hoặc khối gọi hàm. Luôn lọc theo `type == "text"`.
- [ ] Hết tiền :: Hết tiền thì báo lỗi HTTP.
:::

:::hoi loi-2
Vòng lặp gửi lại cả hội thoại. Mỗi lượt thêm 100 token. In ra tổng token vào sau 10 lượt?
```
print(sum(100 * k for k in range(1, 11)))
```
- [ ] 1000 :: Đó là khi mỗi lượt chỉ gửi phần mới.
- [x] 5500 :: Tăng theo bình phương số lượt. Hội thoại 100 lượt thì tốn 505 nghìn token chứ không phải 10 nghìn. Prompt caching và tóm tắt sinh ra vì con số này.
- [ ] 10000 :: Lượt đầu còn ngắn.
:::

# 8. Bài tập
> Bài giữa tính hóa đơn cuối tháng.

:::baitap doc-response hoa-don doi-dinh-dang
:::

# 9. Kiểm tra
> Nhớ người giỏi mà mất trí nhớ.

:::giaithich giai-thich
Khi bạn gõ câu thứ ba trong một ứng dụng chat, ứng dụng gửi gì tới API và đọc gì từ kết quả?
- Gửi toàn bộ các tin nhắn trước đó kèm vai trò, lời dặn hệ thống và câu mới.
- API không nhớ gì nên thiếu tin nào thì model không biết tin đó.
- Đọc các khối nội dung, lý do dừng, số token đã dùng.
- Xử lý riêng khi bị cắt ngang, bị giới hạn tốc độ hoặc lỗi máy chủ.
:::

:::hoi kt-1 tay
Nhận lỗi 429 liên tục. Cách xử lý đúng?
- [ ] Gọi lại ngay lập tức nhiều lần liên tiếp, vì thế nào cũng có một lần lọt qua được giới hạn :: Càng làm tình hình tệ hơn.
- [x] Chờ lâu dần có thêm ngẫu nhiên, tôn trọng header retry-after nếu có :: Ngẫu nhiên để nhiều máy không cùng gọi lại một lúc.
- [ ] Đổi khóa API khác :: Né giới hạn thì có thể vi phạm điều khoản.
:::
