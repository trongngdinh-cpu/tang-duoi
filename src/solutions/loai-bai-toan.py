def loai(y):
    if y is None:  #: Không có nhãn thì không có gì để so, chỉ có thể tìm nhóm hoặc quy luật.
        return "unsupervised"
    if all(isinstance(v, (str, bool)) for v in y):
        return "classification"
    if all(float(v).is_integer() for v in y) and len(set(y)) <= 10:  #: Ít giá trị nguyên khác nhau thì thường là nhãn được đánh số. Đây chỉ là đoán theo kinh nghiệm, người làm vẫn phải nhìn ý nghĩa của cột.
        return "classification"
    return "regression"
