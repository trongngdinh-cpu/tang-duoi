from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
def nen(X, giu=0.95):
    m = make_pipeline(StandardScaler(), PCA(n_components=giu))  #: Số từ 0 tới 1 nghĩa là "giữ bấy nhiêu phần phương sai", PCA tự chọn số chiều. Phải chuẩn hóa trước, nếu không cột có đơn vị lớn sẽ nuốt hết.
    Z = m.fit_transform(X)
    return Z, Z.shape[1], m.inverse_transform  #: Pipeline đi ngược cả hai bước: từ chiều nén về bảng chuẩn hóa, rồi về đơn vị gốc.
