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
- Format: **đơn giản, giống file pptx zemi của người dùng** (mẫu đặt ở `templates/`). Nếu chưa có mẫu → hỏi người dùng hoặc dùng layout trắng, đơn giản.
- **Ít transition/animation** (mặc định không dùng).
- Cấu trúc gợi ý: タイトル → 概要/目次 → nội dung theo từng mục của sách → まとめ → 議論したい点/疑問点.
- Ghi số trang sách tương ứng trên slide (vd: `(p.45)`) để dễ đối chiếu khi thảo luận.
- Ít chữ, ưu tiên gạch đầu dòng, hình/bảng từ sách khi cần (ghi nguồn).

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
| A Brief History of Artificial Intelligence | `books/A_Brief_History_of_Artificial_Intelligence.pdf` | English | 228 trang PDF (chưa xác nhận offset số trang) |

## 8. Nhật ký thay đổi

- **2026-12-02**: Khởi tạo repo. Tạo `CLAUDE.md` với quy trình, cấu trúc thư mục (`books/`, `templates/`, `sessions/`). Chờ người dùng đẩy file sách và file pptx mẫu zemi.
- **2026-12-02**: Thêm sách *A Brief History of Artificial Intelligence* (EN, 228 trang PDF) vào `books/`. Chưa đọc nội dung, chờ người dùng chỉ định phạm vi trang.
