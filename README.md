# softspot studio — 종류별 쇼룸 v3 · 유튜브 미니 플레이어 (2026-12-30 · 12-31 갱신)

`softspot studio` 상점 페이지를 **종류별(카테고리) 쇼룸 v3 + 플로팅 유튜브 미니 플레이어**로 개편한 버전.
(v1 16종 상점은 `work/softspot-store-v1-backup/`, v2 담백한 3단 쇼룸은 git 이력 `89970ff` + 워크트리 이전 상태에 있음.)

## 2026-12-31 반영분 (크몽 신규 5종 링크 연결 · 데스크톱 상세 모달 정리)
### 1) 크몽 신규 5종(12-31 15:55~16:00 CST 승인) — `더 보기 ↗` 링크 연결 · 연결 카드 6 → **11 / 20**
| 카드 | 카드 상태 표기 | 모달 링크 | 크몽 제목 · 최저가 (HTTP 200 확인) |
|---|---|---|---|
| 스케치모음집 | `• 직접 사용 중` | https://kmong.com/gig/1025656 | 스케치모음집 - 아이 그림 성장 갤러리 웹앱 제작 · 19,000원~ |
| 오이일기 | `• 직접 사용 중` | https://kmong.com/gig/1025725 | 오이일기 - AI 친구가 댓글 다는 일기장 웹앱 제작 · 19,000원~ |
| K-POP 댄스 연습 | `• 직접 사용 중` | https://kmong.com/gig/1025810 | 거울모드 댄스 연습 웹앱 - 2분할 녹화 따라하기 · 29,000원~ |
| 태극권 연습 | `• 직접 사용 중` | https://kmong.com/gig/1025876 | 태극권 연습 웹앱 - 24식 가이드 2분할 녹화 · 29,000원~ |
| PT STUDIO | `• 직접 사용 중` | https://kmong.com/gig/1025979 | PT STUDIO - 3D 코치 홈트 루틴 웹앱 제작 · 29,000원~ |

- 기존 판매 6종(완성킷·미술관·지구 역사·피아노·Voyage·오늘의 식탁) 링크·가격·`판매 중` 표기는 그대로. 새 5종은 브리프대로 **`직접 사용 중` 상태·가격 표기 없음**만 유지하고, `data-href`만 추가(카드 외형·바깥 그리드의 `더 보기 →`는 변화 없음). 모달 안쪽에만 `더 보기 ↗` 버튼이 생김(가격 줄 없이 오른쪽 정렬).
- `data-href` 11개 전부 실제 HTTP 200 · `<title>` · `lowPrice`(19000/19000/29000/29000/29000) · `firstApprovedDateTime` 확인.

### 2) 데스크톱 상세 모달 — 2단 레이아웃으로 정리 (겹침/잘림 수정)
- 재현: `2134e91`의 `max-height:50dvh` 미디어 + 세로 1단 카드가 1440×900에선 829px로 겨우 들어가지만, 실제 노트북 창(1280×720·1366×768 등, 브라우저 안쪽 높이 610~660)에선 카드가 넘쳐 **하단 `더 보기 ↗` 버튼이 카드 경계에 잘려 보였고**, `max-height`가 걸릴 때 16:10 미디어가 가로로 줄어 **오른쪽에 빈 기둥(gutter)**이 생겼음. 1440×900에서도 미디어가 720px만 차지하고 80px 빈칸이 있었음 → 점·화살표가 카드가 아닌 이미지 폭 기준으로 놓여 하단 버튼 줄과 어긋나 보임.
- 수정: `@media (min-width:760px) and (orientation:landscape)`에서만 `.modal-card`를 **2단 그리드**(`minmax(0,1.22fr) minmax(0,1fr)`, 최대 폭 1080px)로. 왼쪽 = 16:10 미디어가 **열 폭을 꽉 채우고 세로 가운데 정렬**(`.carousel`이 16:10 박스, 높이 `aspect-ratio`; 남는 높이는 위아래 같은 두께의 ivory-2 매트), 오른쪽 = 상세 본문(`max-height:calc(100dvh - 28px)` 안에서만 스크롤, `더 보기 ↗` 줄은 `margin-top:auto`로 바닥 고정). 카드 높이 414px(1440×900) → 610px 높이 창에서도 통째로 보임.
- 캐러셀 화살표·점·`1 / N` 카운터는 `#mCarousel` 안으로 옮겨 **이미지 박스 기준**으로 절대배치(모바일 1단에선 기존과 동일). 세로(iPad 820×1180 등)와 ≤700px 모바일은 기존 1단 배치 그대로.
- 내용·디자인 토큰·카피·이미지·BGM 미니 플레이어·`은서` 0건·이메일 `softspotstudio.kr@gmail.com` 변경 없음.

### 검증 (`verify.py` 갱신 → **165 / 165 PASS**)
- 신규: 11/20 카드 `data-href` 매핑(6 판매 + 5 신규), 신규 5장 카드가 `직접 사용 중`·가격 없음·`data-shop` 없음 유지, 모달 20개 전부 2단·16:10 미디어·카드/본문 잘림 없음·`더 보기 ↗` 버튼이 카드와 뷰포트 안에 온전히·점과 액션 줄 비겹침, **짧은 노트북 창 1280×620**에서 샘플 5개 모달 fits, 신규 링크 모달 스크린샷 2장.
- 스크린샷: `downloads/softspot_v3_desktop_1231.png`(1440 전체) · `downloads/softspot_v3_mobile_1231.png`(390 @2x 전체) · `downloads/softspot_modal_carousel_desktop_1231.png`(이야기 미술관 모달) · `downloads/softspot_modal_newlink_desktop_1231.png`(스케치모음집 모달 · `더 보기 ↗`) · `downloads/softspot_modal_carousel_mobile_1231.png` · `downloads/softspot_modal_newlink_mobile_1231.png`(오이일기 모달 · `더 보기 ↗`).

## 2026-12-30 저녁 반영분 (아이 이름 빼기 · 20개 상세 모달 캐러셀 · '더 보기' 통일)
### 1) 아이 이름 빼기 — 공개 페이지 `은서` 10곳 → 0건
- `은서의 지구 역사 탐험` → **`지구 역사 탐험`**, `은서의 피아노 첫걸음` → **`피아노 첫걸음`**, `은서의 다국어 놀이터` → **`다국어 놀이터`** (카드 제목), 모달 메모 `은서가 …` → **`아이가 …`**, `La Galerie de Candy` 한 줄 `은서의 3D 개인전` → **`아이의 3D 개인전`**. 카드 제목 `La Galerie de Candy` 자체는 그대로.
- 그림 안에 비치던 `은서`·`Candy` 표기도 새 캡처에서 가려 교체: 미술관 `아이 시점`, 다국어 `다국어 놀이터`·`안녕, 아이!`, 개인전 `아이`. 기존 `multilingual.webp`·`galerie.webp`·`history.webp`(이름이 찍혀 있던 커버)도 새 컷으로 교체.
- verify.py: `index.html`에 `은서` 0건 검사 추가.

### 2) 상세 모달 캐러셀 — 20개 카드 전부
- 20개 카드 모두 탭 → **상세 모달 먼저**. 판매 6개도 카드 본문 클릭 시 크몽으로 바로 이동하지 않음(stretched link 제거). 외부 링크는 모달 안쪽에만.
- 바깥 카드 하단은 20개 모두 **왼쪽 = 가격(판매 6) 또는 `• 직접 사용 중`(사용 14), 오른쪽 = `더 보기 →`** 로 통일. 바깥 그리드에서 `크몽에서 보기` · `판매 페이지` 링크 제거.
- 모달 이미지 캐러셀(앱별 2~4장 · 960×600 WebP): 좌우 화살표 `<` `>` · 하단 점 인디케이터 · `1 / 4` 카운터 · 모바일 가로 스와이프(`scroll-snap-type: x mandatory`) · 키보드 `←`/`→` · 점 클릭 이동. 첫 슬라이드부터 열림(instant reset).
- 상세 설명: 앱 소개 2문장 + **주요 기능 3~4개** + 상태(`판매 중` / `직접 사용 중`) + 판매 6종은 가격과 **`더 보기 ↗`** 버튼(각 크몽 gig 새 창, `aria-label`에 "크몽 상품 페이지로 이동 (새 창)"), 완성킷은 **`판매 페이지 ↗`** 보조 버튼. 사용 카드 14개(포켓몬 스티커북 포함)는 가격·외부 링크 0.
- 카드 데이터는 `data-title · data-line · data-status · data-status-label · data-price · data-href · data-shop · data-imgs · data-intro · data-features` 속성.
- 대표 컷 교체: **이야기 미술관** = 마티스 《춤》이 크게 걸린 밝은 전시실(춤추는 색깔의 방), **다국어 놀이터** = 《비밀의 화원》 명작 챕터북 읽기 페이지. 추가 컷: 미술관 눈빛의 방(보티첼리·모나리자) / 파도와 산수의 방(호쿠사이) / 밤빛 축제의 방(르누아르·드가), 다국어 놀이터 명작 챕터북 서가·목차·2쪽. 그 밖의 앱은 기존 커버(가장 매력적인 장면) 유지 + 새 서브 화면 추가.
- `assets/shots/` **66장** WebP 960×600(커버 20 + 추가 46) · 약 2.2MB. `assets/fonts/notosanskr-subset.woff2` 471자(60.5KB) 재서브셋.
- verify.py 갱신 → **149 / 149 PASS**. 스크린샷: `downloads/softspot_modal_carousel_desktop_1230.png`(이야기 미술관 모달, 1440×900) · `downloads/softspot_modal_carousel_mobile_1230.png`(모바일 390 별빛 요정 요가 모달, 780×1688).

## 2026-12-30 오후 반영분 (미니 플레이어 · 제목 · 이메일 · 상태 · PT STUDIO)
- **BGM — 숨긴 1×1 `YT.Player` → 플로팅 유튜브 미니 플레이어(A안)**:
  - **기본 닫힘**: `<aside class="bgm-mini" id="bgmMini" ... hidden>`, 페이지 로드 때 외부 요청 0건 · iframe 없음 · `♫ BGM` 버튼 `aria-pressed="false"` · 라벨 `BGM`.
  - **`♫ BGM` 클릭 시**: 화면 **오른쪽 아래**에 300px 너비의 작은 카드가 열리고(모바일 `<=520px`에선 `left/right:12px` + `env(safe-area-inset-bottom)` 하단 바), 안에 표준 YouTube embed iframe을 **즉시 삽입**:
    `https://www.youtube-nocookie.com/embed/videoseries?list=PLAFzZSF_Z9UY&playsinline=1&rel=0&modestbranding=1` · `allow="autoplay; encrypted-media; picture-in-picture"` · `allowfullscreen`.
  - **상단 바**: 라일락 점 + `Quiet Afternoon · Playlist` + `↗`(유튜브 플레이리스트 새 창, embed가 막힐 때의 안내를 겸함) + `×` 닫기(`#bgmMiniClose`).
  - **닫기**: `×` 또는 `♫ BGM` 다시 클릭 → iframe을 DOM에서 제거(소리 확실히 중지) · 카드 닫힘 · 버튼 OFF(`BGM`). ♫ BGM을 다시 누르면 새 iframe으로 재열림.
  - 기존 `iframe_api` 지연 로드 · 1×1 숨김 플레이어 · 폴백 토스트(`#bgmNote`)·`#bgmPlayer`·`.bgm-note`/`.bgm-player`/`.is-loading` CSS는 전부 삭제(중복 코드 0).
  - 참고: 브리프의 iframe `src`를 그대로 써서 `autoplay=1`은 붙이지 않았다 — 클릭하면 플레이어가 열리고, 유튜브 플레이어의 재생 버튼을 누르면 재생된다(아이폰 사파리에서도 사용자 탭이라 재생 가능). 클릭 즉시 자동 재생을 원하면 `app.js`의 `EMBED_SRC` 끝에 `&autoplay=1`만 붙이면 된다.
- **제목 꺾쇠 괄호 제거**: `《왕초보 엄마표 영어 일주일 완성킷》` → `왕초보 엄마표 영어 일주일 완성킷` · `《Voyage》` → `Voyage` (카드 제목 + `aria-label` + verify). 문학 서재 모달 메모의 책 제목 `《월든》《면도날》`은 그대로.
- **이메일 변경**: `kaylakang2323@gmail.com` → **`softspotstudio.kr@gmail.com`** (헤더·푸터 `mailto:` + 표시 텍스트 4곳, verify 포함).
- **상태 표시 통일**: `준비 중` 3개(스케치모음집 · 오이일기 · K-POP 댄스 연습) → 모두 **`직접 사용 중`** (`is-use`, `data-status="use"`, 모달 메모도 "직접 쓰고 있어요."로). 이제 20개 카드 전부 `직접 사용 중`(판매 카드 6 + 사용 카드 14), `준비 중`·`is-prep` CSS 삭제.
- **PT STUDIO 한 줄**: `노션 루틴 기반 PT 코치` → **`근막 운동 · 신체 해부 애니메이션 PT 코치`** (카드 `card-line` + 모달 `data-line`/`data-note`, `노션` 표현 제거).
- `assets/fonts/notosanskr-subset.woff2` — 새 문구 기준 363자 재서브셋(48.2KB).

## v3에서 바뀐 것
- **`열어 둔 것 / 만들어 둔 것들` 2단 → `종류별` 4개 섹션**으로 재편 (총 **20개**):
  | 섹션 | 카드 | 수 |
  |---|---|---|
  | `01 아이 · 배움` | 왕초보 엄마표 영어 일주일 완성킷 · 이야기 미술관 · 지구 역사 탐험 · 피아노 첫걸음 · 다국어 놀이터 · 스케치모음집 · 별빛 요정 요가 · 포켓몬 스티커북 · La Galerie de Candy | 9 |
  | `02 나 · 배움` | 데일리 모닝 CNN · 중국어 쉐도잉 · 조용한 문학 서재 | 3 |
  | `03 여행 · 생활` | Voyage · 오늘의 식탁 · 오이일기 · PT STUDIO · 태극권 연습 | 5 |
  | `04 놀이 · 취미` | K-POP 댄스 연습 · 크리스마스 타운 · 마음 쉼터 | 3 |
- **마지막 4개 제외**: 보이지 않는 구조를 보다 · 结构透镜 · Structure Lens · EP Quiet Afternoon · Kayla Kang — mywork.
- **새로 추가**: 별빛 요정 요가 (`yoga.webp`, v1 백업) · K-POP 댄스 연습 (`kpop.webp`, v1 백업) · 포켓몬 스티커북 (`stickerbook.webp`, 앱 첫 화면 캡처) · 데일리 모닝 CNN (`cnn.webp`, 라이브 캡처) · 중국어 쉐도잉 (`chinese.webp`, 라이브 쉐도잉 화면 캡처).
- **포켓몬 스티커북**은 다른 `직접 사용 중` 카드와 똑같이 조용한 라벨만 — 판매 버튼·가격·크몽 링크·무료 직링크 0.
- **크몽 6종 판매 카드** (실제 HTTP 200·제목·lowPrice 확인):

  | 카드 | 가격 표기 | 주 링크 (카드 전체가 stretched link) | 보조 링크 |
  |---|---|---|---|
  | Voyage | `29,000원~` | https://kmong.com/gig/1015056 | — |
  | 왕초보 엄마표 영어 일주일 완성킷 | `14,900원~` | https://kmong.com/gig/943630 | `판매 페이지 ↗` → https://little-steps-english-kit.vercel.app/?lang=ko |
  | 이야기 미술관 | `39,000원~` | https://kmong.com/gig/1015209 | — |
  | 지구 역사 탐험 | `29,000원~` | https://kmong.com/gig/1015318 | — |
  | 피아노 첫걸음 | `29,000원~` | https://kmong.com/gig/1016266 | — |
  | 오늘의 식탁 | `19,000원~` | https://kmong.com/gig/1016460 | — |

  각 카드 오른쪽에 조용한 `더 보기 →`(2026-12-30 저녁 통일 — 20개 모두 누르면 상세 캐러셀 모달).
  - 상태 라벨: **14개 전부 `직접 사용 중`** (다국어 놀이터 · 스케치모음집 · 별빛 요정 요가 · 포켓몬 스티커북 · La Galerie de Candy · 데일리 모닝 CNN · 중국어 쉐도잉 · 조용한 문학 서재 · 오이일기 · PT STUDIO · 태극권 연습 · K-POP 댄스 연습 · 크리스마스 타운 · 마음 쉼터).

## 톤·자산
- 문구 톤·로고·팔레트 유지: Warm Ivory `#FAF7F2` / `#F4EFEA` · Charcoal `#1C1B1A` · Dusty Lilac `#A894B5`, Option C 로고(21노드 S + 라일락 O) 헤더·푸터 인라인 SVG.
- 강한 세일즈 문구 0건(verify.py가 소스에서 차단). 카드 모양은 v2와 같은 썸네일(16:10) + 이름 + 한 줄 + (가격·크몽 링크 | 상태 라벨).
- 외부 URL은 Instagram · 크몽 11종(판매 6 + 신규 5, 12-31) · 완성킷 판매 페이지 · YouTube 플레이리스트 링크 · `youtube-nocookie.com` embed src 뿐. **github.io / pages.dev / netlify 0건**. 메일은 `softspotstudio.kr@gmail.com` 뿐.
- `assets/shots/` 20장 WebP(960×600): 기존 15장 유지(`galerie` 포함) + `yoga·kpop`(v1 백업) + `stickerbook·cnn·chinese`(신규 캡처). 뺀 3장(`book·lens·mywork.webp`)과 Noto Sans SC 서브셋은 삭제(백업/git에 있음).
- `assets/fonts/notosanskr-subset.woff2` — 이 페이지에 나오는 363자 기준 재서브셋(48.2KB).

## 파일
- `index.html` — 정적 마크업(20개 카드 전부 HTML에 있음 · JS 없이도 보임). 카드 속성: `data-title · data-line · data-status · data-status-label · data-price · data-href · data-shop · data-imgs · data-intro · data-features`. 초기본 생성 스크립트는 `tmp/softspot_v3/build.py`(이후 수정은 index.html 직접 반영).
- `styles.css` — 카테고리 섹션(`.shelf`, `.shelf--tint`), 카드(`.card`, `.card--sale` 가격 표시), 상세 모달 + 캐러셀(`.carousel-track`, `.carousel-slide`, `.carousel-nav`, `.carousel-dots`, `.modal-feats`, `.modal-action`, `.modal-btn`), 헤더 BGM 버튼, 플로팅 미니 플레이어(`.bgm-mini` · `@media (max-width:520px)` 하단 바)
- `app.js` — 상세 모달(캐러셀 빌드·화살표/점/키보드/스크롤 동기화·포커스 트랩) + BGM 미니 플레이어(iframe 삽입/제거 토글), 의존성 0
- `verify.py` — 로컬 Playwright 검증 + 스크린샷 캡처

## 미리보기
```
cd work/softspot-store && python3 -m http.server 8798
# http://127.0.0.1:8798/
```

## 검증
```
export LD_LIBRARY_PATH=/workspace/.libs/usr/lib/x86_64-linux-gnu:/workspace/.libs/nspr/usr/lib/x86_64-linux-gnu:/workspace/.libs/nss/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/usr/lib/x86_64-linux-gnu:/workspace/.libs/deps/lib/x86_64-linux-gnu
python3 work/softspot-store/verify.py
```
- 결과: **165 / 165 PASS** (`tmp/softspot_v3/verify_results.json`). (12-30 149개 + 12-31 추가 16개)
- 범위: Option C 경로·원 2곳 / 팔레트 / 외부 URL 화이트리스트·무료 직링크 0 / `은서` 0건 / 이메일 4곳 / 톤 가드 / 4섹션·20카드 제목 / 20개 카드 `더 보기` + 캐러셀 2~4장 + 소개·주요 기능 3~4 / 판매 6종 data-href·data-price·data-shop / **상세 모달 20개 전부**: 제목·문구·기능·상태·슬라이드 전부 로드·`1 / N`·점·16:10·scroll-snap·첫 슬라이드에서 열림 / 화살표·점·키보드 ←→ 이동 / 판매 모달 `더 보기 ↗`(크몽 새 창)·완성킷 `판매 페이지 ↗` / 사용 모달 액션 숨김 / Esc·배경 클릭·모바일 탭 / 크몽 6종 200·lowPrice / 완성킷 판매 페이지 200 / 글리프 커버리지(토푸 0) / 콘솔 에러 0 · 로드 시 외부 요청 0 · 이미지 20/20 · 가로 넘침 0(1440·820·390) / 모바일 모달 캐러셀 스크롤 → `2 / 4` / **BGM** 기본 OFF·미니 플레이어 hidden·클릭 시 embed iframe 1개·300px·16:9·닫기 시 제거 / 스크린샷 4장.
- 캡처: `downloads/softspot_v3_desktop_1230.png` (1440 전체 페이지) · `downloads/softspot_v3_mobile_1230.png` (390 CSS 폭 @2x 전체 페이지) · `downloads/softspot_modal_carousel_desktop_1230.png` · `downloads/softspot_modal_carousel_mobile_1230.png`

## 배포
- 라이브: https://cc1825.github.io/softspot-studio/ · 저장소: https://github.com/cc1825/softspot-studio (GitHub Pages · `gh-pages` 브랜치)
- `main`·`gh-pages` 푸시 → Pages `built` 확인 → 라이브 스모크(이메일·제목·상태·PT STUDIO·미니 플레이어 열기/닫기·스크린샷) 완료.
- 되돌리기: 이전 커밋 `ac3ea10`(v3 초기), v1 복원은 `rm -rf work/softspot-store && cp -a work/softspot-store-v1-backup work/softspot-store`.
