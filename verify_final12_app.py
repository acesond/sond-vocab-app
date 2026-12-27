# -*- coding: utf-8 -*-
"""sond-vocab-app/index.html — 2026-12-27 2차 수정(1-1·1-2·2번) 반영 검증 (final12).

  python3 verify_final11_app.py [index.html]
"""
import json
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(PATH, encoding="utf-8").read()
res = []


def chk(name, cond, detail=""):
    res.append((name, bool(cond), detail))


def load(name):
    m = re.search(r"const %s = (\{.*\});\n" % name, s) if name != "CATALOG" else re.search(r"const CATALOG = (\[.*\]);\n", s)
    return json.loads(m.group(1))


D = load("DATA")
C = load("CATALOG")
S3 = load("SAMPLE3")
V = D.get("vocab:g1")
E = D.get("eng:g1")

# 1-6: 안 파는 학년 데이터 제거
chk("1-6 DATA 키 = vocab:g1, eng:g1 만", list(D.keys()) == ["vocab:g1", "eng:g1"], str(list(D.keys())))
chk("1-6 CATALOG 2개", [c["stage"] for c in C] == ["vocab:g1", "eng:g1"], str([c["stage"] for c in C]))
chk("1-6 SAMPLE3 2개", sorted(S3.keys()) == ["sample3-eng", "sample3-kor"], str(list(S3.keys())))

kw = [w for t in V["themes"] for w in t["words"]]
ew = [w for t in E["themes"] for w in t["words"]]
chk("vocab 365 / eng 365", len(kw) == 365 and len(ew) == 365, f"{len(kw)}/{len(ew)}")
chk("vocab 테마 73 / eng 테마 74", len(V["themes"]) == 73 and len(E["themes"]) == 74)
chk("vocab 단어 키 8개", all(set(w.keys()) == {"word", "pos", "meaning", "tip", "similar", "opposite", "prompt", "examples"} for w in kw))
chk("eng 단어 키 17개", all(set(w.keys()) == {"word", "pos", "meaning", "examples", "tip", "similar", "opposite", "ipa", "syll", "stress", "stress_kr", "phonetic", "ex_stress", "ex_kr", "ex_flow", "ex_krw", "ex_into"} for w in ew))

# 6-1: 책과 같은 값
chk("6-1 DAY59 짤랑짤랑/의성어", kw[58]["word"] == "짤랑짤랑" and kw[58]["pos"] == "의성어", f'{kw[58]["word"]}/{kw[58]["pos"]}')
chk("6-1 DAY59 질문", kw[58]["prompt"] == "짤랑짤랑 소리를 내는 것은 무엇인가요?")
chk("6-1 DAY218 또박또박/의태어", kw[217]["pos"] == "의태어", kw[217]["pos"])
chk("6-1 DAY274 땡볕", kw[273]["word"] == "땡볕" and kw[273]["sense" if False else "meaning"] == "따갑게 내리쬐는 뜨거운 볕", kw[273]["word"])
chk("6-1 DAY267 껍질 예문5", kw[266]["examples"][4] == "양파 껍질을 까니 눈이 매워요.", kw[266]["examples"][4])
chk("6-1 DAY295 솔솔 의태어", kw[294]["word"] == "솔솔" and kw[294]["pos"] == "의태어" and kw[294]["meaning"] == "바람이 보드랍게 부는 모양")
chk("6-1 DAY212 tired 한 음절", ew[211]["syll"] == "tired" and ew[211]["stress_kr"] == "타이어드", ew[211]["stress_kr"])
chk("6-1 DAY150 onion 한글 음절", ew[149]["stress_kr"] == "어-니언", ew[149]["stress_kr"])
chk("6-1 DAY26 one 비슷한말 빈칸", ew[25]["similar"] == "")
chk("6-1 DAY33 eight 예문1", ew[32]["examples"][0] == "A spider has eight legs. (거미는 다리가 여덟 개예요.)", ew[32]["examples"][0])
chk("6-1 DAY18 baby 예문2", ew[17]["examples"][1] == "The baby sleeps in a small bed. (아기는 작은 침대에서 자요.)")
chk("6-1 DAY240 leaf 질문 유지", ew[239].get("question") is None)  # eng DATA 에 question 필드는 넣지 않음(책만)
chk("6-1 DAY77 knee bandage", ew[76]["examples"][3] == "She has a bandage on her knee. (그녀는 무릎에 밴드를 붙였어요.)")
chk("6-1 DAY121 fish pet fish", ew[120]["examples"][3] == "I have a pet fish. (나는 물고기를 키워요.)")
chk("6-1 DAY79 smile 중복 해소", ew[78]["examples"][2] == "We smile at the baby. (우리는 아기를 보고 웃어요.)")
chk("6-1 DAY324 where 중복 해소", ew[323]["examples"][0] == "Where are my shoes? (내 신발이 어디 있어요?)")
chk("6-1 DAY25 aunt 대문자", ew[24]["examples"][3].startswith("My aunt sings very well.") and ew[24]["examples"][1].startswith("My aunt makes sweet bread."))
chk("6-1 DAY19 grandma 대문자", ew[18]["examples"][1].startswith("I visit Grandma on Sundays."))
chk("6-1 DAY9 excuse 화살표 ↗", ew[8]["ex_flow"][1].endswith("↗") and ew[8]["ex_into"][1] == "↗")
chk("6-1 DAY16 mom 화살표 ↗", ew[15]["ex_flow"][3].endswith("↗") and ew[15]["ex_into"][3] == "↗")
chk("6-1 DAY2 hi 반 친구", ew[1]["examples"][3] == "Say hi to your new classmate. (새 반 친구에게 인사해요.)")
chk("6-1 DAY114 tiger 고양잇과", "고양잇과" in ew[113]["examples"][1])
chk("6-1 DAY50 purple 명사", ew[49]["pos"] == "명사" and ew[49]["meaning"] == "보라, 보라색")
chk("6-1 CH.53 신나는 말", E["themes"][52]["theme"] == "신나는 말" and E["themes"][52]["goal"] == "재미있고 멋질 때 쓰는 말을 익혀요.")
chk("6-1 CH.65 여러 가지 마음", E["themes"][64]["theme"] == "여러 가지 마음", E["themes"][64]["theme"])

# 6-2: ex_kr = 책 발음 그대로 (끊어 읽기 포함) — 전 1,825문장 동일
chk("6-2 ex_kr==ex_krw 전건", all(w["ex_kr"] == w["ex_krw"] for w in ew))
chk("6-2 DAY267 cousin ex3", ew[266]["ex_kr"][2] == "마이 **커**즌 이즈 더 세임 에이지 애즈 미", ew[266]["ex_kr"][2])
chk("6-2 DAY18 baby ex2", ew[17]["ex_kr"][1] == "더 **베이**비 슬립스 / 인 어 스몰 베드", ew[17]["ex_kr"][1])

# 6-3: 받침 조사 도우미
chk("6-3 조사 도우미 있음", all(x in s for x in ("function josaEul", "function josaRo", "function josaBatchim")))
chk("6-3 read/think 에 조사 적용", 'josaEul(w.word' in s and 'josaRo(w.word' in s)

# 6-4
chk("6-4 회색 글씨 위에 따라 써 봤어요", 'write: eng ? "회색 글씨 위에 따라 써 봤어요."' in s)
chk("6-4 '영어 4선' 없음", "영어 4선" not in s)

# 6-5
chk("6-5 느리게 0.75배 (두 곳)", s.count("🐢 느리게 0.75배") == 2, str(s.count("🐢 느리게 0.75배")))
chk("6-5 data-sp-rate 0.75", 'data-sp-rate="0.75"' in s and 'data-sp-word="0.75"' in s)
chk("6-5 0.7x/0.7 없음", "0.7x" not in s and '"0.7"' not in s and "data-rate=\"0.7\"" not in s)

# 6-6
chk("6-6 사진으로 찍어 넣기 안내 없음", "사진으로 찍어 넣기는 다음에" not in s and "sp-ocr-note\">📷" not in s)

# 6-7
chk("6-7 매주 3단어 0건", "매주 3단어" not in s)

# 6-8
chk("6-8 DAY78 toe 발끝에 있는", ew[77]["tip"] == "toe는 발끝에 있는 다섯 개예요.", ew[77]["tip"])

# 1-1
chk("1-1 원어민 0건", "원어민" not in s)
chk("1-1 영어 음성 문구", s.count("🔊 영어 음성") >= 4 and "${curWeek}주 영어 음성" in s)

# SAMPLE3 (6-1)
s3k = S3["sample3-kor"]["words"]
s3e = S3["sample3-eng"]["words"]
chk("6-1 SAMPLE3 국어 안간힘 비슷한말", s3k[0]["similar"] == "온 힘")
chk("6-1 SAMPLE3 국어 안간힘 질문", s3k[0]["question"] == "‘안간힘’을 썼던 일을 말해 볼까요?")
chk("6-1 SAMPLE3 국어 당황하다 예문1", s3k[2]["examples"][0] == "갑자기 이름이 불려서 당황했어요.")
chk("6-1 SAMPLE3 영어 3낱말", [w["word"] for w in s3e] == ["sparkle", "cozy", "miracle"])

# 4-1 / 4-2 / 1-4 발음 결과
chk("4-1 play 플레이", "플레이" in ew[16]["ex_kr"][4])
chk("4-1 playing 플레잉(replace 후)", "플레잉" in ew[28]["ex_kr"][4].replace("**",""), ew[28]["ex_kr"][4])
chk("4-1 sea 시", "더 시 /" in ew[296]["ex_kr"][1] or ew[296]["ex_kr"][0].endswith("시") or "시" in ew[296]["phonetic"], ew[296]["ex_kr"][1])
chk("4-1 son 선", "선" in ew[267]["ex_kr"][0] and "썬" not in ew[267]["ex_kr"][0], ew[267]["ex_kr"][0])
chk("4-1 sunshine 선샤인", ew[304]["phonetic"] == "선샤인")
chk("4-1 pilot 파일럿", "파일럿" in ew[260]["ex_kr"][1].replace("**",""), ew[260]["ex_kr"][1])
chk("1-4 the evening 디 이브닝", "인 디 **이**브닝" in ew[254]["ex_kr"][0], ew[254]["ex_kr"][0])
chk("1-4 alarm 얼람", "얼**람**" in ew[331]["ex_kr"][1] or "얼람" in ew[331]["ex_kr"][1], ew[331]["ex_kr"][1])
chk("4-1 글자 A 에이", ew[337]["ex_kr"][4].startswith("에이 이즈"), ew[337]["ex_kr"][4])
chk("4-2 above stress 어버브→어**버**브", "어**버**브" in ew[238]["ex_kr"][2], ew[238]["ex_kr"][2])
chk("4-2 about 어**바웃**", "어**바웃**" in ew[99]["ex_kr"][1], ew[99]["ex_kr"][1])
chk("4-2 flowers **플라**워즈", "**플라**워즈" in ew[15]["ex_kr"][4], ew[15]["ex_kr"][4])
chk("4-2 slowly **슬로울**리", "**슬로울**리" in ew[34]["ex_kr"][4], ew[34]["ex_kr"][4])

# ── 2차 수정 목록 (final12) ─────────────────────────────────────────────
STRESS34 = {7: "쏘-리", 28: "쓰리", 36: "일-레-븐", 66: "헤드", 78: "토", 88: "스튜-던트", 92: "크레-용",
            93: "룰-러", 96: "이-레이-저", 112: "치-킨", 113: "고트", 117: "폭스", 122: "프로그",
            131: "바-나-나", 141: "칩스", 155: "홈", 192: "잇", 231: "스노-이", 236: "스노", 245: "마-켓",
            263: "헌-드레드", 279: "포-켓", 282: "피-자", 287: "커-피", 288: "레-모-네이드", 289: "레-몬",
            300: "셸", 306: "섀-도", 308: "피-아-노", 312: "사-커", 319: "론-리", 343: "바스-켓",
            345: "포-토", 362: "그로"}
# 2번: stress_kr '(강)' 제거 365 + 34낱말 + phonetic 일치
chk("2 stress_kr 365 (강) 없음", all("(강)" not in w["stress_kr"] for w in ew))
chk("2 stress_kr 하이픈 제거 == phonetic 365", all(w["stress_kr"].replace("-", "") == w["phonetic"] for w in ew))
bad34 = [(d, ew[d-1]["stress_kr"], v) for d, v in STRESS34.items() if ew[d-1]["stress_kr"] != v]
chk("2 34낱말 stress_kr 값", not bad34, str(bad34[:5]))
chk("2 2음절 이상 하이픈 구간 == syll 구간", all(len(w["stress_kr"].split("-")) == len(w["syll"].split("·"))
    for w in ew if len(w["syll"].split("·")) > 1))
chk("2 안내글 대상 = 음절 둘 이상 125낱말", sum(1 for w in ew if len(w["syll"].split("·")) > 1) == 125)
chk("2 SAMPLE3 stress_kr (강) 없음", [w["stress_kr"] for w in S3["sample3-eng"]["words"]] == ["스파-클", "코-지", "미-러-클"],
    str([w["stress_kr"] for w in S3["sample3-eng"]["words"]]))
chk("2 accentHTML 교체(kr many 분기)", 'const kr = String(w.stress_kr || w.phonetic || "").replace("(강)","").split("-")' in s
    and '${many ? \'<span class="a-hint">빨간 글씨를 세게</span>\' : ""}' in s)
chk("2 accentHTML 안내 문구", "빨간 글씨를 세게" in s and 'a-hint">굵은 음절을 세게' not in s)
chk("2 CSS .a-kr .st", ".accent .a-kr .st{font-weight:800;color:var(--accent-deep,#E0663F)}" in s)
chk("2 (강) 문자열은 replace 코드 1곳만", s.count("(강)") == 1)

# 1-2: 한글 발음 4 + 권고 7
chk("1-2 playing 29-5 **플레**잉", "**플레**잉" in ew[28]["ex_kr"][4], ew[28]["ex_kr"][4])
chk("1-2 playing 34-1 **플레**잉", "**플레**잉" in ew[33]["ex_kr"][0], ew[33]["ex_kr"][0])
chk("1-2 playing 271-1 **플레**잉", "**플레**잉" in ew[270]["ex_kr"][0], ew[270]["ex_kr"][0])
chk("1-2 dresses 178-5 **드레**시즈", "**드레**시즈" in ew[177]["ex_kr"][4], ew[177]["ex_kr"][4])
chk("1-2 collect 300-4 컬**렉트**", "컬**렉트**" in ew[299]["ex_kr"][3], ew[299]["ex_kr"][3])
chk("1-2 quack 110-3 쾍", "쾍" in ew[109]["ex_kr"][2] and "콱" not in ew[109]["ex_kr"][2], ew[109]["ex_kr"][2])
chk("1-2 stories 19-3 **스토**리즈", "**스토**리즈" in ew[18]["ex_kr"][2], ew[18]["ex_kr"][2])
chk("1-2 stories 102-3 **스토**리즈", "**스토**리즈" in ew[101]["ex_kr"][2], ew[101]["ex_kr"][2])
chk("1-2 spider 33-1 **스파**이더", "**스파**이더" in ew[32]["ex_kr"][0], ew[32]["ex_kr"][0])
chk("1-2 sticker 60-5 **스티**커", "**스티**커" in ew[59]["ex_kr"][4], ew[59]["ex_kr"][4])
chk("1-2 stickers 36-1·43-2·44-4·331-1", all("**스티**커즈" in ew[d-1]["ex_kr"][j] for d, j in [(36, 0), (43, 1), (44, 3), (331, 0)]))
chk("1-2 brushes 166-3·333-3", "**브러**시즈" in ew[165]["ex_kr"][2] and "**브러**시즈" in ew[332]["ex_kr"][2])
chk("1-2 crunchy 291-2 **크런**치", "**크런**치" in ew[290]["ex_kr"][1], ew[290]["ex_kr"][1])
chk("1-2 drawing 317-1 **드로**잉", "**드로**잉" in ew[316]["ex_kr"][0], ew[316]["ex_kr"][0])

# 1-1: 별표 0 (앱 eng 데이터에는 question 필드가 없음 — ★는 별 스티커 UI에만)
chk("1-1 eng 데이터 ★ 0", "★" not in json.dumps(E, ensure_ascii=False))
chk("1-1 eng 데이터 question 필드 없음", all("question" not in w for w in ew))

# 구문 무결성: 단일 HTML, 닫힘 태그
chk("index.html 단일 문서", s.lstrip().startswith("<!DOCTYPE html>") and s.rstrip().endswith("</html>"))

ok = sum(1 for _, c, _ in res if c)
lines = [f"[{'PASS' if c else 'FAIL'}] {n}" + (f" | {d}" if (d and not c) else "") for n, c, d in res]
out = "\n".join(lines) + f"\nPASS {ok}/{len(res)}\n"
open("verify_final12_app.txt", "w", encoding="utf-8").write(out)
print(out)
sys.exit(0 if ok == len(res) else 1)
