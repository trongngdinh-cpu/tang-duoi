class MotNong:
    def fit(self, ds):
        self.cot = sorted({x for x in ds if x is not None})  #: Danh sách cột được chốt từ tập train.
        return self

    def transform(self, ds):
        return [[int(x == c) for c in self.cot] for x in ds]  #: Loại chưa từng gặp thì mọi cột đều bằng 0. Số cột không đổi nên mô hình không bị lỗi.
