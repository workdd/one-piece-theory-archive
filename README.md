# One Piece Theory Archive

원피스의 장기 떡밥, 회수된 복선, 미회수 단서, 그리고 앞으로 남은 전개를 체계적으로 분석하는 GitHub 아카이브입니다.

> 기준일: 2026-04-24  
> 공식 확인 경로: [VIZ One Piece](https://www.viz.com/shonenjump/chapters/one-piece), [MANGA Plus One Piece](https://mangaplus.shueisha.co.jp/titles/100020)

## 목표

- 흩어진 떡밥을 에피소드/챕터/인물/세력/장소 기준으로 정리한다.
- 각 이론을 근거, 반례, 신뢰도, 업데이트 이력으로 관리한다.
- 최종장에 남은 핵심 질문을 추적하고, 새 화가 공개될 때 예측을 갱신한다.
- 저작권을 존중해 원문 대사, 스캔 이미지, 장면 캡처를 저장하지 않는다.

## 저장소 원칙

- `근거 위치`는 챕터 번호, 에피소드 번호, 편명, 공개일 중심으로 적는다.
- `주장`과 `사실`을 분리한다.
- 예측은 확률이 아니라 `높음 / 중간 / 낮음 / 보류`로만 표현한다.
- 새 공식 회차가 나오면 기존 이론을 삭제하기보다 `검증 결과`를 남긴다.
- 팬 번역, 유출본, 스포일러 게시물은 1차 근거로 쓰지 않는다.

## 빠른 시작

1. `docs/index.md`에서 전체 목차를 본다.
2. `data/clues.jsonl`에 새 떡밥을 한 줄씩 추가한다.
3. `docs/theories/`에 이론 문서를 작성한다.
4. `scripts/validate_data.py`로 데이터 형식을 검사한다.

```bash
python3 scripts/validate_data.py
```

## 구조

```text
.
├── data/
│   ├── clues.jsonl
│   └── theories.jsonl
├── docs/
│   ├── index.md
│   ├── open-questions.md
│   ├── prediction-framework.md
│   ├── arcs/
│   ├── theories/
│   └── timelines/
├── scripts/
│   └── validate_data.py
└── .github/
    └── ISSUE_TEMPLATE/
```

## 분석 축

| 축 | 예시 |
| --- | --- |
| 세계의 진실 | 공백의 100년, 고대병기, D의 의지, 조이보이 |
| 인물 | 루피, 검은수염, 샹크스, 이무, 비비, 버기 |
| 세력 | 세계정부, 혁명군, 해군, 사황, 거인족 |
| 장소 | 라프텔, 엘바프, 마리조아, 어인섬, 와노쿠니 |
| 장치 | 악마의 열매, 포네그리프, 거대한 왕국, 달 관련 설정 |

## 저작권 메모

이 저장소는 팬 분석용 메타데이터와 독자적 해석만 보관합니다. 원피스 원문, 장면 이미지, 스캔본, 번역 전문은 포함하지 않습니다. 필요한 경우 공식 서비스 링크만 제공합니다.

