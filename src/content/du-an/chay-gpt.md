---
title: Tự viết chương trình chạy GPT
phase: 7
hours: khoảng 7 đến 9 giờ
summary: Đọc trọng số của mini GPT đã học Truyện Kiều, chạy nó bằng NumPy thuần, có KV cache. Kết quả phải khớp bản PyTorch từng con số.
needs: [transformer, kv-cache, sampling, luong-tu-hoa, mini-gpt]
sources:
  - title: GPT in 60 Lines of NumPy
    url: https://jaykmody.com/blog/gpt-from-scratch/
    note: Cùng ý tưởng với GPT-2. Đọc sau khi tự làm xong chặng 2
    checked: "2026-12-23"
  - title: llama.cpp
    url: https://github.com/ggml-org/llama.cpp
    note: Chương trình thật mà project này là bản thu nhỏ
    checked: "2026-12-23"
---

Ollama, llama.cpp, vLLM đều làm một việc: đọc file trọng số rồi nhân ma trận cho nhanh. Bạn sẽ viết bản nhỏ của chúng, cho một model thật: con mini GPT đang chạy trong bài cuối Phase 7.

Trang này không có lời giải. Bộ test so logits của bạn với bản PyTorch, sai một dấu cộng là lộ.

## Bài toán

1. Đọc file trọng số 8 bit.
2. Chạy đúng một lượt Transformer bằng NumPy.
3. Viết tiếp từng ký tự, không tính lại những gì đã tính.
4. Chọn token theo nhiệt độ, top-k, top-p.

## Kiến trúc

```
chay-gpt/
  mo-hinh/       kieu.json, mau.json
  src/chay_gpt/
    nap.py       đọc và giải nén trọng số
    mo_hinh.py   GPT.chay(ids, cache)
    viet.py      chọn token, vòng sinh chữ
    main.py      dòng lệnh
  tests/
```

Tải hai file model vào thư mục `mo-hinh`: [kieu.json](https://trongngdinh-cpu.github.io/tang-duoi/mo-hinh/kieu.json) (500 KB) và [mau.json](https://trongngdinh-cpu.github.io/tang-duoi/mo-hinh/mau.json) (logits mẫu).

:::file pyproject.toml

## Chặng 1: đọc trọng số

`kieu.json` có `bang` (chuỗi các ký tự, vị trí là mã token), `D` = 96, `dau` = 4, `lop` = 3, `T` = 96, và `w`: tên → `{"co": cỡ, "s": hệ số từng hàng, "b": base64 của int8}`. Trọng số thật là `int8 · s` theo hàng. Vector thì coi như một hàng.

- [ ] In tên và cỡ của mọi trọng số, rồi vẽ lại sơ đồ model chỉ từ danh sách đó
- [ ] Đếm tham số, và tính xem 32 bit thì file nặng bao nhiêu

## Chặng 2: một lượt

`GPT(d)` có `ma_hoa`, `giai_ma`, và `chay(ids)` trả về logits `(số token, cỡ từ điển)`. Kiến trúc là pre-norm:

```
x = tu[ids] + vt[0..n]
mỗi lớp:  x = x + ra(attention(n1(x)))
          x = x + xuong(relu(len(n2(x))))
logits = n(x) @ tu.T
```

- `qkv.weight` cho ra q, k, v nối nhau. Trọng số lưu kiểu PyTorch `(ra, vào)` nên nhân với bản chuyển vị.
- LayerNorm chia cho căn của phương sai cộng `1e-5`, phương sai chia cho `n`.

:::file tests/test_mo_hinh.py

- [ ] `test_khop_voi_pytorch` qua. Sai thì so từng tầng: embedding, sau norm đầu tiên, sau attention
- [ ] Commit chặng 2

## Chặng 3: KV cache

`chay(ids, cache)`: `cache` là list rỗng lúc đầu, mỗi lớp giữ `(k, v)`, được nối thêm tại chỗ. Đưa 20 token một lần hay từng token một thì logits phải như nhau. Quá `T` thì `ValueError`.

Bẫy: embedding vị trí của token mới bắt đầu từ mấy? Mặt nạ của nhiều token mới cùng lúc trông thế nào?

- [ ] Mọi test trong `test_mo_hinh.py` qua
- [ ] Đo tốc độ có và không có cache ở độ dài 10, 50, 96
- [ ] Commit chặng 3

## Chặng 4: viết

`chon(logits, nhiet, top_k, top_p, rng)` và `viet(m, dau, dai, ...)` là generator phát từng ký tự. Đầy cửa sổ thì giữ nửa sau rồi chạy lại.

:::file tests/test_viet.py

- [ ] Mọi test trong `test_viet.py` qua
- [ ] `python -m chay_gpt.main "trăm năm"` viết ra thơ
- [ ] README có đoạn thơ ở ba mức nhiệt độ, bảng tốc độ, và giới hạn
- [ ] Đẩy lên GitHub

## Tự đánh giá

- [ ] KV cache của model này nặng bao nhiêu byte khi đầy? Của một model 32 lớp, 4096 chiều, 8000 token thì sao?
- [ ] Vì sao lượt đầu (đọc câu mồi) nhanh hơn nhiều so với viết từng token, tính trên mỗi token?
- [ ] Nhân thẳng bằng int8 thay vì đổi ra float32 trước thì được lợi gì?
- [ ] Muốn chạy GPT-2 thật thì phải sửa những chỗ nào?

## Làm thêm

Tải GPT-2 small từ Hugging Face và cho chương trình của bạn chạy nó. Khác ở: GELU, có bias, tokenizer BPE. Bạn đã viết BPE ở đầu phase.
