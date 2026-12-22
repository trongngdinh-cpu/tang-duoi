import json


def doc(status, body):
    if 200 <= status < 300:
        return json.loads(body) if body else None
    if status == 404:
        return None
    if status in (401, 403):
        raise PermissionError(f"không có quyền ({status})")
    if status == 429 or status >= 500:
        raise ConnectionError(f"thử lại sau ({status})")
    raise ValueError(f"yêu cầu sai ({status}): {body[:100]}")
