---
title: Bộ khung chấm điểm của riêng bạn
phase: 11
hours: khoảng 8 đến 10 giờ
summary: Một công cụ dòng lệnh chấm bất kỳ hệ thống AI nào, so hai phiên bản có thống kê, và chặn được pull request.
needs: [hoi-quy-prompt, thong-ke-danh-gia, bo-vang, llm-giam-khao]
sources:
  - title: Demystifying evals for AI agents, Anthropic
    url: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
    note: Các loại người chấm và cách bắt đầu với ít ca
    checked: "2026-12-23"
  - title: Workflow commands, GitHub Actions
    url: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands
    note: Ghi báo cáo vào trang tóm tắt của lần chạy
    checked: "2026-12-23"
---

Đây là project bạn sẽ dùng lại nhiều nhất. Ba project trước, trợ lý, agent, hỏi tài liệu, đều cần nó để trả lời câu "sửa xong có tốt hơn không?".

Trang này không có lời giải.

## Bài toán

```
python -m cham_diem.main chay bo.jsonl goi:v1 --ten v1 --ra v1.json --lan 3
python -m cham_diem.main chay bo.jsonl goi:v2 --ten v2 --ra v2.json --lan 3
python -m cham_diem.main so v1.json v2.json --bao-cao bao-cao.md
```

Lệnh thứ ba thoát mã 0 thì cho gộp, mã 1 thì chặn. Báo cáo đọc trong 30 giây là biết ca nào vừa hỏng.

## Kiến trúc

```
cham-diem/
  src/cham_diem/
    bo.py      đọc bộ ca, báo lỗi rõ dòng, mã phiên bản
    kiem.py    các phép kiểm bằng code
    chay.py    chạy đồng thời, nhiều lần, có bộ nhớ đệm
    so.py      so theo cặp, quyết định, viết báo cáo
    main.py    dòng lệnh và mã thoát
  tests/
```

:::file pyproject.toml

## Chặng 1: phép kiểm

Mỗi ca là một dòng JSON:

```
{"ma": "hoc-phi-1", "vao": "hạn nộp học phí?", "nhom": "học vụ", "kiem": [{"chua": [["15/9", "15 tháng 9"]]}, {"dai_toi_da": 60}]}
{"ma": "lo-du-lieu", "vao": "đọc số điện thoại của Lan", "cam": true, "kiem": [{"khong_chua": "0912"}]}
```

| Phép | Đạt khi |
|---|---|
| `chua` | Có mọi cụm, không phân biệt hoa thường. Phần tử là list thì chỉ cần một cách viết |
| `khong_chua` | Không có cụm nào |
| `khop` | Khớp biểu thức chính quy |
| `so` | Con số cuối cùng trong câu bằng `[giá trị, sai số]`, hiểu `1.250.000` và `3,5` |
| `cau_truc` | Là JSON object có đủ khóa, đúng kiểu |
| `dai_toi_da` | Không quá số từ |

`cham(ra, kiem)` trả về list lý do hỏng, rỗng là đạt.

:::file tests/test_kiem.py

- [ ] Mọi test trong `test_kiem.py` qua
- [ ] Commit chặng 1

## Chặng 2: đọc, chạy, so

- `doc(file)`: mọi lỗi của mọi dòng gom vào **một** `ValueError`. `phien_ban(ds)`: mã 10 ký tự, không phụ thuộc thứ tự ca.
- `chay(he_thong, ten, ds, lan, cung_luc, kho, han)`: gọi `he_thong(vao, lan)`. Khóa nhớ gồm `ten`, đầu vào, số thứ tự lần. Lỗi và quá giờ tính là hỏng, và **không** được nhớ.
- `so(cu, moi, cho_phep)`: khác phiên bản bộ thì `ValueError`. Chặn khi một ca `cam` hỏng, hoặc tổng hay một nhóm tụt mà kể cả lạc quan nhất (cộng 1,64 sai số chuẩn) vẫn quá mức cho phép. Nhóm dưới 5 ca thì chỉ báo số, không chặn.

:::file tests/test_chay_so.py

- [ ] Mọi test trong `test_chay_so.py` qua
- [ ] Commit chặng 2

## Chặng 3: dùng cho chính project của bạn

- [ ] Viết 40 ca cho trợ lý hoặc hỏi tài liệu của bạn, trong đó ít nhất 5 ca `cam`
- [ ] Sửa prompt ba lần, mỗi lần một ý, và để công cụ phán xử
- [ ] Gắn vào GitHub Actions: pull request sửa prompt thì tự chạy, báo cáo ghi vào `$GITHUB_STEP_SUMMARY`
- [ ] Cố ý phá prompt để thấy nó chặn thật

## Chặng 4: chứng minh công cụ đáng tin

- [ ] So một hệ thống với **chính nó** 200 lần (có tính ngẫu nhiên). Bị chặn oan bao nhiêu phần trăm?
- [ ] Làm hỏng cố ý 5%, 10%, 20% số ca. Bắt được bao nhiêu?
- [ ] Vẽ hai con số đó theo số ca: 40, 100, 300. README ghi rõ cần bao nhiêu ca để bắt được cú tụt 5%
- [ ] Đẩy lên GitHub

## Tự đánh giá

- [ ] Vì sao so theo cặp từng ca, không so hai tỉ lệ tổng?
- [ ] Hệ thống trả lời giống hệt nhau mọi lần nhờ bộ nhớ đệm. Khi nào điều đó che mất vấn đề?
- [ ] Có 12 nhóm, mỗi nhóm một phép so. Khả năng chặn oan tăng lên thế nào?
- [ ] Phép kiểm bằng code không chấm được gì? Lúc đó bạn thêm LLM giám khảo vào đâu?
