# softspot studio — 종류별 쇼룸 v3 · BGM (local preview only · 2026-12-30)

`softspot studio` 상점 페이지를 **종류별(카테고리) 쇼룸 v3**로 로컬 개편한 버전.
(v1 16종 상점은 `work/softspot-store-v1-backup/`, v2 담백한 3단 쇼룸은 git 이력 `89970ff` + 워크트리 이전 상태에 있음.)
**아직 GitHub 푸시·배포는 하지 않음** (미리보기 확인 후 승인 시 배포).

## v3에서 바뀐 것
- **`열어 둔 것 / 만들어 둔 것들` 2단 → `종류별` 4개 섹션**으로 재편 (총 **20개**):
  | 섹션 | 카드 | 수 |
  |---|---|---|
  | `01 아이 · 배움` | 《왕초보 엄마표 영어 일주일 완성킷》 · 이야기 미술관 · 은서의 지구 역사 탐험 · 은서의 피아노 첫걸음 · 은서의 다국어 놀이터 · 스케치모음집 · 별빛 요정 요가 · 포켓몬 스티커북 · La Galerie de Candy | 9 |
  | `02 나 · 배움` | 데일리 모닝 CNN · 중국어 쉐도잉 · 조용한 문학 서재 | 3 |
  | `03 여행 · 생활` | 《Voyage》 · 오늘의 식탁 · 오이일기 · PT STUDIO · 태극권 연습 | 5 |
  | `04 놀이 · 취미` | K-POP 댄스 연습 · 크리스마스 타운 · 마음 쉼터 | 3 |
- **마지막 4개 제외**: 보이지 않는 구조를 보다 · 结构透镜 · Structure Lens · EP Quiet Afternoon · Kayla Kang — mywork.
- **새로 추가**: 별빛 요정 요가 (`yoga.webp`, v1 백업) · K-POP 댄스 연습 (`kpop.webp`, v1 백업) · 포켓몬 스티커북 (`stickerbook.webp`, 앱 첫 화면 캡처) · 데일리 모닝 CNN (`cnn.webp`, 라이브 캡처) · 중국어 쉐도잉 (`chinese.webp`, 라이브 쉐도잉 화면 캡처).
- **포켓몬 스티커북**은 다른 `직접 사용 중` 카드와 똑같이 조용한 라벨만 — 판매 버튼·가격·크몽 링크·무료 직링크 0.
- **크몽 6종 판매 카드** (실제 HTTP 200·제목·lowPrice 확인):

  | 카드 | 가격 표기 | 주 링크 (카드 전체가 stretched link) | 보조 링크 |
  |---|---|---|---|
  | 《Voyage》 | `29,000원~` | https://kmong.com/gig/1015056 | — |
  | 《왕초보 엄마표 영어 일주일 완성킷》 | `14,900원~` | https://kmong.com/gig/943630 | `판매 페이지 ↗` → https://little-steps-english-kit.vercel.app/?lang=ko |
  | 이야기 미술관 | `39,000원~` | https://kmong.com/gig/1015209 | — |
  | 은서의 지구 역사 탐험 | `29,000원~` | https://kmong.com/gig/1015318 | — |
  | 은서의 피아노 첫걸음 | `29,000원~` | https://kmong.com/gig/1016266 | — |
  | 오늘의 식탁 | `19,000원~` | https://kmong.com/gig/1016460 | — |

  각 카드 오른쪽에 조용한 `크몽에서 보기 ↗`. 나머지 14개는 링크 없이 누르면 확대 미리보기 모달.
  - `준비 중` 3 (스케치모음집 · 오이일기 · K-POP 댄스 연습) / `직접 사용 중` 11 (다국어 놀이터 · 별빛 요정 요가 · 포켓몬 스티커북 · La Galerie de Candy · 데일리 모닝 CNN · 중국어 쉐도잉 · 조용한 문학 서재 · PT STUDIO · 태극권 연습 · 크리스마스 타운 · 마음 쉼터).
- **BGM (`♫ BGM` 토글 — 헤더 오른쪽)** — YouTube 플레이리스트 `PLAFzZSF_Z9UY` (Quiet Afternoon Official EP, https://www.youtube.com/playlist?list=PLAFzZSF_Z9UY).
  - **기본 OFF**: 페이지 로드 때는 외부 요청 0건 · iframe 없음 · `aria-pressed="false"` · 라벨 `BGM`.
  - 처음 누를 때만 `https://www.youtube.com/iframe_api`를 지연 로드해 `youtube-nocookie.com` 호스트로 1×1 숨김 `YT.Player`를 만든다 (`list`, `listType: 'playlist'`, `playlist`, `loop: 1`, `autoplay: 1`).
  - 재생(PLAYING) → 버튼 `BGM 켜짐` · `aria-pressed="true"`. 다시 누르면 `pauseVideo()` → `BGM`. 또 누르면 `playVideo()`.
  - 실패(iframe_api 로드 실패·10초 타임아웃·플레이어 onError) 시 버튼은 OFF로 돌아가고 하단 토스트 `음악을 불러오지 못했어요. 유튜브에서 듣기 ↗`(플레이리스트 링크)가 뜬다.
  - 참고: 이 작업 호스트(데이터센터 IP)는 YouTube가 봇 확인("Sign in to confirm you're not a bot", error 150)을 걸어 실제 소리는 확인하지 못했다 — iframe 생성·파라미터·폴백은 실측, 재생/일시정지 상태 전환은 mock `YT.Player`로 검증. 일반 가정용 브라우저에서는 재생될 것으로 보이지만 **사용자 기기에서 한 번 확인 필요**.

## 톤·자산
- 문구 톤·로고·팔레트 유지: Warm Ivory `#FAF7F2` / `#F4EFEA` · Charcoal `#1C1B1A` · Dusty Lilac `#A894B5`, Option C 로고(21노드 S + 라일락 O) 헤더·푸터 인라인 SVG.
- 강한 세일즈 문구 0건(verify.py가 소스에서 차단). 카드 모양은 v2와 같은 썸네일(16:10) + 이름 + 한 줄 + (가격·크몽 링크 | 상태 라벨).
- 외부 URL은 Instagram · 크몽 6종 · 완성킷 판매 페이지 · YouTube 플레이리스트/iframe_api/youtube-nocookie 뿐. **github.io / pages.dev / netlify 0건**.
- `assets/shots/` 20장 WebP(960×600): 기존 15장 유지(`galerie` 포함) + `yoga·kpop`(v1 백업) + `stickerbook·cnn·chinese`(신규 캡처). 뺀 3장(`book·lens·mywork.webp`)과 Noto Sans SC 서브셋은 삭제(백업/git에 있음).
- `assets/fonts/notosanskr-subset.woff2` — 이 페이지에 나오는 366자 기준 재서브셋(48.8KB).

## 파일
- `index.html` — 생성 스크립트 `tmp/softspot_v3/build.py` (정적 마크업, 20개 카드 전부 HTML에 있음 · JS 없이도 보임)
- `styles.css` — 카테고리 섹션(`.shelf`, `.shelf--tint`), 카드(`.card`, `.card--sale` stretched link), 모달, 헤더 BGM 버튼, BGM 토스트
- `app.js` — 미리보기 모달 + BGM 토글(지연 로드 · 상태 전환 · 실패 폴백), 의존성 0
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
- 결과: **123 / 123 PASS** (`tmp/softspot_v3/verify_results.json`).
- 범위: Option C 경로·원 2곳 / 팔레트 / 외부 URL 화이트리스트·무료 직링크 0 / 톤 가드 / 4섹션·20카드 제목 순서 / 크몽 6종 200·제목·lowPrice / 완성킷 판매 페이지 200 / 플레이리스트 200 / 글리프 커버리지(토푸 0) / 콘솔 에러 0 · 로드 시 외부 요청 0 · 이미지 20/20 · 가로 넘침 0 (1440·820·390) / 판매 카드 전체 클릭 = 크몽 링크 · 완성킷 `판매 페이지 ↗` 별도 클릭 / 모달 열기·Esc·배경 클릭·모바일 탭 / BGM 기본 OFF·실제 클릭(iframe_api 지연 로드·플레이리스트 iframe 생성·실패 시 폴백 토스트)·mock 재생/일시정지/재개/에러 / 스크린샷 2장.
- 캡처: `downloads/softspot_v3_desktop_1230.png` (1440×3407 전체 페이지) · `downloads/softspot_v3_mobile_1230.png` (780×7104 = 390 CSS 폭 @2x 전체 페이지)

## 배포 (승인 후에만)
- 라이브: https://cc1825.github.io/softspot-studio/ · 저장소: https://github.com/cc1825/softspot-studio
- 아직 실행 안 함 (`git push origin main` + `git push origin main:gh-pages`). git HEAD는 `89970ff` 그대로, 워킹트리 변경만 있음.
- 되돌리기: `git checkout -- . && git clean -fd` (또는 v1 복원 `rm -rf work/softspot-store && cp -a work/softspot-store-v1-backup work/softspot-store`).
