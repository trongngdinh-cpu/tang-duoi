# Bài tập PyTorch, làm trên máy

Trình duyệt không chạy được PyTorch, nên sáu bài này làm trên máy của bạn hoặc trên Colab. Không cần GPU, cả bộ test chạy trong khoảng một phút.

Mỗi bài đi sau bài học đã cho bạn tự viết đúng thứ đó bằng NumPy. Ở đây bạn viết lại theo cách người ta làm khi đi làm.

| Bài | File | Học trước |
|---|---|---|
| 1. Lớp tuyến tính và một bước train | `bt01_module.py` | PyTorch cơ bản |
| 2. Vòng lặp train có early stopping | `bt02_train.py` | Vòng lặp train |
| 3. Mạng CNN nhỏ | `bt03_cnn.py` | CNN |
| 4. Dataset, đệm câu và mặt nạ | `bt04_du_lieu.py` | Embedding |
| 5. Khối Transformer nhân quả | `bt05_transformer.py` | Transformer |
| 6. LoRA cho nn.Linear | `bt06_lora.py` | LoRA |

## Cách làm

```bash
git clone https://github.com/trongngdinh-cpu/tang-duoi
cd tang-duoi/bai-tap-pytorch
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install torch pytest numpy
pytest tests/test_bt01.py -q       # đỏ hết là đúng, vì bạn chưa viết gì
```

Mở `bt01_module.py`, thay từng chỗ `raise NotImplementedError`, chạy lại test tới khi xanh. Test in ra chỗ sai bằng tiếng Việt.

Lời giải ở thư mục `loi_giai/`. Thử thật ít nhất hai lần rồi hãy mở. Muốn chắc bộ test đúng thì chạy `LOI_GIAI=1 pytest -q`: nó chấm lời giải thay vì bài của bạn.
