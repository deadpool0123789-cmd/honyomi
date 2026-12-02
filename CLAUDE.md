# 本読み (Honyomi) – Hướng dẫn làm slide cho buổi đọc sách của lab

> **BẮT BUỘC:** Đọc toàn bộ file này trước mỗi lần làm việc trong repo.
> Sau mỗi lần có thay đổi (quy trình, format, sách mới, buổi đọc mới...), **thêm note vào mục "Nhật ký thay đổi" ở cuối file**.

## 1. Mục đích

Repo này dùng để chuẩn bị slide trình bày và thảo luận cho buổi đọc sách (輪読 / 本読み) của lab.
- Người trình bày: người Việt, trình bày cho thầy và các bạn người Nhật.
- Slide: **tiếng Nhật**.
- Sách: có thể là tiếng Anh hoặc tiếng Nhật.

## 2. Cấu trúc thư mục

```
honyomi/
├── CLAUDE.md                 # File này – quy tắc + nhật ký thay đổi
├── books/                    # File sách (PDF...) đang/đã đọc
├── templates/                # File pptx mẫu (format slide zemi của người dùng)
├── scripts/                  # Script dựng slide (python-pptx) + furigana.py
└── sessions/
    └── YYYY-MM-DD_<sách>_pXX-YY/   # Mỗi buổi đọc một thư mục
        ├── slides.pptx       # Slide tiếng Nhật
        ├── summary.md        # Tóm tắt nội dung (tiếng Việt, kèm thuật ngữ gốc)
        └── qa.md             # Câu hỏi dự kiến + trả lời (Nhật + dịch Việt)
```

## 3. Quy trình mỗi lần làm

1. **Đọc CLAUDE.md này** (kể cả nhật ký thay đổi).
2. Khi người dùng đẩy sách mới lên: **chỉ commit/push file vào `books/`, KHÔNG đọc cả quyển**. Sau đó **hỏi người dùng muốn làm slide từ trang bao nhiêu đến trang bao nhiêu**.
3. Chỉ đọc **các trang được yêu cầu**. Nếu cần thêm ngữ cảnh:
   - xem các trang lân cận (trước/sau),
   - dựa vào mục lục / đề mục để tìm phần liên quan trong sách.
   - Lưu ý: số trang in trên sách có thể lệch với số trang của file PDF → xác nhận offset trước khi đọc.
4. **Nguồn thông tin:** ưu tiên tài liệu của quyển sách đang đọc. Chỉ dùng skill research (deep-research...) khi thực sự cần bổ sung (khái niệm nền, ví dụ, số liệu mới), và ghi rõ nguồn ngoài sách.
5. Tạo 3 sản phẩm trong `sessions/<thư mục buổi>/`:
   - `slides.pptx`
   - `summary.md`
   - `qa.md`
6. Commit + push lên branch làm việc, rồi **thêm note vào "Nhật ký thay đổi"**.

## 4. Quy tắc slide

- Ngôn ngữ: **tiếng Nhật** (thuật ngữ chuyên môn có thể kèm tiếng Anh trong ngoặc khi sách là tiếng Anh).
- Format theo slide zemi của người dùng. Tài liệu gốc: `templates/SLIDE_GUIDE_zemi_ronbun.md` (mục 2 "Theme và định dạng"). Phần nội dung về sEMG trong file đó **không** áp dụng cho repo này.
- **Template pptx:** luôn mở `templates/研究紹介_v1_original.pptm` làm nền (16:9, 12 slide nội dung 研究紹介 cũ). Khi dựng: **xóa hết 12 slide cũ** (hoặc chỉ giữ slide 表紙 rồi sửa chữ), slide mới dùng layout **"Blank"** (giữ nền màu kem và đường viền trái). Không tạo theme mới, không sửa file template gốc, lưu ra file mới trong `sessions/`.
- **Khổ:** 16:9 (13.333 × 7.5 in). Lưu dạng `.pptm` khi có template, còn không thì `.pptx`.
- **Font:** `MS Mincho` cho cả chữ Latin và chữ Nhật (đặt cả `latin` và `ea`).
- **Cỡ chữ:** tiêu đề 26 pt đậm; chữ thường 24 pt; bảng khoảng 23 pt (bảng dày thì tối thiểu 20 pt); nhãn hình, chú thích 14–18 pt; tài liệu tham khảo 18 pt; số trang 10 pt. Nếu không vừa thì **tách slide** hoặc chuyển bớt sang notes, **không thu nhỏ chữ** dưới các mức này.
- **Màu:** chữ `#2C3932`; be `#ECE7DA` (hàng tiêu đề bảng); be nhạt `#F4F1E8` (hàng nhấn); xám `#5E635F` (chú thích, số trang); ô liu `#8A835B`; xám xanh `#D7D9CF` (lưới); cam đỏ `#E15C3D` **chỉ** dùng cho chấm/vạch nhỏ trong hình. Nhấn mạnh bằng **chữ đậm**, không đổi màu chữ.
- **Bố cục:** tiêu đề ở x=0.85, y≈0.42 in, rộng 11.9 in, căn trái, không có kicker hay gạch chân; vùng nội dung từ x 0.85 → 12.75 in, y 1.3 → 6.9 in; số trang ở góc dưới bên trái; gạch đầu dòng dùng "・", giãn dòng 1.05–1.2.
- **Tuyệt đối không** dùng animation/transition, bóng đổ, gradient, icon trang trí, chữ meta ("placeholder", "AI生成"...).
- Hình lấy từ sách (thường có nhãn tiếng Anh) → nếu cần thì vẽ lại với nhãn tiếng Nhật, ghi nguồn `(出典: 書名 p.xx)`; mọi ảnh đều có alt text.
- Tiêu đề slide nên là **câu kết luận** khi có thể, chứ không chỉ ghi chủ đề.
- Cấu trúc gợi ý: 表紙 → 本日の範囲/目次 → nội dung theo từng mục của sách → まとめ → 議論したい点/疑問点.
- Ghi số trang sách tương ứng trên slide (vd: `(p.45)`) để dễ đối chiếu khi thảo luận.
- **Speaker notes:** có cho mọi slide, văn です・ます, có furigana dạng `漢字（かな）`; viết xong chạy skill `geonwoo-jeong:japanese-humanizer` (chỉ sửa văn phong).
- **Quy trình dựng:** dùng skill `slide-maker` / `pptx`, dựng bằng script python-pptx (để làm lại được), render ra ảnh rồi tự kiểm tra từng slide (chữ tràn, chồng, cỡ chữ).
- **Trung thành với sách:** không bịa số liệu; chỗ nào tự suy luận hoặc lấy từ nguồn ngoài thì ghi rõ.

## 5. Quy tắc `summary.md` (tóm tắt)

Viết bằng tiếng Việt (giữ thuật ngữ gốc Nhật/Anh), gồm:
- **Ý chính** của phạm vi trang được đọc.
- **Điểm cần lưu ý** (định nghĩa quan trọng, công thức, ví dụ, chỗ dễ bị hỏi).
- **Điều chưa hiểu / còn mơ hồ** (để hỏi thầy hoặc tự tìm hiểu thêm).
- Thuật ngữ quan trọng: 日本語 / English / Tiếng Việt.

## 6. Quy tắc `qa.md` (câu hỏi dự kiến)

- Dựa vào nội dung, đưa ra các câu hỏi mà **thầy và các bạn có thể hỏi**, kèm **câu trả lời đề xuất**.
- Mỗi câu: **tiếng Nhật** + **bản dịch tiếng Việt** ngay bên dưới.
- Format mẫu:

```markdown
### Q1. <câu hỏi tiếng Nhật>
> 🇻🇳 <dịch tiếng Việt>

**A.** <câu trả lời tiếng Nhật>
> 🇻🇳 <dịch tiếng Việt>

(Nguồn: p.xx)
```

- Nên có các loại: câu hỏi xác nhận định nghĩa, câu hỏi "tại sao", câu hỏi ứng dụng/liên hệ với nghiên cứu của lab, câu hỏi phản biện.

## 7. Thông tin sách đang đọc

| Sách | File | Ngôn ngữ | Ghi chú |
|------|------|----------|---------|
| A Brief History of Artificial Intelligence | `books/A_Brief_History_of_Artificial_Intelligence.pdf` | English | 228 trang PDF. Ebook không in số trang; người dùng đếm theo **số trang PDF** (p.35 = đầu Ch.2). Tác giả M. Wooldridge, Flatiron 2021 (© 2020). Chú thích (Notes) ở cuối sách: notes Ch.2 bắt đầu ở PDF p.201 |

## 8. Nhật ký thay đổi

- **2026-12-02**: Khởi tạo repo. Tạo `CLAUDE.md` với quy trình, cấu trúc thư mục (`books/`, `templates/`, `sessions/`). Chờ người dùng đẩy file sách và file pptx mẫu zemi.
- **2026-12-02**: Thêm sách *A Brief History of Artificial Intelligence* (EN, 228 trang PDF) vào `books/`. Chưa đọc nội dung, chờ người dùng chỉ định phạm vi trang.
- **2026-12-02**: Thêm `templates/SLIDE_GUIDE_zemi_ronbun.md` (hướng dẫn slide zemi của người dùng) và chuyển phần format (font MS Mincho, cỡ chữ, màu, bố cục, notes có furigana, không animation) vào mục 4. Chưa có file `研究紹介_v1_original.pptm` (nằm ở repo `ronbun`, session này không truy cập được) → cần người dùng upload vào `templates/`.
- **2026-12-02**: Người dùng upload template → lưu ở `templates/研究紹介_v1_original.pptm` (16:9, 12 slide, 50 layout, có layout "Blank"). Cập nhật mục 4: dựng slide từ template này, xóa slide cũ, dùng layout Blank.
- **2026-12-02**: Buổi 1, Ch.2 "The Golden Age" pp.35–39 → `sessions/2026-12_BriefHistoryAI_p35-39/` (slides 15 trang, summary.md, qa.md). Thêm `scripts/build_p35-39.py` (dựng từ template, xoá 11 slide cũ, giữ bìa) và `scripts/furigana.py` (pykakasi + bảng FIX sửa đọc sai, cần `pip install pykakasi`). Bài học: renderer LibreOffice trong container không có MS Mincho nên chỉ kiểm tra tràn chữ gần đúng; pykakasi hay đọc sai 人（にん/ひと）, 止, 生, その後 → thêm vào FIX. Ngày buổi đọc chưa rõ → tên thư mục dùng `2026-12`.
