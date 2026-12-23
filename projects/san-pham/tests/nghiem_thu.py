"""Nghiệm thu: hệ thống đang chạy bằng `docker compose up -d --build --wait`, script này hỏi, phá, rồi hỏi lại.

    python tests/nghiem_thu.py            # chạy hết
    python tests/nghiem_thu.py worker db  # chỉ các mục có tên chứa chữ đó
"""
import concurrent.futures as cf
import json
import subprocess
import sys
import time
import uuid

import httpx

WEB = httpx.Client(base_url="http://127.0.0.1:8000", timeout=30)
DC = lambda *a, **k: subprocess.run(["docker", "compose", *a], capture_output=True, text=True, check=True, **k).stdout
GIA = lambda **k: DC("exec", "-T", "web", "python", "-c", f"import httpx; print(httpx.post('http://model-gia:9000/dieu-khien', params={k!r}).text)")
SQL = lambda q: DC("exec", "-T", "db", "psql", "-U", "app", "-tAc", q).strip()
HOC_PHI = "Sinh viên nộp học phí trước ngày 15 tháng 9.\n\nQuá hạn thì bị khóa tài khoản đăng ký môn."
THU_VIEN = "Thư viện mở cửa tới 21 giờ các ngày trong tuần.\n\nMỗi lần được giữ tối đa 5 quyển."


def nguoi(gioi_han=100000) -> dict:
    return {"Authorization": "Bearer " + DC("exec", "-T", "web", "python", "-m", "san_pham.quan_tri", "them", uuid.uuid4().hex, str(gioi_han)).strip()}


def them(ai, chu, **h) -> int:
    r = WEB.post("/tai-lieu", json={"ten": "t", "chu": chu}, headers=ai | h); assert r.status_code == 202, r.text; return r.json()["ma"]


def cho(dk, giay=40, buoc=0.3):
    t = time.time()
    while time.time() - t < giay:
        try:
            if x := dk(): return x
        except httpx.HTTPError: pass
        time.sleep(buoc)
    raise AssertionError(f"chờ {giay} giây mà chưa được")


def xong(ai, *ma): cho(lambda: all(WEB.get(f"/tai-lieu/{m}", headers=ai).json().get("tt") == "xong" for m in ma))
def hoi(ai, cau): return WEB.post("/hoi", json={"cau": cau}, headers=ai)


def kiem_cua_vao():
    assert WEB.get("/song").json() == {"ok": True} and WEB.get("/san-sang").status_code == 200
    assert hoi({}, "a").status_code == 401 and hoi({"Authorization": "Bearer sai"}, "a").status_code == 401
    ai = nguoi(); assert hoi(ai, "").status_code == 422 and WEB.get("/tai-lieu/999999", headers=ai).status_code == 404 and hoi(ai, "gì cũng được").json()["chu"] == "Tài liệu không nói."


def kiem_hoi_dap_va_quyen():
    lan, nam = nguoi(), nguoi(); a, b = them(lan, HOC_PHI), them(lan, THU_VIEN); xong(lan, a, b)
    r = hoi(lan, "đóng tiền học khi nào").json(); assert "15 tháng 9" in r["chu"] and r["nguon"][0]["ma"] == a, r
    r = hoi(lan, "mượn sách tới mấy giờ").json(); assert "21 giờ" in r["chu"] and r["nguon"][0]["ma"] == b, r
    assert hoi(lan, "công thức nấu phở").json()["nguon"] == []
    assert hoi(nam, "đóng tiền học khi nào").json()["nguon"] == [], "Nam đọc được tài liệu của Lan"
    assert WEB.get(f"/tai-lieu/{a}", headers=nam).status_code == 404 and WEB.delete(f"/tai-lieu/{a}", headers=nam).status_code == 404
    assert WEB.delete(f"/tai-lieu/{a}", headers=lan).status_code == 204 and hoi(lan, "đóng tiền học khi nào").json()["nguon"] == []
    assert SQL(f"SELECT count(*) FROM doan WHERE tai_lieu_id = {a}") == "0", "xóa rồi mà đoạn vẫn còn"


def kiem_gui_trung():
    ai, k = nguoi(), {"Idempotency-Key": uuid.uuid4().hex}
    with cf.ThreadPoolExecutor(10) as p: ma = set(p.map(lambda _: them(ai, HOC_PHI, **k), range(20)))
    assert len(ma) == 1 and them(ai, HOC_PHI) not in ma; xong(ai, *ma); assert WEB.get(f"/tai-lieu/{ma.pop()}", headers=ai).json()["doan"] == 1


def kiem_worker_chet():
    """Giết worker đúng lúc đang làm. Không mất việc nào, không đoạn nào bị nhân đôi."""
    ai = nguoi(); GIA(cham=0.15)
    try:
        ma = [them(ai, "\n\n".join(f"Tài liệu {i} đoạn {j} " + "chữ " * 150 for j in range(5))) for i in range(12)]
        time.sleep(1); DC("kill", "worker"); time.sleep(1); do_dang = sum(WEB.get(f"/tai-lieu/{m}", headers=ai).json()["tt"] != "xong" for m in ma); assert do_dang > 0; DC("start", "worker"); cho(lambda: all(WEB.get(f"/tai-lieu/{m}", headers=ai).json()["tt"] == "xong" for m in ma), 60)
    finally: GIA()
    assert all(WEB.get(f"/tai-lieu/{m}", headers=ai).json()["doan"] == 5 for m in ma)


def kiem_viec_hong_vao_hang_chet():
    ai = nguoi(); GIA(hong_giay=600)
    try: m = them(ai, "abc"); cho(lambda: WEB.get(f"/tai-lieu/{m}", headers=ai).json()["tt"] == "hong", 90)
    finally: GIA()
    assert SQL(f"SELECT lan || ' ' || tt FROM viec WHERE tai_lieu_id = {m}") == "5 chet"; xong(ai, them(ai, "việc sau vẫn chạy"))


def kiem_model_chet_thi_giam_nhe():
    ai = nguoi(); m = them(ai, HOC_PHI); xong(ai, m); GIA(hong_giay=600)
    try: r = hoi(ai, "hạn nộp học phí"); assert r.status_code == 200 and r.json()["che_do"] == "chi-tim" and "15 tháng 9" in r.json()["nguon"][0]["chu"], r.text
    finally: GIA()
    assert hoi(ai, "hạn nộp học phí").json()["che_do"] == "du"


def kiem_gioi_han_va_redis_chet():
    ai = nguoi(5); time.sleep(max(0, 61 - time.time() % 60) if time.time() % 60 > 45 else 0); ma = [hoi(ai, "a") for _ in range(8)]
    assert [r.status_code for r in ma] == [200] * 5 + [429] * 3 and 0 < int(ma[-1].headers["Retry-After"]) <= 60; DC("stop", "redis")
    try: assert hoi(ai, "a").status_code == 200, "Redis chết không được kéo cả hệ thống chết theo"
    finally: DC("start", "redis")


def kiem_db_khoi_dong_lai():
    ai = nguoi(); m = them(ai, HOC_PHI); xong(ai, m); DC("stop", "db"); assert hoi(ai, "a").status_code == 503 and WEB.get("/song").status_code == 200 and WEB.get("/san-sang").status_code == 503
    DC("start", "db"); cho(lambda: hoi(ai, "hạn nộp học phí").status_code == 200, 60); assert "15 tháng 9" in hoi(ai, "hạn nộp học phí").json()["chu"]; xong(ai, them(ai, THU_VIEN))


def kiem_tat_tu_te():
    """Đang trả lời dở mà nhận lệnh tắt thì phải trả lời cho xong."""
    ai = nguoi(); m = them(ai, HOC_PHI); xong(ai, m); GIA(cham=1.5)
    try:
        with cf.ThreadPoolExecutor(1) as p: f = p.submit(hoi, ai, "hạn nộp học phí"); time.sleep(0.5); DC("stop", "web"); assert f.result().status_code == 200 and "15 tháng 9" in f.result().json()["chu"]
    finally: DC("start", "web"); cho(lambda: WEB.get("/san-sang").status_code == 200); GIA()


def kiem_tai():
    ai = nguoi(); m = them(ai, HOC_PHI + "\n\n" + THU_VIEN); xong(ai, m); GIA(cham=0.05)
    def mot(_): t = time.perf_counter(); r = hoi(ai, "hạn nộp học phí"); return r.status_code, time.perf_counter() - t
    with cf.ThreadPoolExecutor(20) as p: kq = list(p.map(mot, range(300)))
    GIA(); l = sorted(t for _, t in kq); print(f"      p50 {l[150] * 1000:.0f} ms, p95 {l[285] * 1000:.0f} ms", flush=True); assert {c for c, _ in kq} == {200} and l[285] < 2


def kiem_log_va_metric():
    ai = nguoi(); bi_mat = "mã két sắt 7391"; xong(ai, them(ai, bi_mat)); hoi(ai, bi_mat); r = WEB.get("/san-sang", headers={"x-request-id": "thu-123"}); assert r.headers["x-request-id"] == "thu-123"
    log = DC("logs", "--no-log-prefix", "web", "worker"); dong = [json.loads(x) for x in log.splitlines() if x.startswith("{")]; assert any(d.get("ma") == "thu-123" for d in dong) and any(d["su_kien"] == "viec_xong" for d in dong)
    assert "két sắt" not in log and ai["Authorization"][7:] not in log, "log không được có nội dung tài liệu hay khóa"
    m = WEB.get("/metrics").text; assert 'luot_total{duong="/hoi",ma="200"}' in m and 'giay_bucket{duong="/hoi",le="+Inf"}' in m


if __name__ == "__main__":
    hong = 0
    for ten, f in [(k[5:], v) for k, v in list(globals().items()) if k.startswith("kiem_")]:
        if len(sys.argv) > 1 and not any(x in ten for x in sys.argv[1:]): continue
        t = time.time()
        try: f(); print(f"đạt   {ten} ({time.time() - t:.0f} giây)", flush=True)
        except Exception as e: hong += 1; print(f"HỎNG  {ten}: {type(e).__name__}: {str(e)[:500]}", flush=True)
    sys.exit(hong > 0)
