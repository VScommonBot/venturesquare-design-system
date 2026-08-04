# VentureSquare Design System

벤처스퀘어의 공식 디자인 가이드, 디자인 토큰, 로고 자산과 에이전트용 적용 규칙을 제공하는 공개 배포 저장소입니다.

## 저장소 역할

- **관리 원본(비공개):** <https://github.com/mse-lang/venturesquare-design-system>
- **공개 배포본:** <https://github.com/VScommonBot/venturesquare-design-system>

관리 원본에서 검증과 승인을 마친 공개 안전 자료만 공개 배포본에 반영합니다. 자격증명, 내부 운영 정보, 개인정보, 미공개 사업 정보는 어느 배포본에도 포함하지 않습니다. 자세한 변경·승인·동기화 절차는 [GOVERNANCE.md](./GOVERNANCE.md)를 따릅니다.

## 문서와 자산

- 에이전트 적용 규칙: [SKILL.md](./SKILL.md)
- 상세 디자인 가이드: [VS_DESIGN_SYSTEM.md](./VS_DESIGN_SYSTEM.md)
- 기계 판독 디자인 토큰: [DESIGN.md](./DESIGN.md)
- W3C DTCG 내보내기: [tokens.json](./tokens.json)
- CSS 변수 내보내기: [design-tokens.css](./design-tokens.css)
- 변경 이력: [CHANGELOG.md](./CHANGELOG.md)
- 관리·배포 정책: [GOVERNANCE.md](./GOVERNANCE.md)
- 자산 권리·사용 정책: [ASSET_POLICY.md](./ASSET_POLICY.md)
- 공식 로고 자산: [`assets/venturesquare-logo/`](./assets/venturesquare-logo/)
- 자산 무결성 목록: [`assets/manifest.json`](./assets/manifest.json)

## 핵심 브랜드 규칙

- 로고는 승인된 SVG 또는 투명 배경 PNG만 사용합니다.
- 로고의 비율·색상·내부 간격을 바꾸거나 효과를 추가하지 않습니다.
- 이미지 생성 모델이 로고를 다시 그리게 하지 않습니다. 생성 후 공식 자산을 합성합니다.
- 올바른 배경용 로고가 없으면 임의로 반전·재색칠하지 않고 공식 자산을 요청합니다.
- Main Blue `#0032CD`를 주 강조색으로 사용하고 Mint Accent `#55FFF0`는 제한적으로 사용합니다.
- 한국어 기본 서체는 Pretendard이며, 사용할 수 없을 때 Noto Sans KR로 대체합니다.

## 검증

```bash
npx -y @google/design.md@0.4.0 lint DESIGN.md
python3 scripts/export_tokens.py --check
python3 -m scripts.test_validate
python3 -m scripts.validate
```

검증기는 디자인 토큰 구조, 폐기 주소, 금지된 JPG 로고, 문서 내부 링크와 자산 해시를 확인합니다.

`DESIGN.md`를 수정한 뒤 `python3 scripts/export_tokens.py`를 실행해 `tokens.json`과 `design-tokens.css`를 갱신합니다.

## 공식 로고 자산

승인된 현재 자산은 다음과 같습니다.

- `assets/venturesquare-logo/[벤처스퀘어]Logo.ai` — 제작·보관용 벡터 원본
- `assets/venturesquare-logo/벤처스퀘어_Logo.svg` — 웹·벡터 제작용 기본 원본
- `assets/venturesquare-logo/variants/*.png` — 배경·언어·잠금 형태별 투명 PNG

JPG 로고는 배경과 압축 아티팩트를 만들 수 있으므로 최종 산출물과 템플릿에 사용하지 않습니다.

## 템플릿 화면 예시

아래 이미지는 레이아웃 방향을 보여주는 공개 안전 모의 화면입니다. 실제 운영 데이터나 제작 원본 템플릿이 아닙니다.

![발표 표지 예시](./assets/template-screenshots/slide-cover-template.png)

![발표 본문 예시](./assets/template-screenshots/slide-content-template.png)

![웹 랜딩 예시](./assets/template-screenshots/website-landing-template.png)

![보고서 문서 예시](./assets/template-screenshots/report-document-template.png)
