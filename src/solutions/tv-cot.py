from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
def tao(cot_so, cot_chu):
    return ColumnTransformer([  #: Mỗi nhánh nhận đúng các cột của nó, cuối cùng ghép ngang lại thành một bảng.
        ("so", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), cot_so),  #: Điền trước, chuẩn hóa sau. Trung vị được nhớ từ train, dữ liệu mới bị trống cũng điền bằng đúng số đó.
        ("chu", OneHotEncoder(handle_unknown="ignore"), cot_chu),  #: Không có `ignore` thì một thành phố lạ làm sập cả dịch vụ.
    ])
