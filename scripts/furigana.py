"""漢字に（かな）を付けるヘルパー。pykakasi で読みを取り、送り仮名は括弧の外に出す。
自動結果は必ず目視で確認し、FIX 辞書で誤読を上書きする。"""
import re
import pykakasi

_k = pykakasi.kakasi()
KANJI = r"[一-鿿々〆ヶ]"

# 誤読・好みの読みの上書き（表記 → 振り仮名付き表記）
FIX = {
    "1つ目": "1つ目（め）",
    "2つ目": "2つ目（め）",
    "3つ目": "3つ目（め）",
    "4人": "4人（にん）",
    "5つ": "5つ",
    "何": "何（なに）",
    "今日": "今日（きょう）",
    "一方": "一方（いっぽう）",
    "初歩的": "初歩的（しょほてき）",
    "導入部分": "導入部分（どうにゅうぶぶん）",
    "止まり": "止（と）まり",
    "資金提供者": "資金提供者（しきんていきょうしゃ）",
    "後の節": "後（のち）の節（せつ）",
    "という年": "という年（とし）",
    "何度": "何度（なんど）",
    "生の数値": "生（なま）の数値（すうち）",
    "その後": "その後（ご）",
    "人は": "人（ひと）は",
    "人を": "人（ひと）を",
    "る人": "る人（ひと）",
    "い人": "い人（ひと）",
    "た人": "た人（ひと）",
    "後で": "後（あと）で",
}


def _token(orig: str, hira: str) -> str:
    if not re.search(KANJI, orig):
        return orig
    # 文字種ごとに分割し、かな部分を手掛かりに読みを割り当てる
    parts = re.findall(rf"{KANJI}+|[^一-鿿々〆ヶ]+", orig)
    pattern = "".join("(.+?)" if re.match(KANJI, p) else "(" + re.escape(_to_hira(p)) + ")" for p in parts)
    m = re.fullmatch(pattern, hira)
    if not m:
        return f"{orig}（{hira}）"
    out = []
    for p, r in zip(parts, m.groups()):
        out.append(f"{p}（{r}）" if re.match(KANJI, p) else p)
    return "".join(out)


def _to_hira(s: str) -> str:
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)


def furigana(text: str) -> str:
    # FIX に載っている語は先に保護
    protected = {}
    for i, (k, v) in enumerate(sorted(FIX.items(), key=lambda x: -len(x[0]))):
        key = f"{i}"
        if k in text:
            text = text.replace(k, key)
            protected[key] = v
    out = []
    for seg in re.split(r"(\d+)", text):
        if seg in protected:
            out.append(protected[seg])
            continue
        for t in _k.convert(seg):
            out.append(_token(t["orig"], t["hira"]))
    return "".join(out)


if __name__ == "__main__":
    print(furigana("人工知能の黄金時代を説明します。取り組みは失った。4人の研究者"))
