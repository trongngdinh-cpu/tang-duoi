from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
class GhiChu(BaseModel):
    chu: str = Field(min_length=1, max_length=200)
def tao_app():
    app, kho = FastAPI(), {}  #: Kho nằm trong hàm nên mỗi app có kho riêng. Nhờ vậy test nào cũng bắt đầu từ kho trống.
    @app.post("/ghi-chu", status_code=201)  #: 201 là "đã tạo ra thứ mới".
    async def them(g: GhiChu):  #: Kiểu là class Pydantic thì FastAPI hiểu: đọc thân request, kiểm, sai thì tự trả 422.
        i = len(kho) + 1
        kho[i] = {"id": i, "chu": g.chu}
        return kho[i]
    @app.get("/ghi-chu/{id}")
    async def doc(id: int):  #: Tên trùng với `{id}` trong đường dẫn thì lấy từ đường dẫn. `int` làm `/ghi-chu/abc` bị từ chối trước khi vào hàm.
        if id not in kho:
            raise HTTPException(404, "không có ghi chú này")
        return kho[id]
    @app.get("/ghi-chu")
    async def tim(tim: str = "", toi_da: int = Query(10, ge=1, le=50)):  #: Tham số không có trong đường dẫn thì lấy từ phần sau dấu hỏi. Luôn đặt trần cho số kết quả, nếu không một người gọi có thể kéo sập máy chủ.
        return [g for g in kho.values() if tim.lower() in g["chu"].lower()][:toi_da]
    return app
