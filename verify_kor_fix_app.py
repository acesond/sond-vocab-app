# -*- coding: utf-8 -*-
"""sond-vocab-app index.html의 vocab:g1 DATA에 국어 교정 24건이 반영됐는지 검증.

검증 기준: work/final8/out/kor_fix_log.json (24건) — 각 항목 after 값과
word/pos/meaning/tip/similar/opposite/prompt(=question)/examples 일치.
"""
import json
import sys

LOG = sys.argv[1] if len(sys.argv) > 1 else "kor_fix_log.json"
HTML = "index.html"


def load():
    s = open(HTML, encoding="utf-8").read()
    a = s.find("const DATA = ") + len("const DATA = ")
    b = s.find(";\n", a)
    return json.loads(s[a:b])


def main():
    D = load()
    V = D["vocab:g1"]
    ws = [w for t in V["themes"] for w in t["words"]]
    assert len(ws) == 365 and len(V["themes"]) == 73, (len(ws), len(V["themes"]))
    by = {w["word"]: w for w in ws}
    log = json.load(open(LOG, encoding="utf-8"))["kor"]
    bad = 0
    for e in log:
        a = e["after"]
        w = by.get(a["word"])
        if not w:
            print("MISSING", a["word"]); bad += 1; continue
        exp = dict(word=a["word"], pos=a["pos"], meaning=a["meaning"], tip=a["tip"],
                   similar=a["similar"], opposite=a.get("opposite", ""),
                   prompt=a["question"], examples=a["examples"])
        for k, v in exp.items():
            if w.get(k) != v:
                print("DIFF", a["word"], k, repr(w.get(k))[:60], "!=", repr(v)[:60]); bad += 1
    for old in ("쨍쨍", "꾹꾹"):
        if old in by:
            print("OLD REMAINS", old); bad += 1
    # 구조 무결성
    for w in ws:
        if set(w.keys()) != {"word", "pos", "meaning", "tip", "similar", "opposite", "prompt", "examples"}:
            print("KEYS", w.get("word"), sorted(w.keys())); bad += 1
        if len(w["examples"]) != 5 or any(not x.strip() for x in w["examples"]):
            print("EXAMPLES", w["word"], len(w["examples"])); bad += 1
        if not w["prompt"].strip():
            print("EMPTY PROMPT", w["word"]); bad += 1
    # 다른 데이터 무변경(개수)
    assert "eng:g1" in D and len(D["eng:g1"]["themes"]) == 74
    print("KOR_FIX_APP_TEST", "PASS" if bad == 0 else f"FAIL({bad})", "checked", len(log), "fixes /", len(ws), "words")
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
