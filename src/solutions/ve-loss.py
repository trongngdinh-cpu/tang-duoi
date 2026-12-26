import matplotlib.pyplot as plt

def ve_loss(ax, hoc, kiem_tra):
    vong = range(1, len(hoc) + 1)  #: Trục ngang phải tự đưa vào. Bỏ qua thì Matplotlib đếm từ 0, lệch mất một vòng.
    tot = kiem_tra.index(min(kiem_tra)) + 1  #: `index` trả về vị trí **đầu tiên**, nên bằng nhau thì tự lấy vòng sớm. Cộng 1 vì vòng đếm từ 1.
    ax.plot(vong, hoc, label="học")  #: Vẽ vào `ax` được truyền vào, không dùng `plt.plot`. Nhờ vậy người gọi muốn đặt hình ở khung nào cũng được.
    ax.plot(vong, kiem_tra, label="kiểm tra")
    ax.axvline(tot, linestyle="--", color="gray", label=f"tốt nhất: vòng {tot}")
    ax.set(xlabel="vòng", ylabel="loss")
    ax.legend()  #: Gọi sau cùng, vì nó chỉ gom những `label` đã có trên khung.
    return tot
