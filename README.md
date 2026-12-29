# softspot studio — 디지털 상점 (brand storefront)

`softspot studio`의 디지털 도구 16종을 한 곳에서 보여 주고, 사고, 묻는 정적 스토어프론트.
기존 `work/kayla-studio/` · `cc1825/studio`는 건드리지 않고 새로 만든 폴더다.

## 파일
- `index.html` — 페이지 골격 (헤더 · 히어로 · 진열대 · 패스 · 소개 · 푸터 · 상세 시트)
- `styles.css` — Warm Ivory `#FAF7F2` / Cream `#F3EEE6` 바탕, Charcoal `#23211F` 구조, Stone `#7C766E`·`#E7E1D8`, Dusty Lilac `#A894B5`·`#8F799E` 포인트
- `catalog.js` — 16개 도구 데이터 (KR/EN 문구 · 스크린샷 · 상태 · 가격/크몽 3단 · 크몽 번호)
- `app.js` — KR/EN 전환(저장) · 카테고리 필터 · 상세 시트(포커스 트랩 · Esc · 배경 클릭) · 이메일 복사 + 토스트
- `assets/shots/` — 실제 앱 화면 WebP 21장 (960×600, 원본은 `work/kayla-studio/assets/` · `downloads/` · `work/kidsyoga/preview/` 에서 복사/변환만 함)
- `assets/fonts/` — 자체 호스팅 woff2: Quicksand(라틴, OFL) · Noto Sans KR VF 서브셋(한글 490자, OFL) · Cormorant Italic(OFL)
- `assets/favicon.svg` — S+O 심볼
- `verify.py` — 로컬 Playwright 검증 + 스크린샷 캡처 (아래)
- `README.md` — 이 문서

## 디자인 기준 (Notion `softspot — Brand Identity & Brand Introduction` §10.4 · §10.1–10.2)
- 워드마크: 소문자 **softspot** (600) + **studio** (300), 부드러운 기하학 산세리프(Quicksand). 상단·히어로 키커·푸터·title/meta 모두 `softspot studio`.
- 심볼: 유기적 곡선 **S** + 독립된 원형 **O** 점(라일락 `#A894B5`). 헤더 31px·파비콘에서도 S/O가 읽힘.
- 컬러 비율: 아이보리/크림 바탕 → 차콜·스톤 구조 → 라일락은 점·상태 표시·호버·한 줄 강조에만 소량.
- 말투: 짧고 담백, 과장·감탄·"무자극/힐링" 클리셰 없음(검증 스크립트가 소스에서 차단). B2B `Structure Lens` · `브런치북`은 싣지 않음.
- 푸터: `Curated & built by Kayla Kang` + `kaylakang2323@gmail.com` 복사 버튼.

## 진열대 (16종)
| 선반 | 수 | 도구 |
|---|---|---|
| BABY / KIDS | 7 | 이야기 미술관 · 지구 역사 탐험 · 피아노 첫걸음 · 왕초보 엄마표 영어 일주일 완성킷 · 다국어 놀이터 · 별빛 요정 요가 · 스케치모음집 |
| LIVING | 5 | 오늘의 식탁 · 《Voyage》 · 오이일기 · 마음쉼터 · 크리스마스 타운 |
| PLAY / MEDIA | 4 | K-POP 댄스 연습 · 태극권 연습 · 운동 PT 코치 · 문학 서재 |

상태(2026-12-29 기준 실제 사실만):
- **판매 중** 1 — 엄마표 영어 완성킷: 자사몰 14,900원(`https://little-steps-english-kit.vercel.app/?lang=ko`), 크몽 #943630 24,000원.
- **크몽 심사 중** 5 — 오늘 제출한 3단 가격 그대로: 《Voyage》 #1015056 29,000/59,000/99,000원 · 《이야기 미술관》 #1015209 39,000/89,000/179,000원 · 《지구 역사 탐험》 #1015318 29,000/69,000/129,000원 · 《피아노 첫걸음》 #1016266 29,000/49,000/89,000원 · 《오늘의 식탁》 #1016460 19,000/39,000/69,000원. → 상세 시트에서 3단 구성 + `이메일 문의하기`(mailto, 제목 `[도구명] 문의`).
- **판매 준비 중** 10 — 가격/판매처 없음. 상세 시트에 안내 문구 + 이메일 문의만.
- 어떤 카드에도 무료 `github.io` 직링크 없음. 외부 링크는 위 자사몰 하나뿐.

## 미리보기
```
cd work/softspot-store && python3 -m http.server 8798
# 브라우저에서 http://127.0.0.1:8798/
```
빌드 없음 · 외부 요청 0건(폰트·이미지 모두 로컬) · API 키 없음. `index.html`을 파일로 바로 열어도 동작.

## 배포
- 라이브: https://cc1825.github.io/softspot-studio/
- 저장소: https://github.com/cc1825/softspot-studio (`main` = 배포 소스, `gh-pages` = 동일 내용 미러)
- 순수 정적 파일이라 저장소 루트를 그대로 GitHub Pages / Vercel / Netlify 어디든 올리면 됩니다. (루트에 `index.html`·`.nojekyll`이 있으므로 별도 빌드 설정 불필요.)
- 수정 배포: `git push origin main` + `git push origin main:gh-pages`

## 검증
```
export LD_LIBRARY_PATH=/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/nspr/usr/lib/x86_64-linux-gnu:/workspace/.libs/nss/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/lib/x86_64-linux-gnu
python3 work/softspot-store/verify.py
```
- 결과: **79 / 79 PASS** (결과 JSON: `tmp/softspot_work/verify_results.json`).
- 범위: 소스 가드(직링크·금지 표현·외부 요청·에셋 존재) / 카탈로그 사실(수량·크몽 번호·3단 가격) / KR/EN 전환·저장 / 필터 7·5·4 / 16개 상세 시트 전수 / 이미지 로드·콘솔 0·404 0 / 390×844 · 820×1180 · 1280×800 가로 넘침 0 / 이메일 복사 + 토스트 / 스크린샷 3장.
- 캡처: `downloads/softspot_store_desktop_hero_1229.png` · `downloads/softspot_store_desktop_catalog_1229.png` · `downloads/softspot_store_mobile_1229.png`

## 이미지 출처 (원본 불변, WebP 복사본만)
- `work/kayla-studio/assets/*.webp` → museum · history · piano · kit · multilingual · sketchbook · table · voyage · diary · shelter · town · taichi · workout · library
- `work/kidsyoga/preview/live2-home-desktop-1280x800.png` → yoga / `live-final-play-1920.png` → yoga-play
- `downloads/` → museum-storybook · museum-room (1280×800) · town-vista · K-POP 댄스 연습은 12-29 라이브 데스크톱 캡처(dark/light)
