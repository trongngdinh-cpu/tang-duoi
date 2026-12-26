/**
 * Từ điển thuật ngữ. Mỗi dòng: tên hiện ra | cách viết khác, cách nhau bằng dấu phẩy | nghĩa trong một hai câu | bài dạy kỹ
 * Trang /tu-dien/ liệt kê tất cả. Trong bài học, từ nào CHƯA được dạy thì lần đầu xuất hiện ở mỗi bước có gạch chân, bấm vào là thấy nghĩa.
 */
const DONG = `
source code | mã nguồn | Chữ bạn gõ trong file, ví dụ file .py. Bản thân nó không tự chạy được, phải có chương trình khác đọc và làm theo. | python-chay-code
interpreter | trình thông dịch | Chương trình đọc code Python của bạn rồi làm theo từng lệnh. Khi gõ python bai.py là bạn đang gọi nó. | python-chay-code
bytecode |  | Dãy lệnh đơn giản mà Python dịch code của bạn ra trước khi chạy. Máy ảo của Python đọc nó, không phải CPU. | python-chay-code
hàm | function | Một đoạn việc được đặt tên. Đưa đồ vào, nó làm rồi đưa kết quả ra. Viết một lần, gọi nhiều lần. | ham-dau-tien
tham số | parameter | Chỗ trống trong định nghĩa hàm, chờ người gọi điền. Ở phần AI, chữ này còn chỉ các con số mà model học được. | ham-dau-tien
object |  | Một món dữ liệu nằm trong bộ nhớ: một số, một chuỗi, một list. Trong Python mọi thứ đều là object. | bien
float | số thực | Kiểu số có phần lẻ, ví dụ 0.5. Máy chỉ giữ được số chữ số có hạn nên có thể lệch một chút. | so-va-chu
string | chuỗi | Dữ liệu dạng chữ, viết trong dấu nháy. | so-va-chu
tuple |  | Giống list nhưng tạo xong thì không sửa được, viết trong ngoặc tròn. | list-tuple
dict | dictionary, từ điển Python | Kiểu dữ liệu tra cứu: đưa một chìa (key), lấy ra giá trị đi kèm, rất nhanh dù có nhiều phần tử. | dict-set
set |  | Kiểu dữ liệu giữ các phần tử không trùng nhau. Hỏi "có trong đó không" gần như tức thì. | dict-set
scope | phạm vi | Vùng mà một cái tên có hiệu lực. Tên đặt trong hàm chỉ dùng được trong hàm đó. | ham-scope
closure |  | Hàm mang theo được các tên ở nơi nó được tạo ra, kể cả khi nơi đó đã chạy xong. | ham-scope
đệ quy | recursion | Hàm tự gọi lại chính nó với bài toán nhỏ hơn, tới khi nhỏ đến mức trả lời được ngay. | de-quy
exception | ngoại lệ | Tín hiệu báo "có chuyện không làm tiếp được". Không ai bắt thì chương trình dừng và in lỗi. | exception
JSON |  | Cách ghi dữ liệu thành chữ, gồm các cặp tên và giá trị trong ngoặc nhọn. Chương trình nào cũng đọc được nên hay dùng để gửi qua mạng. | file-json
module |  | Một file .py được file khác lấy ra dùng bằng import. | module-venv
class | lớp đối tượng | Bản thiết kế để tạo ra nhiều object cùng loại, gồm dữ liệu và các hàm đi kèm. | class-object
generator |  | Hàm đưa ra từng giá trị một, khi nào cần mới tính, nên không phải giữ hết trong bộ nhớ. | iterator-generator
decorator |  | Hàm nhận một hàm và trả về hàm mới có thêm việc, ví dụ đo giờ hay ghi nhớ kết quả. Viết bằng dấu @ ở trên đầu hàm. | decorator
context manager |  | Thứ dùng với chữ with, lo việc mở và chắc chắn sẽ đóng, kể cả khi có lỗi giữa chừng. | context-manager
type hint |  | Ghi chú kiểu dữ liệu cạnh tên, như x: int. Python không kiểm lúc chạy, nhưng người đọc và công cụ thì dùng được. | type-hints
async | asyncio, bất đồng bộ | Cách viết để trong lúc chờ (chờ mạng, chờ file) thì làm việc khác, thay vì đứng yên. | asyncio
API |  | Cách một chương trình cho chương trình khác gọi nhờ việc. "Gọi API" thường nghĩa là gửi yêu cầu qua mạng tới máy của người khác rồi nhận kết quả. | http-api
HTTP |  | Quy tắc hỏi và đáp giữa máy của bạn và máy chủ web. Trình duyệt mở trang nào cũng dùng nó. | http-api
status code |  | Con số đầu câu trả lời của máy chủ: 200 là ổn, 404 là không tìm thấy, 500 là máy chủ hỏng. | http-api
commit |  | Một lần lưu lại trạng thái của project trong Git, kèm lời ghi. Có thể quay lại bất cứ commit nào. | git
bit |  | Đơn vị nhỏ nhất trong máy, chỉ có hai giá trị 0 và 1. Tám bit là một byte. | nhi-phan
Big O | O lớn | Cách nói thời gian chạy tăng nhanh cỡ nào khi dữ liệu nhiều lên. O(n) là gấp đôi dữ liệu thì lâu gấp đôi. | big-o
RAM |  | Bộ nhớ chính của máy: nhanh, nhưng tắt máy là mất. Chương trình đang chạy nằm ở đây. | bo-nho
CPU |  | Bộ phận làm các phép tính của máy. Ít nhân, mỗi nhân rất nhanh và làm được đủ loại việc. | cpu-gpu
GPU |  | Chip có hàng nghìn nhân nhỏ cùng làm một phép tính trên nhiều số. Hợp với nhân ma trận nên AI dùng nó để train và chạy model. | cpu-gpu
tiến trình | process | Một chương trình đang chạy, có vùng bộ nhớ riêng, tiến trình khác không đụng vào được. | tien-trinh
luồng | thread | Một dòng việc bên trong tiến trình. Các luồng của một tiến trình dùng chung bộ nhớ. | tien-trinh
race condition |  | Lỗi khi hai việc chạy xen kẽ và cùng sửa một thứ, kết quả tùy vào ai nhanh hơn. | dong-thoi
độ trễ | latency | Thời gian từ lúc hỏi tới lúc nhận được câu trả lời. | mang-http
idempotent |  | Việc làm một lần hay làm mười lần đều cho kết quả như nhau, nên thử lại không sợ hỏng. | he-phan-tan
SQL |  | Ngôn ngữ để hỏi và sửa dữ liệu trong các bảng của database. | sql
database | cơ sở dữ liệu | Chương trình chuyên cất dữ liệu lâu dài, tìm nhanh, và cho nhiều người cùng đọc ghi an toàn. | sql
transaction | giao dịch | Nhóm lệnh database hoặc xảy ra hết, hoặc không xảy ra cái nào. | sql-join-index
hash | hàm băm, mã băm | Phép tính biến một thứ bất kỳ thành một con số. Cùng đầu vào thì luôn ra cùng con số, nên dùng để tìm chỗ cất. | hash-table
stack | ngăn xếp | Chồng đồ: đặt lên trên, lấy cũng từ trên. Vào sau thì ra trước. | stack
queue | hàng đợi | Hàng người chờ: vào trước thì ra trước. | queue
heap |  | Cấu trúc luôn cho lấy ra phần tử nhỏ nhất (hoặc lớn nhất) rất nhanh. | heap
heuristic | hàm ước lượng | Một lời đoán nhanh thay cho việc tính thật, ví dụ đoán còn bao xa nữa tới đích. Đoán khéo thì máy bớt được nhiều việc. | a-sao
minimax |  | Cách chọn nước đi khi có đối thủ: giả sử họ luôn đánh lại hay nhất, rồi chọn nước có kết quả xấu nhất là tốt nhất. | minimax
alpha-beta | cắt tỉa alpha-beta | Cách bỏ qua những nhánh chắc chắn không ảnh hưởng tới kết quả của minimax. | minimax
quy hoạch động | dynamic programming | Chia bài toán thành các bài nhỏ hơn, ghi lại đáp án của từng bài để khỏi tính lại. | dp-1d
NumPy |  | Thư viện tính toán trên cả mảng số một lúc, nhanh hơn vòng lặp Python nhiều lần vì ruột viết bằng C. | numpy-co-ban
vector |  | Một dãy số có thứ tự, ví dụ [0.2, 1.5, 3]. Trong AI, mọi thứ (từ, ảnh, người dùng) đều được đổi thành vector. | vector
dot product | tích vô hướng | Nhân từng cặp số của hai vector rồi cộng lại. Ra số lớn khi hai vector cùng hướng. | dot-product
cosine | cosine similarity | Đo hai vector cùng hướng tới đâu, từ -1 tới 1, không quan tâm dài ngắn. | dot-product
ma trận | matrix | Bảng số có hàng và cột. Nhân một ma trận với một vector là biến vector đó thành vector khác. | ma-tran
đạo hàm | derivative | Độ dốc của hàm tại một điểm: nhích đầu vào một chút thì đầu ra đổi bao nhiêu. | dao-ham
gradient |  | Danh sách độ dốc theo từng trọng số. Nó cho biết phải chỉnh mỗi số theo hướng nào để loss giảm. | gradient
gradient descent |  | Cách train cơ bản: tính gradient, chỉnh mọi trọng số một bước nhỏ theo hướng làm loss giảm, rồi lặp lại. | gradient-descent
learning rate | tốc độ học | Độ dài của mỗi bước chỉnh trọng số. Lớn quá thì văng, nhỏ quá thì lâu. | gradient-descent
phương sai | variance | Đo dữ liệu tản ra xa trung bình tới đâu. | phan-phoi
p95 | p99, phân vị 95 | 95% số lần nhanh hơn con số này. Dùng để biết những lần tệ thì tệ cỡ nào, thứ mà trung bình che mất. | phan-phoi
p-value |  | Khả năng thấy mức chênh lớn cỡ này nếu thật ra hai bên như nhau. Nhỏ thì khó đổ cho may rủi. | kiem-dinh
loss | hàm mất mát | Con số đo model đang sai nhiều hay ít. Càng nhỏ càng tốt. Train là làm con số này giảm dần. | ham-loss
softmax |  | Phép biến một dãy điểm bất kỳ thành các xác suất cộng lại bằng 1, điểm cao thì xác suất cao. | ham-loss
cross-entropy |  | Loss hay dùng khi model phải chọn một trong nhiều đáp án. Phạt nặng khi model tự tin mà sai. | ham-loss
epoch |  | Một lượt đi qua toàn bộ dữ liệu train. Train 10 epoch là cho model xem hết dữ liệu 10 lần. | toi-uu
batch | mini-batch | Một nhóm mẫu dữ liệu xử lý cùng lúc, ví dụ 32 ảnh. Nhanh hơn làm từng mẫu một. | toi-uu
optimizer | Adam, SGD | Phần quyết định chỉnh trọng số thế nào từ gradient. SGD và Adam là hai loại hay gặp. | toi-uu
model | mô hình | Một hàm có nhiều con số chỉnh được. Đưa dữ liệu vào thì ra dự đoán. Các con số đó được tìm từ dữ liệu, không phải do người gõ vào. | ml-la-gi
train | training | Quá trình tìm ra các con số bên trong model bằng cách cho nó xem dữ liệu và sửa dần cho bớt sai. | ml-la-gi
trọng số | weights | Các con số bên trong model, được học từ dữ liệu. | ml-la-gi
inference |  | Lúc dùng model đã train xong để đưa ra dự đoán. Các con số bên trong không đổi nữa. | ml-la-gi
label | nhãn dữ liệu | Đáp án đúng đi kèm mỗi mẫu dữ liệu, để model so mà sửa. | ml-la-gi
feature | đặc trưng | Một thông tin đưa vào model, ví dụ diện tích hay số phòng khi đoán giá nhà. | ml-la-gi
dataset | bộ dữ liệu | Tập hợp các mẫu dữ liệu dùng để train hoặc để kiểm tra. | pandas-du-lieu
histogram | biểu đồ tần suất | Hình cột cho biết dữ liệu phân bố ra sao: chia khoảng giá trị thành các thùng, đếm xem mỗi thùng có bao nhiêu số. | matplotlib
overfitting | overfit, học vẹt | Model thuộc lòng dữ liệu train nên điểm trên đó rất cao, nhưng gặp dữ liệu mới thì kém. | chia-tap
data leakage | rò rỉ dữ liệu | Thông tin của đáp án hoặc của tập test lọt vào lúc train, làm điểm đẹp giả. | chia-tap
precision |  | Trong những cái model báo "có", bao nhiêu phần là đúng. | do-phan-lop
recall |  | Trong những cái thật sự "có", model tìm ra được bao nhiêu phần. | do-phan-lop
regularization |  | Cách ghìm model lại để nó bớt học thuộc, ví dụ phạt khi trọng số quá lớn. | bias-variance
baseline | mốc so sánh | Cách làm đơn giản nhất dùng để so. Model không hơn nó thì chưa có giá trị. | do-hoi-quy
mạng neural | neural network, mạng nơ-ron | Model gồm nhiều lớp phép tính đơn giản xếp chồng. Mỗi lớp nhân với trọng số rồi bẻ cong kết quả một chút. | mlp-forward
backpropagation | backprop, lan truyền ngược | Cách tính gradient cho mọi trọng số trong một lượt, đi từ loss ngược về đầu vào. | backprop-mlp
PyTorch |  | Thư viện để viết và train mạng neural. Tự tính gradient, chạy được trên GPU. | pytorch-co-ban
tensor |  | Khối số nhiều chiều: một dãy, một bảng, hoặc nhiều bảng xếp chồng. PyTorch dùng nó để giữ mọi dữ liệu và trọng số. | pytorch-co-ban
checkpoint |  | Bản lưu của model giữa chừng lúc train, để tắt máy rồi vẫn train tiếp được. | training-loop
embedding |  | Vector đại diện cho một thứ như một từ hay một câu. Thứ có nghĩa gần nhau thì vector nằm gần nhau. | embedding
token |  | Mẩu chữ nhỏ mà LLM đọc và viết, có thể là cả từ hoặc một phần của từ. Tiền và giới hạn độ dài đều tính bằng token. | bpe
tokenizer |  | Phần cắt chữ thành token và đổi mỗi token thành một con số. | bpe
attention | self-attention | Phép tính cho mỗi từ nhìn sang các từ khác trong câu và lấy thông tin từ những từ liên quan. | self-attention
Transformer |  | Kiểu mạng neural đứng sau GPT và hầu hết LLM, xây từ nhiều lớp attention xếp chồng. | transformer
LLM | mô hình ngôn ngữ lớn | Model rất lớn học từ lượng chữ khổng lồ để đoán từ tiếp theo. ChatGPT và Claude chạy trên loại model này. | pretrain
logits | logit | Điểm thô mà model cho từng lựa chọn, trước khi softmax đổi thành xác suất. | mini-gpt
temperature | nhiệt độ lấy mẫu | Núm chỉnh độ ngẫu nhiên khi LLM chọn từ. Thấp thì ổn định, cao thì đa dạng và dễ lạc. | sampling
KV cache |  | Chỗ LLM nhớ lại phần đã tính của các token trước, để mỗi token mới khỏi tính lại từ đầu. | kv-cache
fine-tune | fine-tuning | Train tiếp một model có sẵn trên dữ liệu riêng để nó làm tốt một việc cụ thể. | instruct
LoRA |  | Cách fine-tune tiết kiệm: giữ nguyên model, chỉ học thêm một phần nhỏ gắn vào. | lora
hallucination | ảo giác | Lúc LLM nói sai mà giọng vẫn chắc chắn, vì nó viết ra thứ nghe hợp lý chứ không tra sự thật. | gioi-han-llm
prompt |  | Đoạn chữ bạn đưa cho LLM: yêu cầu, ví dụ, tài liệu. Model viết tiếp dựa trên đó. | prompt
context | context window, cửa sổ ngữ cảnh | Toàn bộ chữ LLM nhìn thấy trong một lần gọi. Có giới hạn, và model không nhớ gì ngoài nó. | quan-ly-context
vector database | vector DB | Nơi cất nhiều vector và tìm ra vài cái gần câu hỏi nhất trong thời gian ngắn. | vector-db
RAG |  | Tìm vài đoạn tài liệu liên quan tới câu hỏi rồi đưa cho LLM đọc trước khi trả lời, để nó dựa vào tài liệu thay vì trí nhớ. | rag-dau-tien
prompt injection |  | Kẻ xấu giấu lời ra lệnh trong dữ liệu mà LLM đọc, khiến nó làm việc ngoài ý bạn. | guardrails
framework |  | Bộ khung code có sẵn, bạn điền phần của mình vào. Nhanh, nhưng phải theo cách của nó. | framework
agent | AI agent | Chương trình cho LLM tự chọn việc làm tiếp theo: gọi công cụ, xem kết quả, rồi quyết định bước sau, tới khi xong. | agent-la-gi
MCP |  | Chuẩn chung để cắm công cụ và dữ liệu vào ứng dụng AI, khỏi viết riêng cho từng ứng dụng. | mcp
chunk | đoạn cắt | Một đoạn nhỏ cắt ra từ tài liệu để tìm kiếm và đưa cho LLM. | chunking
BM25 |  | Cách chấm điểm tìm kiếm theo từ khóa: từ hiếm mà xuất hiện nhiều trong đoạn thì điểm cao. | hybrid
reranker | rerank | Model chấm lại vài chục kết quả tìm được cho kỹ hơn, để chọn ra vài kết quả tốt nhất. | rerank
unit test |  | Đoạn code tự kiểm một hàm nhỏ: gọi hàm với đầu vào biết trước rồi so kết quả. | debug-test
regression test | test hồi quy | Chạy lại các ca cũ sau mỗi lần sửa, để biết thứ trước chạy đúng giờ có bị hỏng theo không. | hoi-quy-prompt
Docker | container | Cách đóng gói chương trình cùng mọi thứ nó cần, để chạy giống nhau trên mọi máy. | docker
cache |  | Chỗ giữ lại kết quả đã tính để lần sau lấy ra dùng luôn. Nhanh, nhưng có thể cũ. | redis-cache
CI/CD |  | Máy tự chạy test mỗi khi có code mới, qua hết thì tự đưa lên cho người dùng. | ci-cd
endpoint |  | Một địa chỉ cụ thể của API, ví dụ /don-hang/7. Mỗi địa chỉ làm một việc. | fastapi
serverless |  | Kiểu thuê máy trả tiền theo lượt chạy, không có ai gọi thì không tốn. | cloud
`;
export interface Tu { ten: string; khac: string[]; nghia: string; bai: string; ma: string }
export const maTu = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
export const TU_DIEN: Tu[] = DONG.trim().split('\n').map((l) => { const [ten, khac, nghia, bai] = l.split(' | ').map((s) => s.trim()); return { ten, khac: khac ? khac.split(',').map((s) => s.trim()).filter(Boolean) : [], nghia, bai, ma: maTu(ten) }; });
/** Tên biến không dấu hay bị đọc nhầm */
export const TEN_BIEN: [string, string][] = [
  ['ds', 'danh sách'], ['kq', 'kết quả'], ['so', 'số (con số). Cuốn sổ thì viết là so_tay'], ['so_tay', 'sổ tay, chỗ ghi lại các việc đã xảy ra'],
  ['doan', 'đoạn (đoạn văn, đoạn thẳng). Giá trị do model đoán thì viết là du_doan'], ['du_doan', 'giá trị model dự đoán'], ['that', 'giá trị thật, để so với giá trị dự đoán'],
  ['tu', 'từ (một từ trong câu)'], ['chu', 'chữ, một đoạn văn bản'], ['cau', 'câu, hoặc câu hỏi'], ['dem', 'đếm'], ['tong', 'tổng'], ['lon', 'lớn nhất tính tới lúc này'], ['nho', 'nhỏ, hoặc bản nhớ lại'],
  ['trai, phai', 'bên trái, bên phải'], ['dau, cuoi', 'đầu, cuối'], ['hang, cot', 'hàng, cột'], ['buoc', 'bước'], ['lan', 'lần thứ mấy'], ['ten', 'tên'], ['hat', 'hạt giống của bộ sinh số ngẫu nhiên'], ['hoi, dap', 'câu hỏi, câu trả lời'],
];
