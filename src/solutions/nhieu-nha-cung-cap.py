class BocA:  #: Một **adapter**: giữ SDK bên trong, đưa ra ngoài đúng hình dạng mà ứng dụng muốn.
    def __init__(self, sdk):
        self.sdk = sdk

    def hoi(self, tin):
        r = self.sdk.chat(tin, model="a-1")  #: Gọi theo kiểu riêng của hãng A.
        return r["choices"][0]["message"]["content"], r["usage"]["total"]  #: Đổi về dạng chung: một cặp (chữ, số token). Mọi chi tiết lắt léo dừng lại ở đây.


class BocB:  #: Hãng B khác hẳn: lời dặn hệ thống phải tách riêng.
    def __init__(self, sdk):
        self.sdk = sdk

    def hoi(self, tin):
        he_thong = "\n".join(t["content"] for t in tin if t["role"] == "system")  #: Nhặt các tin có vai `system` ra, ghép lại.
        r = self.sdk.create(system=he_thong, turns=[(t["role"], t["content"]) for t in tin if t["role"] != "system"])  #: Phần còn lại đổi sang dạng tuple mà hãng B đòi.
        return r.text, r.tokens_in + r.tokens_out  #: Hãng B đếm token vào và ra riêng, nên phải cộng.


def tro_ly(llm, he_thong, cau):  #: Không có một chữ nào nói về hãng A hay B.
    chu, _ = llm.hoi([{"role": "system", "content": he_thong}, {"role": "user", "content": cau}])  #: Chỉ cần phần chữ. Tên `_` là "có nhưng không dùng".
    return chu
