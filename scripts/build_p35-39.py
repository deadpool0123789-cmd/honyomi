"""輪読スライド: A Brief History of Artificial Intelligence 第2章 pp.35–39
使い方: python3 scripts/build_p35-39.py  (リポジトリ直下で実行)
"""
import copy
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

sys.path.insert(0, str(Path(__file__).parent))
from furigana import furigana  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "研究紹介_v1_original.pptm"
OUT = ROOT / "sessions" / "2026-12_BriefHistoryAI_p35-39" / "輪読_BriefHistoryAI_ch2_p35-39.pptm"

FONT = "MS Mincho"
C_TEXT = RGBColor(0x2C, 0x39, 0x32)
C_BEIGE = RGBColor(0xEC, 0xE7, 0xDA)
C_BEIGE2 = RGBColor(0xF4, 0xF1, 0xE8)
C_GRAY = RGBColor(0x5E, 0x63, 0x5F)
C_OLIVE = RGBColor(0x8A, 0x83, 0x5B)
C_GRID = RGBColor(0xD7, 0xD9, 0xCF)
C_MARK = RGBColor(0xE1, 0x5C, 0x3D)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation(str(TEMPLATE))
BLANK = next(l for l in prs.slide_layouts if l.name == "Blank")


# ---------------------------------------------------------------- helpers
def set_font(run, size, bold=False, color=C_TEXT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = FONT
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:latin"):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {})
            rPr.append(el)
        el.set("typeface", FONT)


def add_text(slide, x, y, w, h, paras, size=24, bold=False, color=C_TEXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.1, space_after=4):
    """paras: list of str or list of (text, bold) segments."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, Inches(0.04))
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.line_spacing = spacing
        para.space_after = Pt(space_after)
        segs = [(p, bold)] if isinstance(p, str) else p
        for text, b in segs:
            r = para.add_run()
            r.text = text
            set_font(r, size, b, color)
    return tb


def bullets(slide, items, x=0.85, y=1.35, w=11.9, h=5.5, size=24):
    """items: str は「・」付き, 先頭が '　' の str は字下げ行。(text,bold) リストも可。"""
    paras = []
    for it in items:
        if isinstance(it, str):
            paras.append(it if it.startswith(("　", "（", "→")) else "・" + it)
        else:
            paras.append(it if it[0][0].startswith("　") else [("・", False)] + it)
    return add_text(slide, x, y, w, h, paras, size=size, space_after=6)


def box(slide, x, y, w, h, fill=WHITE, line=C_TEXT, text=None, size=22, bold=False,
        shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.shadow.inherit = False
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1.25)
    if text is not None:
        tf = s.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        for m in ("margin_left", "margin_right"):
            setattr(tf, m, Inches(0.06))
        lines = text.split("\n")
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            p.line_spacing = 1.0
            r = p.add_run()
            r.text = ln
            set_font(r, size, bold)
    return s


def line(slide, x1, y1, x2, y2, color=C_TEXT, width=1.5, arrow=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(width)
    if arrow:
        ln = c.line._get_or_add_ln()
        tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
        ln.append(tail)
    return c


def table(slide, x, y, w, rows, col_w, size=22, row_h=0.6, highlight=()):
    nr, nc = len(rows), len(rows[0])
    gt = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
    tbl = gt.table
    # テーマのスタイル（縞模様など）を無効化
    tblPr = tbl._tbl.tblPr
    for attr in ("bandRow", "firstRow"):
        tblPr.set(attr, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        sid.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # No Style, Table Grid
    for j, cw in enumerate(col_w):
        tbl.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        tbl.rows[i].height = Inches(row_h)
        for j, val in enumerate(row):
            cell = tbl.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_BEIGE if i == 0 else (C_BEIGE2 if i in highlight else WHITE)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = cell.margin_right = Inches(0.1)
            tf = cell.text_frame
            tf.word_wrap = True
            for k, ln in enumerate(val.split("\n")):
                p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                r = p.add_run()
                r.text = ln
                set_font(r, size, bold=(i == 0))
            # 罫線
            tcPr = cell._tc.get_or_add_tcPr()
            for edge in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = tcPr.makeelement(qn(edge), {"w": "12700"})
                sf = ln.makeelement(qn("a:solidFill"), {})
                clr = sf.makeelement(qn("a:srgbClr"), {"val": "2C3932"})
                sf.append(clr)
                ln.append(sf)
                tcPr.append(ln)
    return gt


page_no = [1]


def new_slide(title, notes, src=None):
    s = prs.slides.add_slide(BLANK)
    page_no[0] += 1
    add_text(s, 0.85, 0.42, 11.9, 0.7, [title], size=26, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, 0.0, 7.1, 0.6, 0.3, [str(page_no[0])], size=10, color=C_GRAY, align=PP_ALIGN.CENTER)
    if src:
        add_text(s, 6.75, 6.95, 6.0, 0.35, [src], size=14, color=C_GRAY, align=PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text = furigana(notes)
    return s


def delete_slide(index):
    sldIdLst = prs.slides._sldIdLst
    sldId = sldIdLst[index]
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)


SRC = "出典：Wooldridge (2021)"

# ---------------------------------------------------------------- 1 表紙（テンプレートの表紙を流用）
cover = prs.slides[0]
for sh in cover.shapes:
    if not sh.has_text_frame:
        continue
    if sh.name == "Title 1":
        tf = sh.text_frame
        tf.text = "輪読資料"
        set_font(tf.paragraphs[0].runs[0], 28, True)
    elif sh.name == "TextBox 6":
        tf = sh.text_frame
        tf.clear()
        lines = [("A Brief History of", 26, True), ("Artificial Intelligence", 26, True),
                 ("第2章 The Golden Age", 24, False), ("pp.35–39", 24, False),
                 ("M. Wooldridge (2021)", 18, False)]
        for i, (t, sz, b) in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = t
            set_font(r, sz, b)
cover.notes_slide.notes_text_frame.text = furigana(
    "それでは、輪読を始めます。今日は、ウルドリッジの『A Brief History of Artificial Intelligence』の"
    "第2章「The Golden Age」の冒頭、35ページから39ページまでを担当します。よろしくお願いします。")

# テンプレートの残りのスライド（2〜12）を削除
for _ in range(len(prs.slides) - 1):
    delete_slide(1)

# ---------------------------------------------------------------- 2 本日の範囲
s = new_slide("本日の範囲：第2章の導入から「分割統治」まで", (
    "まず、今日の範囲を確認します。"
    "第2章は、1956年から1974年ごろまでの、AIの最初のブームを扱う章です。"
    "今日はそのうち、章の導入部分、ダートマスの夏の学校を扱う「THE FIRST SUMMER OF AI」、"
    "そして研究戦略としての「DIVIDE AND CONQUER」、つまり分割統治の前半までを紹介します。"
    "SHRDLUや探索、計算複雑性といった章の後半の話題は、次回以降の範囲になります。"))
table(s, 0.85, 1.45, 11.9, [
    ["節", "内容", "ページ"],
    ["（章の導入）", "黄金時代とは何か、その終わり", "pp.35–36"],
    ["THE FIRST SUMMER OF AI", "マッカーシー、LISP、ダートマス", "pp.36–38"],
    ["DIVIDE AND CONQUER", "能力ごとの研究戦略（知覚・機械学習）", "pp.38–39"],
    ["（次回以降）", "能力の続き、SHRDLU、探索、計算複雑性", "p.40〜"],
], col_w=[4.3, 5.9, 1.7], size=20, row_h=0.75, highlight=(1, 2, 3))
add_text(s, 0.85, 5.6, 11.9, 1.0, [
    "・本書は英語。用語は「日本語（English）」の形で示す",
], size=24)

# ---------------------------------------------------------------- 3 黄金時代とは
s = new_slide("黄金時代：AIが最初のブームを迎えた約20年", (
    "1950年のチューリングの論文は、AIにとって最初の本格的な科学的貢献でしたが、当時はまだ孤立した仕事でした。"
    "AIという分野も、名前も、研究者の集まりもなく、あったのはチューリングテストのような概念的な議論だけでした。"
    "ところが10年後の1950年代の終わりには、名前を持つ新しい分野が生まれ、初歩的なシステムも発表されるようになります。"
    "そこから約20年、1956年から1974年ごろまでを、著者は「AIの黄金時代」と呼んでいます。"
    "まだ失望を経験しておらず、何でもできそうに思えた時代です。"
    "SHRDLU、STRIPS、SHAKEYといった、短い大文字の名前のシステムが作られました。"
    "これは当時のファイル名の制約のためだと言われています。"), src=SRC + " p.35")
bullets(s, [
    [("1950年 チューリングの論文：", False), ("最初の本格的な貢献", True), ("、ただし孤立", False)],
    "　分野も名前も研究者集団もなく、AIシステムもなかった",
    "1950年代末：名前を持つ新しい分野が確立、初歩的なシステムが登場",
    [("1956〜1974年：最初のブーム＝", False), ("AIの黄金時代（golden age of AI）", True)],
    "　楽観・成長・見かけ上の進歩、まだ失望を知らない時代",
    "代表的なシステム：SHRDLU、STRIPS、SHAKEY",
    "　短い大文字の名前は当時のファイル名の制約のためとされる",
])

# ---------------------------------------------------------------- 4 計算機と停滞
s = new_slide("限られた計算機で工夫を重ねたが、1970年代半ばに停滞", (
    "当時の計算機は、今から見ると想像できないほど性能が低く、遅く、使いにくいものでした。"
    "AI研究者は夜に作業していたそうです。昼間は、より重要とされる業務に計算機が使われていたからです。"
    "限られた計算機でプログラムを動かすために、さまざまな工夫が生まれ、その多くが後に標準的な技術になりました。"
    "注1では、その例として、マッカーシーが考案したタイムシェアリングが挙げられています。"
    "しかし1970年代半ばになると、AIは初期の簡単な実験を超えられず、進展が止まります。"
    "資金提供者や研究者コミュニティから、AIは期待ばかりでどこにも向かっていないと見なされ、"
    "分野そのものが消えかけました。"
    "この章では、この時期の主なシステムに加えて、探索と計算複雑性という2つの話題が扱われます。"),
    src=SRC + " pp.35–36, 注1")
bullets(s, [
    "当時の計算機：性能が低く、遅く、非常に使いにくい",
    "研究者は夜に作業：日中は「より重要な」業務に計算機を使用",
    "動かすための工夫が、後に標準技術となった",
    "　例：タイムシェアリング（time-sharing、注1）",
    [("1970年代半ば：", False), ("進展が停滞", True)],
    "　資金提供者と研究者コミュニティの信頼を失い、分野が消えかける",
    [("この章の主題：主なシステム、", False), ("探索", True), ("、", False), ("計算複雑性", True)],
    "　（search / computational complexity）",
], h=5.4)

# ---------------------------------------------------------------- 5 年表
s = new_slide("年表：チューリングの論文から黄金時代の終わりまで", (
    "ここで、今日の範囲に出てくる出来事を年表にまとめます。"
    "1950年にチューリングの論文、1955年にマッカーシーが夏の学校の資金を申請し、"
    "1956年の夏にダートマスで夏の学校が開かれました。ここが黄金時代の始まりとされています。"
    "1971年には、後の節で紹介されるSHRDLUが作られ、1970年代半ばに停滞と反動が始まります。"
    "なお、1950年という年は第1章、SHRDLUの年は41ページの記述によります。"),
    src=SRC + " 第1章, pp.35–41")
X0, X1, Y = 1.3, 12.3, 3.9
yr = lambda v: X0 + (v - 1948) / (1978 - 1948) * (X1 - X0)  # noqa: E731
box(s, yr(1956), Y - 0.14, yr(1974) - yr(1956), 0.28, fill=C_BEIGE, line=None)
add_text(s, yr(1956) + 0.9, Y + 0.25, yr(1974) - yr(1956) - 1.8, 0.5, ["黄金時代（1956〜1974年ごろ）"],
         size=20, bold=True, align=PP_ALIGN.CENTER)
line(s, X0, Y, X1, Y, color=C_TEXT, width=1.5, arrow=True)
events = [
    (1950, "1950", "チューリングの論文\n（第1章）", "up"),
    (1955, "1955", "マッカーシーが\n資金を申請", "down"),
    (1956, "1956", "ダートマス\n夏の学校", "up"),
    (1971, "1971", "SHRDLU\n（p.41）", "up"),
    (1975, "1970年代半ば", "停滞・反動", "down"),
]
for v, label, desc, pos in events:
    x = yr(v)
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x - 0.09), Inches(Y - 0.09), Inches(0.18), Inches(0.18))
    dot.fill.solid()
    dot.fill.fore_color.rgb = C_MARK
    dot.line.fill.background()
    dot.shadow.inherit = False
    if pos == "up":
        line(s, x, Y - 0.35, x, Y - 0.95, color=C_GRAY, width=1)
        add_text(s, x - 1.3, Y - 2.35, 2.6, 1.4, [[(label, True)], desc], size=18,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.BOTTOM, spacing=1.0, space_after=0)
    else:
        line(s, x, Y + 0.35, x, Y + 0.95, color=C_GRAY, width=1)
        add_text(s, x - 1.3, Y + 0.98, 2.6, 1.4, [[(label, True)], desc], size=18,
                 align=PP_ALIGN.CENTER, spacing=1.0, space_after=0)

# ---------------------------------------------------------------- 6 マッカーシーとLISP
s = new_slide("マッカーシーとLISP：約70年後も使われている言語", (
    "黄金時代の出発点は、1956年の夏、若いアメリカの研究者ジョン・マッカーシーがこの分野に名前を付けたことです。"
    "マッカーシーは1950年代から60年代にかけて、今では当たり前になっている計算機の概念を数多く考案しました。"
    "その代表がLISPというプログラミング言語で、数十年にわたってAI研究者の標準的な言語でした。"
    "LISPではプログラムがすべて括弧の入れ子で書かれるため、"
    "Lots of Irrelevant Silly Parentheses、つまり「無関係でばかげた括弧だらけ」の略だという冗談があります。"
    "注2によると、本当はList Processorの略で、記号のリストを扱う記号計算のための言語です。"
    "1950年代半ばに作られた言語が、約70年後の今も教えられ、使われていて、著者自身も毎日使っているとのことです。"),
    src=SRC + " pp.36–37, 注2")
bullets(s, [
    "ジョン・マッカーシー（John McCarthy）",
    "　1950〜60年代に、今では当然の計算機の概念を多数考案",
    [("LISP：1950年代半ばに考案、長くAI研究の", False), ("標準言語", True)],
    "正式には List Processor（注2）",
    "　記号のリストを扱う「記号計算」のための言語",
    "約70年後の現在も教育・利用されている（著者も毎日使用）",
], h=3.9)
box(s, 1.6, 5.35, 10.4, 1.25, fill=C_BEIGE2, line=None,
    text="(all (programs (look (like this))))\n→ “Lots of Irrelevant Silly Parentheses” という冗談", size=22)

# ---------------------------------------------------------------- 7 ダートマス
s = new_slide("ダートマス夏の学校：「人工知能」という名前が生まれた", (
    "1955年、マッカーシーはロックフェラー研究所に、ダートマス大学で夏の学校を開くための資金を申請しました。"
    "夏の学校は、同じ関心を持つ研究者を世界中から集めて、しばらく一緒に研究する場です。"
    "授業のない夏に開かれることが多い、学術の伝統的な行事です。"
    "この申請書で、マッカーシーはイベントに名前を付ける必要があり、artificial intelligence、人工知能という名前を選びました。"
    "申請書には「注意深く選ばれた科学者たちがひと夏一緒に取り組めば、大きな進歩が可能だと考える」と書かれていました。"
    "著者は、これを後のAIでおなじみになる、非現実的に高い期待の始まりだと見ています。"
    "実際、夏の学校が終わっても実質的な進展はありませんでした。"
    "しかし名前は定着し、ここから新しい学問分野が生まれました。"
    "なお、本書では資金の申請先を「ロックフェラー研究所」と書いていますが、"
    "一般にはロックフェラー財団とされることが多いようです。この点はまだ確認できていません。"),
    src=SRC + " p.37, 注3")
bullets(s, [
    "1955年：ロックフェラー研究所（Rockefeller Institute）に申請",
    "　ダートマス大学で夏の学校（summer school）を開くため",
    [("申請時に付けた名前：", False), ("artificial intelligence（人工知能）", True)],
    "期待は非現実的に高かった（注3の提案書より）：",
    "　「注意深く選ばれた科学者たちがひと夏共に取り組めば、",
    "　　大きな進歩が可能だと考える」",
    [("結果：", False), ("実質的な進展はなし", True), ("。しかし名前は定着", False)],
    "　→ 新しい学問分野の誕生",
])

# ---------------------------------------------------------------- 8 名前の問題
s = new_slide("「人工知能」という名前は誤解を招きやすい", (
    "著者によると、マッカーシーが選んだこの名前を後悔する人は多いそうです。"
    "まず、artificialという語は「偽物」や「代用品」とも読めます。偽物の知能が欲しい人はいません。"
    "また、intelligenceという語は、知性、つまり頭を使う知的な作業が中心だという印象を与えます。"
    "しかし第1章で見たように、AIが60年以上取り組んできた重要で難しい問題の多くは、"
    "人間にとっては知的な作業ではありません。"
    "このずれが、AIを学び始めた人をたびたび混乱させてきたと著者は述べています。"
    "それでも、この名前は今も使われていて、ダートマスの参加者とその弟子たちから現在まで、研究の流れは途切れずに続いています。"),
    src=SRC + " pp.37–38")
table(s, 0.85, 1.45, 11.9, [
    ["語", "与える印象", "実際"],
    ["artificial", "「偽物」「代用品（ersatz）」\n→ 偽物の知能？", "人工的に作られた知能のこと"],
    ["intelligence", "知性（intellect）が鍵", "難しい課題の多くは\n人には「知的」な作業でない"],
], col_w=[2.3, 5.2, 4.4], size=22, row_h=1.05)
bullets(s, [
    "初学者が繰り返し混乱する原因に（第1章も参照）",
    [("それでも名前は残り、", False), ("研究の系譜は現在まで途切れず続く", True)],
], y=5.0, h=1.8)

# ---------------------------------------------------------------- 9 4人
s = new_slide("ダートマス後：4人の参加者がその後のAI研究を主導", (
    "ダートマスの夏の学校のあとは、興奮と成長の時期で、しばらくは急速に進歩しているように見えました。"
    "参加者のうち4人が、その後の数十年のAI研究を主導します。"
    "マッカーシーはスタンフォード大学にAI研究所を作り、マービン・ミンスキーはMITにAI研究所を作りました。"
    "アレン・ニューウェルと、その博士課程の指導教員だったハーバート・サイモンは、カーネギーメロン大学に移りました。"
    "著者の世代のAI研究者にとって、この4人とその弟子たちのシステムは象徴的な存在だそうです。"
    "一方で、黄金時代の研究者は進歩の速さについて、無謀で大げさな予測をしていました。"
    "その結果、1970年代半ばには良い時代が終わり、激しい反動が起こります。"
    "このブームと不況の繰り返しは、その後も何度も起こることになります。"),
    src=SRC + " p.38")
table(s, 0.85, 1.4, 11.9, [
    ["人物", "その後"],
    ["ジョン・マッカーシー", "スタンフォード大学にAI研究所を設立"],
    ["マービン・ミンスキー", "MITにAI研究所を設立"],
    ["アレン・ニューウェル\nハーバート・サイモン（指導教員）", "カーネギーメロン大学（CMU）へ"],
], col_w=[5.2, 6.7], size=22, row_h=0.72)
bullets(s, [
    [("一方、進歩の速さについて", False), ("無謀で大げさな予測", True)],
    "1970年代半ば：激しい反動",
    [("　→ ", False), ("ブームと不況（boom-and-bust）", True), ("の繰り返しの始まり", False)],
], y=4.85, h=1.9)

# ---------------------------------------------------------------- 10 分割統治
s = new_slide("分割統治：汎用AIを個々の「能力」に分けて研究する", (
    "汎用AIは、大きくてとらえどころのない目標なので、正面から取り組むのは困難です。"
    "そこで黄金時代に採られた戦略が、分割統治です。"
    "汎用的な知能システムを最初から丸ごと作るのではなく、汎用AIに必要そうな個々の能力を洗い出し、"
    "その能力を示すシステムを1つずつ作るという方法です。"
    "その裏には、個々の能力ができれば、後でそれらを組み合わせるのは簡単だろう、という暗黙の仮定がありました。"
    "この考え方が、AI研究の標準的な方法論として定着しました。"
    "著者が挙げている能力は、知覚、機械学習、問題解決と計画、推論、自然言語理解の5つです。"
    "今日の範囲では、このうち知覚と機械学習までを扱い、残りの3つは40ページ以降の次回範囲です。"),
    src=SRC + " pp.38–41")
add_text(s, 0.85, 1.3, 11.9, 1.5, [
    [("・", False), ("暗黙の仮定：", True), ("個々の能力ができれば、後で組み合わせるのは簡単", False)],
    "・この考え方が AI研究の標準的な方法論として定着",
], size=24, space_after=6)
gx, gy, gw, gh = 4.95, 5.6, 3.7, 0.95
box(s, gx, gy, gw, gh, fill=C_BEIGE, text="汎用AI（general AI）", size=22, bold=True)
caps = [("知覚\n(perception)", True), ("機械学習\n(machine learning)", True),
        ("問題解決・計画\n(p.40)", False), ("推論\n(p.40)", False), ("自然言語理解\n(pp.40–41)", False)]
cw, ch, cy = 2.25, 1.05, 3.1
gap = (11.9 - 5 * cw) / 4
for i, (t, now) in enumerate(caps):
    cx = 0.85 + i * (cw + gap)
    box(s, cx, cy, cw, ch, fill=C_BEIGE2 if now else WHITE, line=C_TEXT if now else C_GRAY,
        text=t, size=18, bold=now)
    line(s, cx + cw / 2, cy + ch, gx + gw / 2, gy, color=C_GRAY, width=1.25, arrow=True)
add_text(s, 0.85, 2.6, 5.0, 0.45, ["本日の範囲：知覚・機械学習（網掛け）"], size=16, color=C_GRAY)

# ---------------------------------------------------------------- 11 知覚
s = new_slide("知覚：センサーを作るより「解釈」の方がはるかに難しい", (
    "最初の能力は知覚です。著者によると、これは最も手ごわいものの1つでした。"
    "知的に行動する機械は、まず周りの環境についての情報を得る必要があります。"
    "人間は視覚、聴覚、触覚、嗅覚、味覚の五感で世界を知覚します。"
    "そこで研究の1つの流れは、五感に相当するセンサーを作ることでした。"
    "今のロボットは、レーダーや赤外線、超音波の距離計、レーザーレーダーなど、さまざまなセンサーを使っています。"
    "しかし、センサーを作ることは問題の一部にすぎません。"
    "どんなに高性能なカメラでも、やっていることは画像を格子に分け、各マスに色と明るさの数値を割り当てることだけです。"
    "つまり、ロボットが受け取るのは長い数値の列です。"
    "2つ目の課題は、この生の数値を解釈して、何を見ているのかを理解することです。"
    "こちらの方が、センサーを作ることよりもはるかに難しいことが分かりました。"),
    src=SRC + " p.39")
bullets(s, [
    "知的に行動するには、環境の情報が必要",
    "課題① センサーを作る：五感に相当するもの",
    "　例：レーダー、赤外線・超音波距離計、レーザーレーダー",
    "課題② 得られた生の数値を解釈する",
    "　→ ②の方がはるかに難しいと判明",
], h=3.4)
fy, fh = 5.05, 1.35
box(s, 0.85, fy, 2.8, fh, text="カメラ\n（センサー）", size=20)
line(s, 3.7, fy + fh / 2, 4.45, fy + fh / 2, arrow=True)
# 数値の格子
vals = [[12, 80, 81, 15], [77, 203, 198, 70], [79, 190, 201, 74], [10, 72, 69, 13]]
tx, ty, cs = 4.55, fy - 0.15, 0.42
for r_, row in enumerate(vals):
    for c_, v in enumerate(row):
        box(s, tx + c_ * cs, ty + r_ * cs, cs, cs, fill=WHITE, line=C_GRAY, text=str(v), size=11)
add_text(s, 6.3, fy + 0.2, 1.9, 1.0, ["格子状の\n数値の列"], size=18, anchor=MSO_ANCHOR.MIDDLE,
         align=PP_ALIGN.CENTER, spacing=1.0)
line(s, 8.3, fy + fh / 2, 9.05, fy + fh / 2, arrow=True)
box(s, 9.15, fy, 3.6, fh, fill=C_BEIGE2, text="何が写っている？\n（解釈＝難しい）", size=20, bold=True)

# ---------------------------------------------------------------- 12 機械学習
s = new_slide("機械学習：人間の学習とは違い、データから学んで予測する", (
    "もう1つの重要な能力は、経験から学ぶ能力で、これが機械学習という研究分野につながりました。"
    "著者は、機械学習という名前も、人工知能と同じく不適切な名前かもしれないと述べています。"
    "機械が何もないところから自力でどんどん賢くなっていくように聞こえるからです。"
    "しかし実際の機械学習は人間の学習とは違い、データから学習し、データについて予測を行うことです。"
    "例えば、この10年の大きな成功例に、写真に写った顔を認識するプログラムがあります。"
    "このようなプログラムは、写っている人の名前が付いた写真を大量に与えて学習させます。"
    "目標は、学習後に画像だけを見せたとき、写っている人の名前を正しく答えられるようになることです。"),
    src=SRC + " pp.39–40")
bullets(s, [
    "経験から学ぶ能力 → 機械学習（machine learning）",
    "この名前も誤解を招きやすい",
    "　機械が自力でどんどん賢くなるように聞こえる",
    [("実際は：", False), ("データから学習し、データについて予測する", True)],
    "　人間の学習とは異なる",
], h=3.0)
table(s, 0.85, 4.45, 11.9, [
    ["例：顔認識（この10年の大きな成功例）", ""],
    ["学習", "人物名のラベルが付いた画像を大量に与える"],
    ["目標", "画像だけを見せて、正しい名前を答える"],
], col_w=[2.0, 9.9], size=22, row_h=0.68)
# ヘッダー行を結合
s.shapes[-1].table.cell(0, 0).merge(s.shapes[-1].table.cell(0, 1))

# ---------------------------------------------------------------- 13 まとめ
s = new_slide("まとめ", (
    "まとめです。"
    "1956年から1974年ごろまでの黄金時代は、楽観と成長に満ちた、AIの最初のブームでした。"
    "1956年のダートマスの夏の学校で人工知能という名前が生まれましたが、この名前は誤解を招きやすい面もあります。"
    "研究者たちの楽観的すぎる予測は、1970年代半ばの停滞と反動につながり、"
    "これがその後も繰り返されるブームと不況のサイクルの始まりになりました。"
    "研究の進め方としては、汎用AIを個々の能力に分けて研究する分割統治が標準となり、"
    "今日はそのうち知覚と機械学習を見ました。"))
bullets(s, [
    [("1956〜1974年の", False), ("黄金時代", True), ("：楽観と成長に満ちた最初のブーム", False)],
    [("1956年 ダートマス夏の学校で「", False), ("人工知能", True), ("」という名前が誕生", False)],
    "　ただし名前は誤解を招きやすい面がある",
    [("楽観的すぎる予測 → 1970年代半ばの停滞・反動（", False), ("boom-and-bust", True), ("）", False)],
    [("研究戦略は", False), ("分割統治", True), ("：能力ごとに研究し、後で統合する", False)],
    "　知覚：センサーより「解釈」が難しい",
    "　機械学習：データから学び予測する（人間の学習とは別物）",
])

# ---------------------------------------------------------------- 14 議論
s = new_slide("議論したい点", (
    "最後に、議論したい点を3つ挙げます。"
    "1つ目は、分割統治の「後で組み合わせれば汎用AIになる」という仮定は妥当だったのか、という点です。"
    "現在の大規模言語モデルは、能力ごとに分けずに1つのモデルで多くの課題をこなしているように見えます。"
    "これは分割統治とは違う方向なのか、ご意見をいただければと思います。"
    "2つ目は、人工知能や機械学習という名前が、社会の期待や誤解にどのように影響してきたか、という点です。"
    "3つ目は、黄金時代の大げさな予測と、現在のAIブームとの共通点と違いです。"
    "著者も序章で、今のブームについて慎重であるべきだと述べています。"
    "以上で発表を終わります。ありがとうございました。"))
bullets(s, [
    "分割統治の「後で組み合わせれば汎用AI」という仮定は妥当か",
    "　大規模言語モデル（1つのモデルで多くの課題を扱う）とはどう違うか",
    "名前（人工知能・機械学習）は社会の期待や誤解にどう影響したか",
    "黄金時代の「大げさな予測」と現在のAIブーム：共通点と違いは？",
    "　著者も序章で「今のAIには謙虚さが必要」と指摘",
])

# ---------------------------------------------------------------- 15 参考文献
s = new_slide("参考文献", (
    "参考文献です。主な資料は本書で、ダートマスの提案書とSHRDLUの文献は本書の注に挙げられているものです。"))
add_text(s, 0.85, 1.4, 11.9, 5.0, [
    "[1] M. Wooldridge, A Brief History of Artificial Intelligence: What It Is, Where We Are, "
    "and Where We Are Going, Flatiron Books, 2021 (First U.S. edition, ebook).",
    "[2] J. McCarthy et al., “A Proposal for the Dartmouth Summer Research Project on Artificial "
    "Intelligence, 1955,” AI Magazine, vol. 27, no. 4, pp. 12–14, 2006.（[1] 第2章 注3より）",
    "[3] T. Winograd, Understanding Natural Language, Academic Press, 1972.（[1] 第2章 注4より）",
], size=18, space_after=14)

prs.save(str(OUT))
print("saved", OUT)
