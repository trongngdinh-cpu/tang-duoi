/** Chương sách đọc kèm từng bài, hiện ở bước 10. Mỗi dòng: mã sách trong src/content/sach | đọc phần nào | các bài */
export const CHUONG = `
python-crash-course | Chương 2, biến và kiểu dữ liệu đơn giản | bien so-va-chu
python-crash-course | Chương 5, câu lệnh if | dieu-kien
python-crash-course | Chương 4, đi qua cả danh sách. Chương 7, vòng while | vong-lap
python-crash-course | Chương 3 và 4, danh sách | list-tuple
python-crash-course | Chương 6, dictionary | dict-set
python-crash-course | Chương 8, hàm | ham-dau-tien ham-scope
python-crash-course | Chương 10, file và exception | exception file-json
python-crash-course | Chương 9, class | class-object ke-thua
python-crash-course | Chương 11, viết test | debug-test
fluent-python | Chương 2, list comprehension và các kiểu dãy | comprehension-lambda
fluent-python | Chương 17, iterator và generator | iterator-generator
fluent-python | Chương 9, decorator và closure | decorator
fluent-python | Chương 18, with và context manager | context-manager
fluent-python | Chương 8, type hint trong hàm | type-hints
fluent-python | Chương 21, lập trình bất đồng bộ | asyncio
csapp | Chương 11, lập trình mạng | mang-http
algorithm-design-manual | Chương 3, cấu trúc dữ liệu | stack queue linked-list
algorithm-design-manual | Chương 4, sắp xếp và heap | heap intervals
grokking-algorithms | Chương 2, selection sort | sap-xep-co-ban
grokking-algorithms | Chương 7 và 8, cây và cây cân bằng | cay bst
algorithm-design-manual | Chương 7, duyệt đồ thị | dfs topo-sort
algorithm-design-manual | Chương 8, đồ thị có trọng số, phần union-find | union-find
algorithm-design-manual | Chương 9, tìm kiếm tổ hợp | backtracking
grokking-algorithms | Chương 11, quy hoạch động | dp-2d
mml | Mục 2.1 và 2.4, vector và không gian vector | vector
mml | Mục 3.1 tới 3.4, norm, tích vô hướng, độ dài và góc | dot-product
mml | Mục 2.2, ma trận | ma-tran
mml | Mục 2.7, ánh xạ tuyến tính | bien-doi
mml | Mục 2.5 và 2.6, độc lập tuyến tính, cơ sở và hạng | khong-gian-hang
mml | Mục 4.2, trị riêng và vector riêng. Chương 10, PCA | tri-rieng giam-chieu
mml | Mục 5.1, đạo hàm hàm một biến | dao-ham
mml | Mục 5.2, đạo hàm riêng và gradient | gradient
mml | Mục 5.6, backpropagation và đạo hàm tự động | chain-rule autograd
mml | Mục 7.1, tối ưu bằng gradient descent | gradient-descent toi-uu
mml | Mục 6.1 tới 6.3, xác suất, quy tắc cộng, nhân và Bayes | xac-suat
mml | Mục 6.4 và 6.5, kỳ vọng, phương sai và phân phối Gauss | phan-phoi
mml | Mục 8.3, ước lượng tham số | ham-loss
islp | Mục 5.2, bootstrap | lay-mau thong-ke-danh-gia
islp | Chương 13, kiểm định nhiều giả thuyết | kiem-dinh
homl | Chương 1, toàn cảnh machine learning | ml-la-gi
homl | Chương 2, một project từ đầu tới cuối | pandas-du-lieu chia-tap feature-engineering
islp | Chương 3, hồi quy tuyến tính | linear-regression do-hoi-quy
islp | Mục 4.3, logistic regression | logistic-regression
homl | Chương 3, phân loại và các thước đo | do-phan-lop
islp | Mục 2.2, bias và variance | bias-variance
islp | Mục 5.1, cross-validation | cross-validation
islp | Mục 2.2.3, phần K-nearest neighbors | knn
islp | Mục 4.4, phần naive Bayes | naive-bayes
islp | Mục 8.1, cây quyết định | decision-tree
islp | Mục 8.2, bagging, random forest và boosting | random-forest gradient-boosting
islp | Chương 9, support vector machine | svm
islp | Mục 12.4, phân cụm | k-means
designing-ml-systems | Chương 6, phát triển mô hình và đánh giá offline | thuc-nghiem
udl | Chương 3, mạng nông | perceptron
udl | Chương 4, mạng sâu | mlp-forward
udl | Chương 7, gradient và khởi tạo | backprop-mlp khoi-tao-chuan-hoa
d2l | Mục về tensor và autograd, chương Preliminaries | pytorch-co-ban
udl | Chương 6, tối ưu. Chương 8, đo kết quả | training-loop
udl | Chương 9, regularization | dropout
hands-on-llm | Chương 2, token và embedding | embedding xu-ly-van-ban word-embedding
udl | Chương 10, mạng tích chập | cnn
udl | Chương 11, residual network | residual
d2l | Hai chương về mạng hồi quy, từ RNN tới LSTM | rnn
d2l | Chương Computational Performance | train-nhanh
llm-from-scratch | Chương 2, làm việc với văn bản | bpe
llm-from-scratch | Chương 3, attention | self-attention multi-head
udl | Chương 12, transformer | vi-tri transformer
llm-from-scratch | Chương 4, viết một model kiểu GPT | mini-gpt
llm-from-scratch | Chương 5, huấn luyện trên văn bản không nhãn | pretrain
ai-engineering | Chương 2, phần sampling | sampling
hands-on-llm | Chương 3, bên trong LLM | kv-cache
llm-from-scratch | Chương 7, fine-tune để làm theo lời dặn | instruct
llm-from-scratch | Phụ lục E, LoRA | lora
ai-engineering | Chương 7, fine-tune, phần bộ nhớ và lượng tử hóa | luong-tu-hoa
hands-on-llm | Chương 12, fine-tune mô hình sinh văn bản, phần preference tuning | rlhf-dpo
ai-engineering | Chương 2, hiểu foundation model | gioi-han-llm dau-ra-json
ai-engineering | Chương 1, xây ứng dụng trên foundation model | goi-llm
ai-engineering | Chương 5, prompt engineering | prompt quan-ly-context
ai-engineering | Chương 5, phần phòng thủ cho prompt | guardrails red-team
ai-engineering | Chương 9, tối ưu inference | chi-phi-do-tre streaming
ai-engineering | Chương 10, kiến trúc của một ứng dụng AI | quan-sat framework
hands-on-llm | Chương 8, semantic search và RAG | tim-kiem-ngu-nghia vector-db rag-dau-tien rerank
ai-engineering | Chương 6, phần agent | tool-calling agent-la-gi cong-cu-cho-agent lap-ke-hoach phan-tinh danh-gia-agent
ddia | Chương về sự cố của hệ phân tán | loi-thu-lai
ai-engineering | Chương 6, phần RAG | chunking hybrid viet-lai-cau-hoi
hands-on-llm | Chương 10, tạo mô hình embedding | chon-embedding
ai-engineering | Chương 3 và 4, đánh giá | danh-gia-rag bo-vang llm-giam-khao hoi-quy-prompt
designing-ml-systems | Chương 8, dữ liệu thay đổi và giám sát | giam-sat
designing-ml-systems | Chương 7, triển khai model | fastapi
ddia | Chương về transaction | postgres
ddia | Chương về stream processing, phần message broker | hang-doi
designing-ml-systems | Chương 9, thử nghiệm trên hệ thống thật | ci-cd len-production
ddia | Chương về replication và sharding | mo-rong
ddia | Chương mở đầu, phần đo độ trễ và độ tin cậy | do-luong
designing-ml-systems | Chương 10, hạ tầng và công cụ | cloud
`.trim().split('\n').map((x) => { const [sach, phan, bai] = x.split(' | '); return { sach, phan, bai: bai.split(' ') }; });
