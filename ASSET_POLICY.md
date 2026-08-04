# VentureSquare Asset Policy

## 목적

이 문서는 저장소에 포함된 공식 브랜드 자산과 생성형 참고 이미지의 운영상 사용 기준을 설명합니다. 별도의 계약, 상표 정책 또는 법률상 라이선스가 존재하면 그 문서가 우선합니다.

## 자산 분류

### Official logo source

- `assets/venturesquare-logo/[벤처스퀘어]Logo.ai`
- `assets/venturesquare-logo/벤처스퀘어_Logo.svg`

VentureSquare의 공식 제작 원본입니다. 비율, 색상, 내부 간격, 심볼과 워드마크의 관계를 변경하지 않습니다.

### Approved logo export

- `assets/venturesquare-logo/variants/*.png`

배경, 언어, 잠금 형태와 색상 모드에 맞게 내보낸 투명 PNG입니다. 파일 이름의 용도와 `VS_DESIGN_SYSTEM.md` 선택 규칙을 함께 적용합니다.

### AI-generated reference mockup

- `assets/template-screenshots/*.png`

GPT-image2로 생성한 공개 안전 레이아웃 참고 이미지입니다. 실제 운영 화면이나 제작 원본 템플릿이 아닙니다. VentureSquare 로고는 생성 모델이 그리지 않았으며 승인된 투명 로고 자산을 생성 후 합성했습니다.

## 사용 원칙

- 저장소 공개는 VentureSquare 상표나 로고를 임의로 변경·재배포·보증 표시할 수 있는 포괄 허가를 의미하지 않습니다.
- VentureSquare 공식·승인 업무 범위에서만 해당 목적에 맞는 로고 변형을 사용합니다.
- 제3자 로고, 인물 사진, 스톡 이미지와 글꼴을 추가할 때는 출처와 사용권을 먼저 확인합니다.
- 인물의 얼굴이나 식별 가능한 개인 정보를 포함하는 자산은 초상권·개인정보 승인을 확인합니다.
- 생성형 이미지는 필요한 경우 플랫폼·편집 정책에 따라 AI 생성 또는 실질적 변경 사실을 표시합니다.
- 자산을 교체하거나 추가하면 `python3 scripts/generate_asset_manifest.py`로 매니페스트를 갱신합니다.
- 최종 외부 공개 전에는 로고 정확성, 권리 상태, 출처, 해시와 승인 상태를 다시 확인합니다.

## 금지 사항

- 이미지 모델, CSS, 텍스트 또는 임의 벡터로 공식 로고를 재현하는 행위.
- 로고 재색칠, 반전, 왜곡, 크롭, 외곽선, 그림자, 글로우와 배경 상자 추가.
- JPG 로고를 최종 산출물에 사용하는 행위.
- 사용권을 확인하지 않은 제3자 자산을 저장소 또는 외부 결과물에 포함하는 행위.
- 생성형 참고 이미지를 실제 제품 화면, 고객 사례 또는 성과 증거로 오인하게 표시하는 행위.
