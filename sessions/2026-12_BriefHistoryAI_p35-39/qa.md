# 想定質問と回答例 / Câu hỏi dự kiến: Chương 2, tr.35–39

> Câu trả lời dựa trên sách. Chỗ nào là suy luận hoặc hiểu biết chung (chưa kiểm chứng) thì có ghi chú【推測】.

## A. Xác nhận nội dung

### Q1. 「黄金時代」はいつからいつまでですか？なぜ「黄金」と呼ばれるのですか？
> 🇻🇳 "Thời kỳ hoàng kim" là từ khi nào đến khi nào? Vì sao gọi là "hoàng kim"?

**A.** 本書では1956年ごろから1974年ごろまでとされています。AIの最初のブームで、楽観と成長に満ちていて、まだ失望を経験していない、何でもできそうに見えた時代だったからです。
> 🇻🇳 Theo sách là khoảng 1956–1974. Đây là cơn bùng nổ đầu tiên của AI, đầy lạc quan và phát triển, chưa gặp thất bại nào, có cảm giác cái gì cũng làm được.

(出典: p.35)

### Q2. 黄金時代はなぜ終わったのですか？
> 🇻🇳 Vì sao thời kỳ hoàng kim kết thúc?

**A.** 1970年代半ばになっても、初期の簡単な実験を超える成果が出なかったからです。研究者が進歩の速さについて大げさな予測をしていたこともあり、資金提供者や研究者コミュニティから「期待ばかりでどこにも向かっていない」と見なされました。章の後半では、計算複雑性の理論によって、AIの多くの問題が本質的に難しいことが分かったという話も出てきます。
> 🇻🇳 Đến giữa thập niên 1970 vẫn không có kết quả vượt qua các thí nghiệm đơn giản ban đầu. Cộng thêm các dự đoán phóng đại của nhà nghiên cứu, nên nhà tài trợ và cộng đồng khoa học cho rằng AI "hứa nhiều mà chẳng đi tới đâu". Nửa sau chương còn nói lý thuyết độ phức tạp tính toán cho thấy nhiều bài toán AI về bản chất là khó.

(出典: pp.36, 38、計算複雑性は p.36 の予告)

### Q3. ダートマスの夏の学校では、具体的に何が達成されたのですか？
> 🇻🇳 Trường hè Dartmouth đã đạt được gì cụ thể?

**A.** 本書によれば、実質的な進展はありませんでした。ただ、「人工知能」という名前が定着し、新しい学問分野が生まれたことが最大の成果です。また、参加者のマッカーシー、ミンスキー、ニューウェル、サイモンが、その後のAI研究を主導しました。
> 🇻🇳 Theo sách thì không có tiến triển thực chất. Thành quả lớn nhất là cái tên "trí tuệ nhân tạo" được giữ lại và một ngành học mới ra đời. Ngoài ra, những người tham gia (McCarthy, Minsky, Newell, Simon) về sau dẫn dắt nghiên cứu AI.

(出典: pp.37–38)

### Q4. LISPはなぜAI研究で使われたのですか？
> 🇻🇳 Vì sao LISP được dùng trong nghiên cứu AI?

**A.** 注2によると、LISPはList Processorの略で、記号のリストを扱う「記号計算」のための言語です。当時のAIは記号を操作して推論する記号的AIが主流だったので、それに合っていたと考えられます。
> 🇻🇳 Theo chú thích 2, LISP là viết tắt của List Processor, ngôn ngữ cho "tính toán ký hiệu" xử lý danh sách các ký hiệu. AI thời đó chủ yếu là AI ký hiệu (thao tác ký hiệu để suy luận) nên LISP phù hợp.

(出典: p.37 注2、記号的AIは p.34)【推測】「合っていた」は本書の記述からの推論

### Q5. 分割統治とは何ですか？その前提は何ですか？
> 🇻🇳 Chia để trị là gì? Tiền đề của nó là gì?

**A.** 汎用AIを丸ごと作るのではなく、知覚や機械学習など、必要そうな個々の能力に分けて、それぞれを示すシステムを作る戦略です。前提は「個々の能力ができれば、後で組み合わせるのは簡単だ」という暗黙の仮定でした。
> 🇻🇳 Thay vì xây cả AI tổng quát một lần, chia thành từng năng lực cần thiết (tri giác, học máy...) rồi làm hệ thống cho từng cái. Tiền đề là giả định ngầm "làm được từng năng lực thì sau ghép lại sẽ dễ".

(出典: pp.38–39)

## B. Câu hỏi "tại sao" / đào sâu

### Q6. 知覚では、なぜセンサーを作るより解釈の方が難しいのですか？
> 🇻🇳 Trong tri giác, vì sao diễn giải lại khó hơn làm cảm biến?

**A.** カメラなどのセンサーは、結局、格子状の数値の列しか出力しないからです。その数値から「何が写っているか」を理解するには、同じ物でも見え方や明るさが変わることなどに対応する必要があり、規則として書き下すのが困難です。
> 🇻🇳 Vì cảm biến như camera rốt cuộc chỉ cho ra một dãy số dạng lưới. Để từ đó hiểu "cái gì đang hiện ra" thì phải xử lý việc cùng một vật nhưng cách nhìn, độ sáng thay đổi..., rất khó viết thành quy tắc.

(出典: p.39)【推測】「見え方や明るさが変わる」は本書にない補足

### Q7. 著者はなぜ「人工知能」という名前を問題視しているのですか？
> 🇻🇳 Vì sao tác giả cho rằng cái tên "trí tuệ nhân tạo" có vấn đề?

**A.** 2つ理由があります。1つは、artificialが「偽物」とも読めることです。もう1つは、intelligenceが知的な作業を連想させることです。実際にはAIの難しい問題の多くは、人間が知的だと意識せずに行っていることだと著者は述べています。
> 🇻🇳 Có 2 lý do. Một là *artificial* có thể hiểu là "đồ giả". Hai là *intelligence* gợi đến công việc trí óc, trong khi theo tác giả nhiều bài toán khó của AI lại là những việc con người làm mà không ý thức là "trí tuệ".

(出典: pp.37–38)

### Q8. 当時の研究者はなぜ夜に作業していたのですか？
> 🇻🇳 Vì sao nhà nghiên cứu thời đó làm việc ban đêm?

**A.** 昼間は、より重要とされる業務に計算機が使われていたため、夜でないと計算機を使えなかったからです。
> 🇻🇳 Vì ban ngày máy tính dành cho các công việc được coi là quan trọng hơn, chỉ ban đêm mới dùng được.

(出典: p.36)

## C. Liên hệ hiện tại / nghiên cứu của lab

### Q9. 現在の深層学習や大規模言語モデルは、分割統治の考え方と同じですか？
> 🇻🇳 Deep learning và LLM hiện nay có giống tư tưởng chia để trị không?

**A.** 個人的には、少し違う方向だと考えています。大規模言語モデルは、翻訳、要約、質問応答などを能力ごとに別々に作らず、1つのモデルで扱っています。ただし、画像認識や音声認識のように、能力ごとに研究が進んだ分野も多いので、分割統治が完全に否定されたわけではないと思います。この点は第2章以降の内容も踏まえて考えたいです。
> 🇻🇳 Cá nhân em nghĩ là hơi khác hướng. LLM không làm riêng từng năng lực (dịch, tóm tắt, hỏi đáp...) mà gộp trong một mô hình. Nhưng nhiều lĩnh vực như nhận dạng ảnh, nhận dạng giọng nói vẫn phát triển theo từng năng lực, nên chia để trị không hẳn bị phủ định. Em muốn suy nghĩ thêm khi đọc các chương sau.

【推測】本書の範囲外。自分の意見として述べる

### Q10. 知覚の問題は、自分の研究（sEMG）とどう関係しますか？
> 🇻🇳 Bài toán tri giác liên quan thế nào đến nghiên cứu sEMG của em?

**A.** 構造が似ていると思います。電極で筋電位を測ること自体はできても、得られるのは数値の時系列です。そこからどの動作かを識別することが難しく、私の研究でも特徴量の抽出と機械学習でこの「解釈」の部分に取り組んでいます。
> 🇻🇳 Em nghĩ cấu trúc giống nhau. Đo điện cơ bằng điện cực thì làm được, nhưng thứ thu được chỉ là chuỗi số theo thời gian. Khó là nhận ra đó là cử động gì, và nghiên cứu của em cũng đang giải quyết phần "diễn giải" đó bằng trích đặc trưng và học máy.

【推測】本書との対応づけは自分の解釈

### Q11. 黄金時代の楽観的な予測と、今のAIブームは似ていますか？
> 🇻🇳 Các dự đoán lạc quan thời hoàng kim có giống cơn sốt AI hiện nay không?

**A.** 著者は序章で、今のブームについても過去の失敗を思い出すべきで、AIには謙虚さが必要だと述べています。一方で、今は実用的な成果が実際に多く出ている点は、黄金時代とは違うと思います。
> 🇻🇳 Ở phần mở đầu, tác giả nói với cơn sốt hiện nay cũng nên nhớ lại các thất bại trong quá khứ, AI cần sự khiêm tốn. Mặt khác, em nghĩ khác biệt là hiện nay đã có nhiều kết quả thực tế.

(出典: Introduction)【推測】後半は自分の意見

## D. Phản biện / câu hỏi khó

### Q12. ダートマスの資金はロックフェラー「研究所」からですか？「財団」ではありませんか？
> 🇻🇳 Tiền tài trợ Dartmouth là từ "Viện" Rockefeller à? Không phải "Quỹ" Rockefeller sao?

**A.** 本書では「Rockefeller Institute」と書かれています。一般にはロックフェラー財団とされることが多いようですが、元の提案書とはまだ照合していません。確認して次回お伝えします。
> 🇻🇳 Sách ghi "Rockefeller Institute". Thường thì người ta nói là Quỹ Rockefeller, nhưng em chưa đối chiếu với bản đề xuất gốc. Em sẽ kiểm tra và báo lại lần sau.

(出典: p.37)【推測】「財団」は一般的な知識で、未確認

### Q13. 「分割統治」の仮定が失敗だったとすると、何が問題だったのでしょうか？
> 🇻🇳 Nếu giả định chia để trị thất bại thì vấn đề nằm ở đâu?

**A.** 今日の範囲では、著者はまだ結論を述べていません。ただ、各能力の研究自体が、例えば知覚の解釈のように予想以上に難しかったことが示されています。統合の問題については、後の章で扱われると思うので、確認したいです。
> 🇻🇳 Trong phạm vi hôm nay tác giả chưa kết luận. Nhưng đã cho thấy bản thân từng năng lực (ví dụ diễn giải trong tri giác) khó hơn dự đoán. Vấn đề ghép lại chắc sẽ được bàn ở các chương sau, em muốn xem tiếp.

(出典: pp.38–39)

### Q14. 1950年代末の「初歩的なシステム」とは何ですか？
> 🇻🇳 Các "hệ thống sơ khai" cuối thập niên 1950 là gì?

**A.** 今日の範囲では具体的な名前は出てきません。調べた上で、次回補足します。
> 🇻🇳 Trong phạm vi hôm nay không nêu tên cụ thể. Em sẽ tìm hiểu và bổ sung lần sau.

(出典: p.35)
