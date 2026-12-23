import json


def doc(status, body):
    if 200 <= status < 300:  #: Mọi mã 2xx đều là thành công, không chỉ 200.
        return json.loads(body) if body else None  #: Mã 204 nghĩa là "xong, không có gì để đưa". Body rỗng mà đưa vào `json.loads` thì báo lỗi, nên hỏi trước.
    if status == 404:  #: Không có thứ đó là một câu trả lời bình thường, không phải sự cố.
        return None
    if status in (401, 403):  #: Dùng `in` với tuple gọn hơn viết hai lần `==`.
        raise PermissionError(f"không có quyền ({status})")  #: Loại lỗi riêng, để người gọi biết là gọi lại cũng vô ích.
    if status == 429 or status >= 500:  #: Nhóm **nên thử lại**: quá nhanh, hoặc máy chủ có chuyện.
        raise ConnectionError(f"thử lại sau ({status})")  #: Người gọi chỉ cần bắt đúng loại này để thử lại.
    raise ValueError(f"yêu cầu sai ({status}): {body[:100]}")  #: Còn lại là lỗi do mình gửi sai. Kèm 100 ký tự đầu của body để biết máy chủ phàn nàn gì, không kèm hết vì có thể rất dài.
