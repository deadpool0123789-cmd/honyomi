# Tóm tắt: *A Brief History of Artificial Intelligence*, Chương 2 "The Golden Age", tr.35–39

- Sách: M. Wooldridge, Flatiron Books, 2021 (First U.S. edition, © 2020). Bản UK có tên khác: *The Road to Conscious Machines*.
- Số trang: trang PDF trùng với số trang m nói (p.35 = trang mở đầu Chương 2). Bản ebook không in số trang.
- Phạm vi: phần mở đầu chương → mục **THE FIRST SUMMER OF AI** → nửa đầu mục **DIVIDE AND CONQUER** (đến phần machine learning, kéo sang đầu p.40).
- Slide: `輪読_BriefHistoryAI_ch2_p35-39.pptm` (15 slide). Script dựng lại: `scripts/build_p35-39.py`.

## 1. Ý chính

1. **Thời kỳ hoàng kim (golden age of AI), khoảng 1956–1974** (p.35)
   - Bài báo của Turing (1950) là đóng góp khoa học đầu tiên nhưng đứng riêng lẻ: chưa có tên ngành, chưa có cộng đồng nghiên cứu, chưa có hệ thống AI nào.
   - Đến cuối những năm 1950 thì đã thành một ngành có tên và có những hệ thống sơ khai.
   - Đây là cơn bùng nổ (boom) đầu tiên của AI: lạc quan, phát triển nhanh, chưa gặp thất vọng nào.
   - Các hệ thống tiêu biểu là SHRDLU, STRIPS, SHAKEY. Tên ngắn, viết hoa, được cho là do giới hạn tên file thời đó.
2. **Điều kiện máy tính và sự đình trệ** (pp.35–36)
   - Máy tính chậm, yếu, khó dùng. Nhà nghiên cứu phải làm việc ban đêm vì ban ngày máy dành cho việc "quan trọng hơn".
   - Văn hoá "hacker" ra đời từ đây. Nhiều mẹo lập trình về sau thành kỹ thuật chuẩn, ví dụ time-sharing của McCarthy (chú thích 1).
   - Giữa những năm 1970, AI không vượt được các thí nghiệm đơn giản ban đầu. Nhà tài trợ và cộng đồng khoa học mất niềm tin, ngành suýt bị "dập tắt".
   - Chủ đề cả chương: các hệ thống chính, kỹ thuật **search** và lý thuyết **computational complexity** (giải thích vì sao nhiều bài toán AI về bản chất là khó).
3. **John McCarthy và LISP** (pp.36–37)
   - LISP được phát minh giữa những năm 1950 và là ngôn ngữ chuẩn của giới AI trong nhiều thập kỷ. Gần 70 năm sau vẫn còn được dạy và dùng (tác giả dùng hằng ngày).
   - Câu đùa: "Lots of Irrelevant Silly Parentheses". Tên thật là List Processor, ngôn ngữ cho tính toán ký hiệu (chú thích 2).
4. **Trường hè Dartmouth và cái tên "artificial intelligence"** (pp.37–38)
   - Năm 1955, McCarthy xin tài trợ (sách ghi là "Rockefeller Institute") để tổ chức trường hè ở Dartmouth College.
   - Ông chọn tên *artificial intelligence* cho sự kiện, với kỳ vọng quá cao: "a significant advance can be made … if a carefully selected group of scientists work on it together for a summer" (chú thích 3).
   - Kết quả: không có tiến triển thực sự, nhưng **cái tên được giữ lại**, và ngành học mới ra đời.
   - **Vấn đề của cái tên:** *artificial* có thể hiểu là "đồ giả" (fake, ersatz). *Intelligence* khiến người ta nghĩ trí tuệ (intellect) là then chốt, trong khi nhiều bài toán khó của AI lại là việc con người làm mà không cần "trí tuệ" (liên hệ chương 1).
5. **Sau Dartmouth: 4 nhân vật chủ chốt** (p.38)
   - McCarthy lập phòng AI ở Stanford, Minsky lập phòng AI ở MIT, còn Newell cùng thầy hướng dẫn là Herb Simon thì sang CMU.
   - Thời này có nhiều dự đoán "liều lĩnh, phóng đại" về tốc độ tiến bộ. Giữa những năm 1970 phản ứng ngược dữ dội bắt đầu, mở ra chu kỳ **boom-and-bust** lặp lại về sau.
6. **Chiến lược chia để trị (divide and conquer)** (pp.38–39)
   - General AI là mục tiêu quá lớn và mơ hồ, nên người ta chia nó thành từng **năng lực (capabilities)** và xây hệ thống thể hiện từng năng lực một.
   - **Giả định ngầm:** làm được từng năng lực thì sau này ghép lại sẽ dễ. Giả định này trở thành phương pháp luận chuẩn của nghiên cứu AI.
   - Các năng lực được liệt kê: perception, machine learning, problem solving & planning, reasoning, natural language understanding. Ba năng lực sau nằm ở pp.40–41, ngoài phạm vi lần này.
7. **Perception** (p.39)
   - Thử thách thứ nhất là làm cảm biến (radar, máy đo khoảng cách hồng ngoại hay siêu âm, laser radar...).
   - Thử thách thứ hai là **diễn giải** dữ liệu thô. Camera xét cho cùng chỉ cho ra một lưới số (màu, độ sáng).
   - Hoá ra thử thách thứ hai khó hơn nhiều so với việc chế tạo cảm biến.
8. **Machine learning** (pp.39–40)
   - Cái tên này cũng dễ gây hiểu lầm, nghe như máy tự trở nên thông minh dần.
   - Thực chất là học từ dữ liệu và đưa ra dự đoán, khác với cách con người học.
   - Ví dụ là nhận diện khuôn mặt: cho nhiều ảnh có gắn nhãn tên người, mục tiêu là đưa ảnh vào thì trả ra đúng tên.

## 2. Điểm cần lưu ý (dễ bị hỏi)

- **Mốc thời gian:** 1950 Turing (chương 1, tạp chí *Mind*), 1955 nộp đề xuất, 1956 trường hè Dartmouth, 1956–1974 golden age, 1971 SHRDLU (p.41), giữa thập niên 1970 đình trệ.
- Sách gọi Dartmouth là "summer school". Tên chính thức trong tài liệu được trích là *Dartmouth Summer Research Project on Artificial Intelligence* (chú thích 3).
- Giai đoạn này AI chủ yếu là **symbolic AI**, tức AI ký hiệu (cuối chương 1, p.34: thịnh nhất đầu những năm 1980, sẽ nói ở chương 3). LISP phù hợp với hướng này.
- **"Divide and conquer"** là ý quan trọng nhất về phương pháp. Rất có thể thầy sẽ hỏi so sánh với deep learning hay LLM ngày nay.
- **Perception:** điểm khó không nằm ở phần cứng (cảm biến) mà ở phần **diễn giải**. Có thể liên hệ nghiên cứu sEMG của m: đo được tín hiệu chưa đủ, nhận dạng cử động mới là phần khó.
- Tác giả dùng giọng hoài nghi đối với các dự đoán lạc quan (phần Introduction có câu "AI needs a very large injection of humility").

## 3. Thuật ngữ

| 日本語 | English | Tiếng Việt |
|---|---|---|
| 黄金時代 | golden age | thời kỳ hoàng kim |
| 探索 | search | tìm kiếm (thuật toán tìm kiếm) |
| 計算複雑性 | computational complexity | độ phức tạp tính toán |
| 夏の学校 | summer school | trường hè |
| 記号計算 | symbolic computation | tính toán ký hiệu |
| タイムシェアリング | time-sharing | chia sẻ thời gian (dùng chung máy) |
| ブームと不況 | boom-and-bust | chu kỳ bùng nổ rồi sụp đổ |
| 分割統治 | divide and conquer | chia để trị |
| 汎用AI | general AI | AI tổng quát |
| 知覚 | perception | tri giác |
| 機械学習 | machine learning | học máy |
| 問題解決・計画 | problem solving / planning | giải quyết vấn đề / lập kế hoạch |
| 推論 | reasoning | suy luận |
| 自然言語理解 | natural language understanding | hiểu ngôn ngữ tự nhiên |

## 4. Điều chưa rõ / cần kiểm tra

Các điểm dưới đây là **hiểu biết chung của mình, chưa xác minh bằng nguồn**. Mình chưa đưa lên slide dưới dạng khẳng định, chỉ nhắc nhẹ trong notes slide 7.

1. **"Rockefeller Institute" hay "Rockefeller Foundation"?** Sách ghi Institute, nhưng thường người ta nói Dartmouth được **Rockefeller Foundation** tài trợ. Nếu bị hỏi, nên trả lời "sách ghi vậy, mình chưa đối chiếu với đề xuất gốc".
2. **Năm ra đời LISP:** sách ghi "mid-1950s", nhưng thường được nói là khoảng 1958 (bài báo 1960). Đây là cách diễn đạt của sách nên giữ nguyên.
3. **Newell và Simon "went to CMU":** theo hiểu biết chung, Simon đã ở Carnegie Tech từ trước, và trường chỉ đổi tên thành CMU năm 1967. Có thể chỉ là cách viết đơn giản hoá.
4. **"Initial tentative systems" cuối thập niên 1950** là hệ thống nào? Phạm vi đọc không nêu tên (có thể là Logic Theorist, nhưng chưa kiểm tra trong sách).
5. Chú thích 3 là bản đề xuất Dartmouth in lại trên *AI Magazine* 27(4), 2006. Câu trích trên slide 7 là **bản dịch tiếng Nhật của mình** từ câu tiếng Anh trong sách.
