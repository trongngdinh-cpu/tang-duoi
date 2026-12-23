from pydantic import BaseModel, Field, ValidationError, model_validator
class Mon(BaseModel):
    ten: str = Field(min_length=1)
    so_luong: int = Field(ge=1)  #: `ge` là *greater or equal*. Điều kiện nằm ngay cạnh trường, đọc schema là hiểu luật.
    gia: int = Field(ge=0)
class Don(BaseModel):
    khach: str
    mon: list[Mon] = Field(min_length=1)  #: Lồng class vào nhau: Pydantic kiểm từng món, và báo lỗi kèm số thứ tự của món đó.
    tong: int
    @model_validator(mode="after")  #: Chạy sau khi mọi trường đã đúng kiểu, nên ở đây dùng các trường thoải mái.
    def dung_tong(self):
        that = sum(m.so_luong * m.gia for m in self.mon)
        if self.tong != that:
            raise ValueError(f"tong ghi {self.tong}, tính ra {that}")  #: LLM rất hay cộng sai. Con số nào tính lại được thì phải tính lại.
        return self
def doc_don(chu):
    try:
        return Don.model_validate_json(chu), []
    except ValidationError as e:  #: Gom **mọi** lỗi một lượt, kể cả lỗi không phải JSON. Gửi cả list này lại cho model thì nó sửa được hết trong một lần.
        return None, [f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors()]
