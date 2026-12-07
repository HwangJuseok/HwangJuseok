# CLAUDE.md

이 저장소는 GitHub 프로필 README(github.com/HwangJuseok)입니다. 기업 지원용 포트폴리오로 쓰입니다.

## 구조

- `README.md`: 프로필 첫 화면. 이미지는 전부 `assets/`의 SVG를 씁니다.
- `assets/*.svg`: 헤더·소개·기술 스택·프로젝트 카드·맺음말 이미지. **직접 고치지 말고** `scripts/build_assets.py`를 고친 뒤 다시 만듭니다.
- `scripts/build_assets.py`: SVG를 만드는 스크립트. `python scripts/build_assets.py`로 실행하면 `assets/`를 다시 씁니다.
- `scripts/normalize_readme.py`: 프로젝트 README를 아래 공통 형식으로 맞추는 도구. `python scripts/normalize_readme.py 경로/README.md`. 머리말은 손으로 맞춘 뒤 실행합니다. 이 저장소의 README.md에는 쓰지 않습니다.

## 프로필 디자인 규칙

- 색: 배경 `#0d1117`, 카드 `#161b22`, 테두리 `#30363d`, 포인트 그라데이션 `#7C5CFF → #58A6FF → #34D399`
- 대표 프로젝트는 `card()`로 큰 카드(숫자 상자 3~4개), 나머지는 `mini()`로 작은 카드를 만듭니다. 카드 두 개를 `width="49%"`로 나란히 둡니다.
- 외부 통계 서비스(github-readme-stats 등)는 자주 깨지므로 쓰지 않습니다. 배지는 shields.io만 씁니다.
- 카드 링크는 실제 저장소 이름(대소문자 포함)으로 겁니다. 비공개 저장소는 링크하지 않습니다.
- 프로젝트 README의 한 줄 설명·대표 숫자가 바뀌면 카드 문구도 같이 맞춥니다.
- 고친 뒤에는 브라우저로 렌더링해 글자가 카드 밖으로 넘치지 않는지 확인합니다.

## 프로젝트 이모지

| 프로젝트 | 이모지 | 카드 |
|---|---|---|
| 올팍메이트 (OlPark_Mate) | 🏟️ | card-olpark.svg |
| MoneyCheck | 💰 | card-moneycheck.svg |
| Plan-AI | ✈️ | card-planai.svg |
| CGV Watcher (cgv_watcher) | 🎬 | card-cgv.svg |
| dmu_sound | 🎧 | mini-dmusound.svg |
| Housekeeper | 🏠 | mini-housekeeper.svg |
| Shop (shopping) | 🛍️ | mini-shop.svg |
| Pixel Watch (Pixel_Watch) | 🎯 | mini-pixelwatch.svg |
| Poly Bash (Poly-Bash) | 🧱 | mini-polybash.svg |

새 프로젝트 저장소를 만들면 아래 README 규칙이 담긴 CLAUDE.md를 그 저장소에도 넣습니다.

## README 작성 규칙

황주석(HwangJuseok)의 모든 프로젝트 README는 같은 형식을 씁니다. README를 새로 쓰거나 고칠 때는 이 규칙을 그대로 따르세요.
기존 내용을 지우거나 크게 바꿔야 할 때는 먼저 사용자에게 물어보세요. 형식(제목·번호·목차·앵커)을 맞추는 수정은 물어보지 않고 해도 됩니다.

### 1. 머리말 (가운데 정렬)

```html
<div align="center">

# {이모지} {프로젝트명} ({한글명·부제, 있을 때만})

### {한 줄 설명}

**"{캐치프레이즈}" — {부연 설명, 있을 때만}**

🌐 **{링크 이름}: [{표시 주소}]({URL})**

{배지 여러 개}

</div>

---
```

- 이모지는 프로젝트마다 하나로 고정합니다. 프로필 카드(HwangJuseok/HwangJuseok)와 같은 이모지를 씁니다.
- 🌐 링크 줄은 라이브 데모·배포 주소가 있을 때만 넣습니다.
- 배지는 `style=for-the-badge`를 씁니다. 링크를 걸 때는 README 안 섹션 앵커나 실제 서비스 주소로 겁니다.

### 2. 섹션 순서와 제목

제목 문구는 아래를 글자 그대로 씁니다.

| 순서 | 제목 |
|---|---|
| (선택) | `## 📸 실행 화면 (Screenshots)` — 머리말 바로 아래, 목차 위. 번호 없음 |
| 필수 | `## 📖 목차` |
| 1 | `## 🔍 1. 프로젝트 심층 소개 (Overview)` |
| 2 | `## 🧰 2. 사용 기술 및 라이브러리 (Tech Stack & Dependencies)` |
| 3 | `## ⚙️ 3. 핵심 기능 및 상세 로직 (Key Features & Logic)` |
| 4 | `## 📁 4. 프로젝트 구조 및 파일 설명 (Directory Structure)` |
| 5 | `## 🚀 5. Getting Started (설치 및 실행 가이드)` |
| 6 | `## 🛠️ 6. Troubleshooting & Dev Log (트러블슈팅 및 개발 일지)` |
| 7~ | 추가 섹션: `## 📝 N. 업데이트 기록 (Changelog)`, `## 🗺️ N. 로드맵 (Roadmap)`, `## ⚠️ N. 주의 사항 (Disclaimer)`, `## 👥 N. 팀 구성 (Team)` |

- 쓸 내용이 없는 기본 섹션은 지어내지 말고 뺍니다. 번호는 빈칸 없이 1부터 이어서 매깁니다.
- 추가 섹션은 항상 기본 섹션 뒤에 둡니다.
- 섹션 사이는 `---`로 나눕니다.

### 3. 하위 제목

- 번호 섹션 안의 `###`는 `### {섹션번호}-{순번}. {이모지(선택)} {제목}` 형식입니다.
  - 예: `### 3-2. 🔔 이중 시점 로컬 알림 스케줄링`, `### 5-1. 사전 준비물`, `### 6-3. 🧩 "대각선으로 이동하면 더 빨라요"`
- `1️⃣`, `이슈 1.`, `🔸`만 쓰는 방식 같은 다른 번호 매기기는 쓰지 않습니다.
- 하위 제목을 추가·삭제하면 번호를 다시 매기고, 목차와 그 제목을 가리키는 링크를 같이 고칩니다.

### 4. 목차와 앵커

- 목차는 `## 📖 목차` 아래 글머리 목록입니다: `- [1. 프로젝트 심층 소개 (Overview)](#-1-프로젝트-심층-소개-overview)`
- 실행 화면은 번호 없이 `- [실행 화면 (Screenshots)](#-실행-화면-screenshots)`
- 앵커는 GitHub 규칙을 따릅니다: 소문자로 바꾸고, 글자·숫자·`-`·공백만 남기고, 공백은 `-`로 바꿉니다. 이모지는 지워지지만 뒤에 붙은 U+FE0F는 남습니다(`⚙️ 3.` → `️-3-...`).
- 제목을 바꾸면 그 앵커를 쓰는 배지와 본문 링크를 모두 고칩니다.

### 5. 섹션별 내용 기준

- **Overview:** 어떤 문제를 해결하는지 → 전체 작동 흐름(시나리오, 코드 블록이나 mermaid)
- **Tech Stack:** 표(구분 | 기술 | 용도) 위주. 버전은 실제 설정 파일(package.json, requirements.txt 등) 기준
- **Key Features:** 기능마다 동작 원리와 실제 코드 이름(`함수명`, `파일명`)
- **Directory Structure:** 트리 코드 블록 + 줄마다 주석
- **Getting Started:** 사전 준비물 → 클론 → 설정(키는 `.env`, 커밋 금지) → 실행
- **Troubleshooting:** 문제 → 원인 → 해결. 아직 못 고친 것은 숨기지 말고 '남은 과제'로 적습니다.

### 6. 맺음말

```html
---

<div align="center">

{프로젝트별 한 줄, 있을 때만}

<sub>Made by <a href="https://github.com/HwangJuseok">황주석 (HwangJuseok)</a> · <a href="https://github.com/HwangJuseok?tab=repositories">다른 프로젝트 보기</a></sub>

</div>
```

### 7. 하지 말 것

- API 키·토큰·비밀번호를 README, 예시 코드, 가이드 문서에 실제 값으로 적지 않습니다. 일부를 가린 값도 실제 앞자리를 쓰지 않습니다.
- 사용자 확인 없이 기존 설명·스크린샷·배지를 지우지 않습니다.

### 8. 프로필 README와 맞추기

README의 한 줄 설명이나 대표 숫자(테스트 수, 데이터 수 등)가 바뀌면, 프로필 저장소 HwangJuseok/HwangJuseok의 카드도 고쳐야 한다고 작업 끝에 사용자에게 알려 줍니다. 카드는 그 저장소의 `scripts/build_assets.py`에서 만듭니다.
