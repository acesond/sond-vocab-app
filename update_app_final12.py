# -*- coding: utf-8 -*-
"""sond-vocab-app/index.html — 2026-12-27 2차 수정 목록 반영 (final12).

  2번: 영어 낱말 카드 stress_kr '(강)' 제거 365+3, 34낱말 교체, accentHTML·CSS 교체
  1-2: ex_kr·ex_krw (책과 동기화된 최신 발음)
  1-1: ★ 제거된 question 은 app eng 데이터에 없음(확인)
  python3 update_app_final12.py [--app index.html] --data ../data
"""
import argparse
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

NEW_ACCENT = '''function accentHTML(w){
  const parts = String(w.syll || w.word || "").split("·");
  let si = parseInt(w.stress || "1", 10);
  if(!(si >= 1)) si = 1;
  si = Math.min(parts.length, si) - 1;
  const many = parts.length > 1;
  const syl = parts.map((pt,k)=> k===si ? `<b class="st">${pt}</b>` : pt).join('<span class="dot">·</span>');
  const kr = String(w.stress_kr || w.phonetic || "").replace("(강)","").split("-")
    .map((pt,k)=> many && k===si ? `<b class="st">${pt}</b>` : pt).join("-");
  const ipa = w.ipa ? `/${w.ipa}/` : "";
  return `<div class="accent">${ipa?`<span class="a-ipa">${ipa}</span>`:""}
    <span class="a-syl">${syl}</span>
    <span class="a-kr">${kr}</span>
    ${many ? '<span class="a-hint">빨간 글씨를 세게</span>' : ""}</div>`;
}'''

OLD_ACCENT_RE = re.compile(r'function accentHTML\(w\)\{.*?\n\}', re.S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default=os.path.join(HERE, "index.html"))
    ap.add_argument("--data", default=os.path.join(os.path.dirname(HERE), "data"))
    a = ap.parse_args()
    s = open(a.app, encoding="utf-8").read()

    # ── DATA eng:g1 = eng_fixed (stress_kr·ex_kr·ex_krw 최신) ──
    m = re.search(r"const DATA = (\{.*\});\n", s)
    D = json.loads(m.group(1))
    eng = json.load(open(os.path.join(a.data, "eng_fixed.json"), encoding="utf-8"))
    E_FIELDS = ["word", "pos", "meaning", "examples", "tip", "similar", "opposite",
                "ipa", "syll", "stress", "stress_kr", "phonetic",
                "ex_stress", "ex_kr", "ex_flow", "ex_krw", "ex_into"]
    ethemes = []
    for t in eng["themes"]:
        ws = [{k_: w.get(k_, "") for k_ in E_FIELDS} for w in t["words"]]
        ethemes.append({"week": t["week"], "theme": t["theme"], "goal": t.get("goal", ""), "words": ws})
    D["eng:g1"] = {"meta": D["eng:g1"]["meta"], "themes": ethemes}
    new_data_line = "const DATA = " + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n"
    s = s[:m.start()] + new_data_line + s[m.end():]

    # ── SAMPLE3 = sample3 json ──
    ms = re.search(r"const SAMPLE3 = (\{.*\});\n", s)
    S3 = json.loads(ms.group(1))
    for key, fn in [("sample3-kor", "sample3-kor.json"), ("sample3-eng", "sample3-eng.json")]:
        d = json.load(open(os.path.join(a.data, fn), encoding="utf-8"))
        t = d["themes"][0]
        S3[key]["theme"] = {"theme": t["theme"], "emoji": t.get("emoji", ""), "goal": t.get("goal", "")}
        S3[key]["words"] = t["words"]
    new_s3 = "const SAMPLE3 = " + json.dumps(S3, ensure_ascii=False, separators=(",", ":")) + ";\n"
    s = s[:ms.start()] + new_s3 + s[ms.end():]

    # ── accentHTML 교체 ──
    m_acc = OLD_ACCENT_RE.search(s)
    assert m_acc, "accentHTML not found"
    old_block = m_acc.group(0)
    assert "a-hint" in old_block and old_block.startswith("function accentHTML(w){")
    s = s[:m_acc.start()] + NEW_ACCENT + s[m_acc.end():]

    # ── CSS 한 줄 추가 ──
    css_anchor = ".accent .a-kr{font-size:11.5px;color:var(--mute)}\n"
    assert css_anchor in s
    css_new = ".accent .a-kr .st{font-weight:800;color:var(--accent-deep,#E0663F)}\n"
    if css_new not in s:
        s = s.replace(css_anchor, css_anchor + css_new, 1)

    assert json.dumps(D, ensure_ascii=False).count("(강)") == 0, "DATA still has (강)"
    assert json.dumps(S3, ensure_ascii=False).count("(강)") == 0, "SAMPLE3 still has (강)"
    assert s.count("(강)") == 1 and '.replace("(강)","")' in s, s.count("(강)")
    assert 'a-hint">굵은 음절을 세게' not in s
    assert "빨간 글씨를 세게" in s
    open(a.app, "w", encoding="utf-8").write(s)
    print("app updated:", a.app, "bytes", len(s.encode("utf-8")))
    print("eng words", sum(len(t["words"]) for t in ethemes),
          "| stress_kr no (강):", all("(강)" not in w["stress_kr"] for t in ethemes for w in t["words"]))


if __name__ == "__main__":
    main()
