# Khung và tiêu chuẩn slide 研究紹介

> Gửi nguyên file này cho Claude ở chat khác trước khi nhờ làm slide. Mọi slide mới phải theo đúng các mục dưới đây.
> Cập nhật: 2026-12-02. Nguồn quy tắc chính thức: `CLAUDE.md` trên nhánh `main` của repo `ronbun`.


## 1. Thông tin dự án (để hiểu nội dung)

- Đề tài: 「sEMGと機械学習を用いたリアルタイムロボットハンド制御システム」: nhận dạng cử động tay từ sEMG để điều khiển tay giả.
- Người trình bày: LE HOANG HAI, 岐阜大学 知能機械コース B4, 伊藤聡先生研究室.
- Thiết bị: Polymate Mini, 8 kênh sEMG ở cẳng tay, 500 Hz. Điện cực GND và REF đặt ở **cổ tay** (theo SENIAM).
- Xử lý: cửa sổ 200 ms (100 dòng), bước 50 ms (25 dòng), chồng lấp 75%. Đặc trưng MAV, RMS, WL, ZC × 8 kênh = 32 chiều. Mô hình: RF, SVM, LDA.
- Động tác:
  - Dữ liệu tháng 10/2026: 4 động tác (グー・チョキ・パー・安静).
  - Code hiện tại: 6 động tác (安静・手開き・円柱把持・つまみ・掌屈・背屈).
- Ngôn ngữ slide: **tiếng Nhật**. Người dùng là người Việt, trao đổi bằng tiếng Việt.


## 2. Theme và định dạng (bắt buộc)

**Template gốc:** `slides/研究紹介_v1_original.pptm` (nhánh `claude/vibrant-shannon-3tqgrn`). Luôn mở file này làm nền. Slide mới dùng layout **"Blank"** của template, vì layout này giữ nền màu kem và đường viền trái. Không tạo theme mới.

**Khổ:** 16:9, 13.333 × 7.5 in. Lưu dạng **.pptm**.

**Font:** `MS Mincho` cho cả chữ Latin và chữ Nhật (đặt cả `latin` và `ea`).

**Cỡ chữ:**
| Loại | Cỡ |
|---|---|
| Tiêu đề / đề mục | **26 pt** (đậm) |
| Chữ thường | **24 pt** |
| Chữ trong bảng | tùy bảng, khoảng 23 pt; bảng dày được nhỏ hơn (20 pt) miễn đọc được |
| Nhãn hình vẽ, chú thích, số trang | 14–18 pt |
| Tài liệu tham khảo | 18 pt |

Không vừa thì **tách slide** hoặc chuyển bớt sang speaker notes. **Không thu nhỏ chữ** dưới các mức trên.

**Màu (lấy từ theme gốc):**
| Tên | Mã | Dùng cho |
|---|---|---|
| Chữ chính | `#2C3932` | mọi chữ, viền bảng/hình |
| Be | `#ECE7DA` | hàng tiêu đề bảng, khối nhấn |
| Be nhạt | `#F4F1E8` | hàng được nhấn trong bảng, khối phụ |
| Xám | `#5E635F` | chú thích, số trang |
| Ô liu | `#8A835B` | đường / cột thứ 2 trong biểu đồ |
| Xám xanh | `#D7D9CF` | đường lưới biểu đồ, khối xen kẽ |
| Cam đỏ | `#E15C3D` | **chỉ** cho chấm/vạch đánh dấu nhỏ trong hình (không dùng làm màu chữ) |

Nhấn mạnh bằng **chữ đậm**, không dùng màu chữ khác.

**Bố cục:**
- Tiêu đề: x = 0.85 in, y ≈ 0.42 in, rộng 11.9 in, chữ đậm 26 pt, căn trái. **Không** có kicker, gạch chân màu hay thanh nhấn.
- Vùng nội dung: x 0.85 → 12.75 in, y 1.3 → 6.9 in.
- Số trang: góc dưới bên trái (x = 0, y = 7.1), 10 pt, màu xám.
- Gạch đầu dòng: dùng "・" ở đầu dòng, cách đoạn nhỏ, giãn dòng khoảng 1.05–1.2.

**Bảng:** hàng tiêu đề nền be `#ECE7DA` + chữ đậm; các hàng khác nền trắng; hàng cần nhấn (ví dụ 本研究) nền `#F4F1E8`. Không đổ bóng, không tô xen kẽ màu sặc sỡ.

**Biểu đồ:** biểu đồ gốc của PowerPoint (sửa được), màu theo bảng trên, có nhãn số liệu khi cần, lưới mờ `#D7D9CF`.

**Hình:** vẽ lại hình kết quả (ví dụ ma trận nhầm lẫn) với **nhãn tiếng Nhật**. Hình có nhãn tiếng Việt/Anh không đưa thẳng lên slide tiếng Nhật. Mọi ảnh đều có alt text.

**Tuyệt đối không:**
- animation hay transition;
- khung màu nổi, bóng đổ, gradient, icon trang trí, hay bất cứ thứ gì phô trương;
- chữ chú thích kiểu meta trên slide ("placeholder", "AI生成", "編集可能なグラフ"…).


## 3. Khung cấu trúc bộ slide (~10 phút, 15–17 slide)

| # | Slide | Nội dung |
|---|---|---|
| 1 | 表紙 | Giữ slide gốc |
| 2 | 研究背景と目的 | Bối cảnh, mục tiêu, phạm vi lần này |
| 3 | 先行研究と本研究の位置づけ | Bảng: lab (金井 2023, 佐藤 2024 – CTC), Englehart & Hudgins 2003, 本研究 |
| 4 | システム全体構成 | Slide gốc có ảnh; 4 bước: 計測 → 前処理 → 識別 → 出力 |
| 5–7 | データ処理・特徴量 | 3 slide gốc (100行, công thức MAV/RMS/WL/ZC, 32要素) |
| 8 | なぜ25行ずらし・75%重ねるのか | Hình 4 cửa sổ trên trục thời gian + lý do + lưu ý rò rỉ |
| 9 | なぜ500 Hz・200 msなのか | 500 Hz (8 kênh, mất phần >250 Hz) + thanh độ dài cửa sổ (Smith 2011) |
| 10 | データと評価方法 | Số phiên, số cửa sổ từng lớp, 2 cách đánh giá, mốc đoán toàn "安静" |
| 11 | 結果① | Biểu đồ đường accuracy theo số phiên |
| 12 | 結果② | Ma trận nhầm lẫn: chia ngẫu nhiên vs theo phiên |
| 13 | 考察 | Phản biện (mục 4) |
| 14 | 計測装置の問題 | Ảnh màn hình đo, quan sát, nguyên nhân có thể, đề nghị máy mới |
| 15 | 現在の取り組みと今後 | 6 động tác, chuẩn hóa theo phiên, kế hoạch |
| 16 | まとめ | 3–4 ý |
| 17 | 参考文献 | Chỉ các nguồn đã xác minh |

Tiêu đề slide nên là **câu kết luận** khi có thể, ví dụ 「結果②：セッション単位ではほぼ偶然と同じ」, thay vì chỉ ghi chủ đề.


## 4. Quy tắc nội dung

1. **Trung thành với nguồn:** mọi số liệu, kết quả, hình phải lấy từ dữ liệu, code hoặc tài liệu người dùng đưa. Không bịa, không "làm đẹp" số. Phần nào tự suy luận thì nói rõ với người dùng.
2. **Luôn phản biện:**
   - Đánh giá theo **phiên / lượt thu**, không tin con số chia ngẫu nhiên (cửa sổ chồng 75% gây rò rỉ).
   - So với mốc **đoán toàn lớp đa số** (ví dụ "安静" = 50.8%) và **mức ngẫu nhiên** (4 lớp = 25%, 6 lớp = 16.7%).
   - Báo cáo **độ chính xác từng lớp / trung bình các lớp**, không chỉ accuracy tổng.
   - So sánh với nghiên cứu trước. Không so trực tiếp các chỉ số khác loại (ví dụ TER của CTC với accuracy).
3. **Trích dẫn:** chỉ dùng nguồn đã xác minh bằng skill tra cứu học thuật (`academic-research-skills:deep-research`, `academic-paper` citation-check). Không viết theo trí nhớ. Chỗ nào chưa xác minh thì ghi rõ cho người dùng.
4. **Câu nói về thiết bị:** nêu quan sát và nguyên nhân có thể, kèm các khả năng chưa loại trừ (dây cáp, nối đất), rồi đề nghị cách kiểm chứng. Không khẳng định quá mức.


## 5. Speaker notes

- Có notes cho **mọi slide**, văn nói lịch sự (です・ます), là lời thuyết trình đầy đủ. Slide chỉ ghi ý ngắn.
- **Có furigana** dạng `漢字（かな）` ngay sau chữ Hán; phần okurigana để ngoài ngoặc, ví dụ `失（うしな）った`, `筋電位（きんでんい）`. Nếu dùng công cụ tự động (pykakasi…) thì phải đọc lại và sửa các chỗ đọc sai: số đếm (`1つ目（め）`, `20日（はつか）`), tên riêng (`伊藤聡（さとし）`), chữ lẫn katakana.
- Viết xong thì chạy **`geonwoo-jeong:japanese-humanizer`**. Chỉ sửa văn phong, không đổi số liệu, thuật ngữ hay trích dẫn.


## 6. Quy trình làm và kiểm tra

1. **Trước khi làm:** đối chiếu yêu cầu với các skill đã cài, nói rõ dùng skill nào (`slide-maker`, `japanese-humanizer`, `deep-research`…). Brainstorm và **chốt các điểm chưa rõ với người dùng trước** khi làm nội dung lớn.
2. **Dựng slide bằng script** (python-pptx) mở từ template gốc, để làm lại được. Không sửa tay file nhị phân.
3. **Render ra ảnh và tự xem từng slide.** Kiểm tra:
   - chữ chồng nhau, chữ tràn khung, chữ dính chân trang;
   - nhãn đặt đúng chỗ của thứ nó mô tả;
   - hình không bị cắt;
   - cỡ chữ đúng mục 2.
4. **Bàn giao:**
   - gửi file .pptm kèm **README tiếng Việt** liệt kê đã thêm/sửa gì và những điểm người dùng cần kiểm tra;
   - README cũng chạy `humanizer:humanizer` làm hướng dẫn văn phong.


## 7. Lưu file và đặt tên

- Ảnh / dữ liệu người dùng gửi để làm slide → `slides/images/`.
- Mỗi bản slide là file mới, có ngày ở cuối tên: `slides/研究紹介_v<n>_YYYYMMDD.pptm`, kèm `slides/README_slides_v<n>_YYYYMMDD.md`. Không ghi đè bản cũ.
- Mặc định đẩy cả hai lên repo `ronbun`. **Ngoại lệ:** khi người dùng nói không đẩy (ví dụ dữ liệu cũ, chỉ dùng tạm) thì chỉ gửi file trong chat.
- Luận văn → `thesis/` (`卒論_YYYYMMDD.<ext>`); 予稿 → `draft/` (`予稿_YYYYMMDD.<ext>`).


## 8. Tài liệu tham khảo đã xác minh (dùng được ngay)

- K. Englehart, B. Hudgins, "A robust, real-time control scheme for multifunction myoelectric control," *IEEE Trans. Biomed. Eng.*, vol. 50, no. 7, pp. 848–854, 2003. DOI 10.1109/TBME.2003.813539.
- L. H. Smith, L. J. Hargrove, B. A. Lock, T. A. Kuiken, "Determining the optimal window length for pattern recognition-based myoelectric control: balancing the competing effects of classification error and controller delay," *IEEE Trans. Neural Syst. Rehabil. Eng.*, vol. 19, no. 2, pp. 186–192, 2011. Kết luận: cửa sổ tối ưu 150–250 ms.
- A. J. Young, L. J. Hargrove, T. A. Kuiken, "The effects of electrode size and orientation on the sensitivity of myoelectric pattern recognition systems to electrode shift," *IEEE Trans. Biomed. Eng.*, vol. 58, no. 9, pp. 2537–2544, 2011. DOI 10.1109/TBME.2011.2159216.
- H. J. Hermens, B. Freriks, C. Disselhorst-Klug, G. Rau, "Development of recommendations for SEMG sensors and sensor placement procedures," *J. Electromyogr. Kinesiol.*, vol. 10, no. 5, pp. 361–374, 2000 (SENIAM). *Lưu ý:* câu "SENIAM khuyến nghị đặt REF ở cổ tay" mới thấy qua nguồn thứ cấp, chưa đối chiếu bản gốc.
- A. Cömert, M. Honkala, J. Hyttinen, "Effect of pressure and padding on motion artifact of textile electrodes," *BioMed. Eng. OnLine*, vol. 12, art. 26, 2013. DOI 10.1186/1475-925X-12-26.
- *J. NeuroEng. Rehabil.* 2022, DOI 10.1186/s12984-022-01056-w: HD-sEMG cẳng tay 256 kênh, REF ở cổ tay (mỏm trâm quay), GND ở khuỷu. *Chưa lấy đủ tên tác giả.*
- Luận văn trong lab (có trong repo):
  - 金井陽聖, CTCを用いた手書き動作時表面筋電位からの複数桁数字推定, 岐阜大学学士学位論文, 2023.
  - 佐藤希海, CTCを利用した筆記時筋電信号からの数字推定法の検証, 岐阜大学学士学位論文, 2024.
  - E. Eliezer, 数字筆記時筋電信号の動作パターン分解, 岐阜大学学士学位論文, 2025.

**Chưa xác minh, không dùng khi chưa kiểm tra:** Hudgins 1993, Farrell & Weir 2007, Scheme & Englehart 2011, Fougner 2011, Kryger/Miller 2011 (tác giả bài ở slide gốc số 3 còn nghi vấn).
