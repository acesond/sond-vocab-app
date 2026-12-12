# 말씨앗 생각노트 · QR 학습 웹앱

「말씨앗 생각노트」 초1 국어·영어 365일판 책의 QR이 여는 학습 웹앱입니다. 단일 HTML 파일(`index.html`)로 동작합니다.

## 바로 열어 보기
- 초1 국어 DAY 1 — https://acesond.github.io/sond-vocab-app/?tab=vocab&grade=g1&week=1
- 초1 영어 DAY 1 — https://acesond.github.io/sond-vocab-app/?tab=eng&grade=g1&week=1
- 하루(DAY) 지정 — `?subj=kor&grade=1&day=1`, `?subj=eng&grade=1&day=1`

## 3일 맛보기(체험판) 화면
『말씨앗 생각노트 3일 맛보기』(초1 국어·영어) 책의 QR이 여는 화면입니다. 본편 화면과 데이터는 그대로 두고 따로 그립니다.
- 초1 국어 맛보기 — `?tab=sample3-kor&day=1` ~ `day=3`
- 초1 영어 맛보기 — `?tab=sample3-eng&day=1` ~ `day=3`
- 보여 주는 것: 오늘의 낱말, 발음기호·음절·강세(영어), **품사별 뜻**(동사·명사·형용사), 예문 5문장과 **예문마다 쓰임·상황 설명**, 발음 듣기(원어민/0.75배/이어 듣기), DAY 1~3 이동(`day` 없이 열었을 때)

- QR에 `&day=N`이 붙어 열리면 **그날(DAY N) 하나만** 보입니다. DAY 1~3 이동 버튼과 본편 링크는 나오지 않아 아이가 그날 것에만 집중합니다. `day` 없이 `?tab=sample3-kor`·`?tab=sample3-eng`로 열면 DAY 1~3을 골라 볼 수 있습니다(마지막 쪽 '다음 걸음' QR).

## QR 링크 규칙
- 책의 QR: `?tab=<vocab|eng>&grade=<g1~g6>&week=<주차>` (365일판은 5일이 한 주차=테마)
- `day=<1~365>`를 붙이면 그날이 든 주차를 열고 해당 카드로 이동합니다.

## 기능
- 영어 단어 IPA·음절·강세, 예문 5문장의 강세·한글 발음·뜻
- 단어·예문 원어민 발음 듣기(천천히 0.75x), 예문 이어 듣기
- 따라쓰기 캔버스, 내 문장 첨삭, 사진으로 확인
- 진도는 브라우저 localStorage에 저장

## 발음(음성) 안내
- 1차: 기기 내장 음성(Web Speech API, 무료·라이선스 제한 없음)
- 2차(영어 단어만): 사전 오디오 — Wiktionary / Wikimedia Commons, CC BY-SA
- 둘 다 안 되면 화면 아래에 안내 표시(외부 TTS 서비스는 사용하지 않습니다)

## 호스팅
- 현재: GitHub Pages (`acesond.github.io/sond-vocab-app`)
- 대안: 같은 폴더를 Cloudflare Pages에 연결하면 `*.pages.dev` 주소로 무료 이전 가능(이전 시 책 속 QR 주소도 함께 바꿔야 합니다)
