/* softspot studio — catalogue data (plain JS, no build step)
   All copy is bilingual {ko, en}. Prices shown are the real tiers submitted to Kmong on 2026-12-29
   and the live shop price for the Mommy English kit. */

window.SOFTSPOT_CATALOG = {
  shelves: [
    { id: "kids",   no: "01", label: "BABY / KIDS",  desc: { ko: "아이의 호기심을 위한 선반", en: "For small, curious hands" } },
    { id: "living", no: "02", label: "LIVING",       desc: { ko: "매일의 식탁과 집을 위한 선반", en: "For the table, the home and every day" } },
    { id: "play",   no: "03", label: "PLAY / MEDIA", desc: { ko: "몸과 취향을 위한 선반", en: "For body, practice and taste" } }
  ],

  items: [
    /* ───────────────────────────── BABY / KIDS ───────────────────────────── */
    {
      id: "museum",
      cat: "kids",
      shot: "assets/shots/museum.webp",
      shots: ["assets/shots/museum.webp", "assets/shots/museum-storybook.webp", "assets/shots/museum-room.webp"],
      status: "review",
      ref: "크몽 #1015209",
      from: { ko: "39,000원~", en: "from ₩39,000" },
      mailName: { ko: "이야기 미술관", en: "Story Museum" },
      ko: {
        name: "이야기 미술관",
        sub: "3D 명화 미술관 · 25실 · 125점",
        blurb: "아이와 그림을 보며 이야기짓기 놀이를 하는 3D 명화 미술관.",
        desc: "다섯 개의 뿌리관, 스물다섯 개의 방에 명화 125점이 걸려 있습니다. 방에 들어서면 도슨트가 왜 유명한지 서너 문장으로 이야기해 주고, 아이에게 건네는 관찰 질문과 놀이가 함께 있어요. 아이의 캐릭터로 미술관을 걷고, 궁금한 그림은 이야기로 녹음해 남길 수 있습니다. 꽃과 둔황 특별전도 열려 있어요.",
        comfort: "그림을 “봐라” 하고 끝내지 않습니다. 방마다 무슨 이야기를 나누면 좋을지가 준비되어 있어서, 미술을 잘 모르는 어른도 아이와 30분을 채울 수 있어요.",
        includes: [
          "5대 뿌리관 25실 · 125점 (관당 5실·25점)",
          "방마다 어른용 도슨트 해설 + 아이용 관찰 질문·놀이",
          "움직이는 그림 · 이야기 녹음 · 아이 캐릭터",
          "꽃과 둔황 특별전",
          "관람 가이드 PDF (Standard 포함)"
        ]
      },
      en: {
        name: "Story Museum",
        sub: "3D art museum · 25 rooms · 125 works",
        blurb: "A 3D art museum where a child and a grown-up make up stories about paintings.",
        desc: "Twenty-five rooms across five root galleries hold 125 masterworks. Enter a room and a docent says in three or four sentences why the work is famous, then hands you a question and a small game for the child. Walk as your own character, record stories about the paintings you love, and visit the flower and Dunhuang special exhibitions.",
        comfort: "It never stops at “look at this”. Every room is ready with something to talk about, so even a grown-up who knows little about art can fill half an hour with a child.",
        includes: [
          "5 root galleries · 25 rooms · 125 works (5 rooms, 25 works per gallery)",
          "Grown-up docent notes + child-sized questions and games in every room",
          "Moving paintings · recorded stories · a personal character",
          "Flower and Dunhuang special exhibitions",
          "Visitor guide PDF (included in Standard)"
        ]
      },
      tiers: [
        { name: "Standard", price: { ko: "39,000원", en: "₩39,000" }, note: { ko: "3D 미술관 링크 · 아이 이름·응원 문구 맞춤 · 관람 가이드 PDF", en: "Museum link · child’s name & cheer message · visitor guide PDF" } },
        { name: "Deluxe", price: { ko: "89,000원", en: "₩89,000" }, note: { ko: "아이 그림 10~15점 추가 전시 · 맞춤 개인전 포털 · 방명록", en: "10–15 of your child’s drawings · personal exhibition portal · guestbook" } },
        { name: "Premium", price: { ko: "179,000원", en: "₩179,000" }, note: { ko: "가족·기관 전용 주제관(그림·퀴즈 커스텀) · 전용 링크", en: "Custom family or classroom gallery (works & quizzes) · dedicated link" } }
      ]
    },

    {
      id: "history",
      cat: "kids",
      shot: "assets/shots/history.webp",
      shots: ["assets/shots/history.webp"],
      status: "review",
      ref: "크몽 #1015318",
      from: { ko: "29,000원~", en: "from ₩29,000" },
      mailName: { ko: "지구 역사 탐험", en: "Earth History Explorer" },
      ko: {
        name: "지구 역사 탐험",
        sub: "인터랙티브 지구본 · 한국사 · 세계사",
        blurb: "5억 년 지구를 손끝으로 돌려 보는 인터랙티브 지구본.",
        desc: "실제 연구 데이터(판구조·빙하기·해안선)로 만든 지구본을 돌려 보며 지구의 역사를 따라갑니다. 지구의 역사 · 한국사 · 세계사 · 살아있는 지구 네 탭에 시대 칩, 단면도, 읽어 주기, 역사 탐험 트레저 카드 48종이 함께 있어요.",
        comfort: "연도와 지명을 외우기 전에 “이 땅이 이렇게 생겨났구나”를 눈으로 먼저 봅니다. 시대를 고르면 지구본과 설명이 함께 움직여, 다음 질문이 아이 입에서 나와요.",
        includes: [
          "지구의 역사 · 한국사 · 세계사 · 살아있는 지구 4탭",
          "판구조 · 지형 · 빙하기를 실제 과학 데이터로",
          "시대 칩 · 단면도 · 읽어 주기",
          "역사 탐험 트레저 카드 48종",
          "부모님 활용 가이드 PDF (Standard 포함)"
        ]
      },
      en: {
        name: "Earth History Explorer",
        sub: "Interactive globe · Korean & world history",
        blurb: "An interactive globe you turn with your fingertips to follow the history of Earth.",
        desc: "Built from real research data — plate tectonics, ice ages, coastlines — the globe lets you follow Earth’s history by hand. Four tabs for Earth’s history, Korean history, world history and living Earth, with an era chip row, cross-sections, read-aloud and 48 history treasure cards.",
        comfort: "Before memorising dates, a child sees how this land came to be. Choose an era and the globe turns with the story, so the next question comes from the child.",
        includes: [
          "4 tabs: Earth history · Korean history · world history · living Earth",
          "Plate tectonics, terrain and ice ages from real scientific data",
          "Era chips · cross-sections · read-aloud",
          "48 history treasure cards",
          "Parent guide PDF (included in Standard)"
        ]
      },
      tiers: [
        { name: "Standard", price: { ko: "29,000원", en: "₩29,000" }, note: { ko: "기본 지구본 · 한국사·세계사 · 트레저 카드 48종 · 부모님 가이드 PDF", en: "Globe · Korean & world history · 48 treasure cards · parent guide PDF" } },
        { name: "Deluxe", price: { ko: "69,000원", en: "₩69,000" }, note: { ko: "아이 나이·관심 주제 맞춤 설명 · 퀴즈 10문항 추가", en: "Tuned to your child’s age & interests · 10 extra quiz questions" } },
        { name: "Premium", price: { ko: "129,000원", en: "₩129,000" }, note: { ko: "가족 여행지·학교 과정 연동 맞춤 탐험 코스 · 전용 링크", en: "Custom exploration route (family trips or school curriculum) · dedicated link" } }
      ]
    },

    {
      id: "piano",
      cat: "kids",
      shot: "assets/shots/piano.webp",
      shots: ["assets/shots/piano.webp"],
      status: "review",
      ref: "크몽 #1016266",
      from: { ko: "29,000원~", en: "from ₩29,000" },
      mailName: { ko: "피아노 첫걸음", en: "First Piano" },
      ko: {
        name: "피아노 첫걸음",
        sub: "14주 · 98일 · 어린이 피아노 입문",
        blurb: "악보를 처음 보는 아이를 위한 14주 피아노 입문 웹 킷.",
        desc: "홈 · 오늘의 수업 7단계 · 건반 탐색 · 학습 기록, 네 화면으로 14주(98일)를 차근차근 따라갑니다. 실제 인쇄용 표준 악보(높은음자리표·낮은음자리표), 그랜드 피아노로 녹음한 소리, 메트로놈, 저작권이 끝난 동요와 클래식 레퍼토리 10곡이 들어 있어요.",
        comfort: "오늘 할 것만 딱 알려 주니까, 피아노를 모르는 부모도 옆자리에 앉아 “같이 해 보자”를 할 수 있어요. 앱이 연주를 알아듣는 척하지 않고, 아이를 진짜 피아노 앞에 앉게 합니다.",
        includes: [
          "14주(98일) 커리큘럼 · 주차별 짧은 레퍼토리",
          "홈 · 오늘의 수업(7단계) · 건반 탐색 · 학습 기록",
          "표준 악보 · 그랜드 피아노 녹음 · 메트로놈",
          "부모님 입문 가이드 PDF (Standard 포함)",
          "아이 이름·응원 문구 맞춤 (Deluxe 이상)"
        ]
      },
      en: {
        name: "First Piano",
        sub: "14 weeks · 98 days · a child’s first piano",
        blurb: "A 14-week web kit for a child meeting sheet music for the first time.",
        desc: "Four screens — Home, Today’s lesson in seven steps, Keyboard and Practice log — lead through 14 weeks (98 days) one small step at a time. Real printed-sheet notation (treble and bass clefs), grand piano recordings, a metronome and ten public-domain children’s songs and classics.",
        comfort: "It tells you exactly what to do today, so a parent who has never played can sit beside the child and join in. The app never pretends to hear the playing — it gets the child to the real piano.",
        includes: [
          "14-week (98-day) curriculum · a short repertoire every week",
          "Home · Today’s lesson (7 steps) · Keyboard · Practice log",
          "Standard notation · grand piano recordings · metronome",
          "Parent guide PDF (included in Standard)",
          "Child’s name & cheer message (Deluxe and above)"
        ]
      },
      tiers: [
        { name: "Standard", price: { ko: "29,000원", en: "₩29,000" }, note: { ko: "14주(98일) 웹 학습 킷 링크 · 부모님 입문 가이드 PDF", en: "14-week (98 days) web kit link · parent guide PDF" } },
        { name: "Deluxe", price: { ko: "49,000원", en: "₩49,000" }, note: { ko: "아이 이름·응원 문구 맞춤 · 주차별 체크리스트 PDF", en: "Child’s name & cheer message · weekly checklist PDF" } },
        { name: "Premium", price: { ko: "89,000원", en: "₩89,000" }, note: { ko: "학원·방과후 교실용 커스텀 안내 페이지 · 전용 링크", en: "Custom class or after-school page · dedicated link" } }
      ]
    },

    {
      id: "kit",
      cat: "kids",
      shot: "assets/shots/kit.webp",
      shots: ["assets/shots/kit.webp"],
      status: "live",
      ref: "크몽 #943630",
      from: { ko: "14,900원", en: "₩14,900" },
      mailName: { ko: "엄마표 영어 완성킷", en: "Mommy English Kit" },
      link: "https://little-steps-english-kit.vercel.app/?lang=ko",
      ko: {
        name: "왕초보 엄마표 영어 일주일 완성킷",
        sub: "93페이지 PDF · 87개 상황 · 한·중판",
        blurb: "기상부터 잠자리까지 87개 상황을 담은 93페이지 엄마표 영어 PDF.",
        desc: "하루 중 실제로 쓰는 87개 장면을 ‘핵심 표현 → 챈트 → 패턴 변주 → 7일 미션 → 동작 단어장’으로 담았습니다. 검색·복사가 되는 투명 텍스트 레이어의 A4 93페이지 PDF이고, 한국어판과 중국어판이 있어요. 냉장고에 붙이는 치트시트 2장도 들어 있습니다.",
        comfort: "영어를 잘해야 시작할 수 있는 자료가 아닙니다. 오늘 아침, 오늘 목욕 시간, 오늘 잠자리에 딱 한 문장씩 — 아이보다 엄마 입에 먼저 붙습니다.",
        includes: [
          "A4 93페이지 PDF (한국어판 · 중국어판)",
          "기상부터 잠자리까지 87개 상황",
          "핵심 표현 · 챈트 · 패턴 변주 · 7일 미션 · 동작 단어장",
          "냉장고 치트시트 2장",
          "구매 즉시 다운로드"
        ],
        priceNote: "자사몰 14,900원 · 크몽 #943630 24,000원 (판매 중)"
      },
      en: {
        name: "Mommy English in 7 Days",
        sub: "93-page PDF · 87 everyday moments · KR & ZH",
        blurb: "A 93-page PDF of mommy English for 87 moments of the day, from waking to lights out.",
        desc: "Eighty-seven real moments from waking to bedtime, each laid out as key phrase → chant → pattern variations → 7-day mission → action word list. An A4, 93-page PDF with a searchable text layer, in Korean and Chinese editions, with two fridge cheat sheets.",
        comfort: "You don’t need good English to begin. One sentence for this morning, one for bath time, one for lights out — it lands on your tongue before your child’s.",
        includes: [
          "A4 93-page PDF (Korean & Chinese editions)",
          "87 moments from waking to bedtime",
          "Key phrase · chant · pattern variations · 7-day mission · action words",
          "2 fridge cheat sheets",
          "Instant download"
        ],
        priceNote: "Own shop ₩14,900 · Kmong #943630 ₩24,000 (on sale)"
      }
    },

    {
      id: "multilingual",
      cat: "kids",
      shot: "assets/shots/multilingual.webp",
      shots: ["assets/shots/multilingual.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "다국어 놀이터", en: "Multilingual Playground" },
      ko: {
        name: "다국어 놀이터",
        sub: "7개 언어 · 313개 자료 · 독서 기록",
        blurb: "아이 수준에 맞춰 오늘의 책과 코스를 건네는 7개 언어 놀이터.",
        desc: "한국어·영어·중국어·프랑스어 등 7개 언어, 313개 자료를 오늘의 가이드 · 라이브러리 · 내 책 읽기 · 독서 기록 네 탭에 담았습니다. 아이 이름과 수준을 한 번 정하면 오늘 읽을 코스가 준비되고, 말하기 카드·사진 읽기·배속 듣기, 구글 드라이브 독서 기록 백업이 함께 있어요.",
        comfort: "부모가 매일 “오늘 뭐 읽지”를 고르지 않아도 됩니다. 아이 수준을 기준으로 코스가 준비되고, 아이가 남긴 독서 기록은 구글 드라이브에 차곡차곡 쌓입니다.",
        includes: [
          "7개 언어 313개 자료",
          "오늘의 가이드 · 라이브러리 · 내 책 읽기 · 독서 기록",
          "아이 프로필(이름·수준) 맞춤 코스",
          "말하기 카드 · 사진 읽기 · 0.5×/0.7×/1× 배속",
          "구글 드라이브 독서 기록 백업"
        ]
      },
      en: {
        name: "Multilingual Playground",
        sub: "7 languages · 313 materials · reading log",
        blurb: "A seven-language playground that hands your child today’s books at their own level.",
        desc: "Seven languages — Korean, English, Chinese, French and more — and 313 materials across four tabs: Today’s guide, Library, Read my book and Reading log. Set the child’s name and level once and today’s course is ready, with speaking cards, photo reading, playback speeds and a Google Drive backup of the reading log.",
        comfort: "You don’t have to choose what to read today. The course is ready at your child’s level, and every note they leave piles up neatly in Google Drive.",
        includes: [
          "7 languages · 313 materials",
          "Today’s guide · Library · Read my book · Reading log",
          "Child profile (name & level) courses",
          "Speaking cards · photo reading · 0.5×/0.7×/1× audio",
          "Google Drive reading log backup"
        ]
      }
    },

    {
      id: "yoga",
      cat: "kids",
      shot: "assets/shots/yoga.webp",
      shots: ["assets/shots/yoga.webp", "assets/shots/yoga-play.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "별빛 요정 요가", en: "Starlight Fairy Yoga" },
      ko: {
        name: "별빛 요정 요가",
        sub: "자기 전 스트레칭 · 스티커 · 나만의 아이템",
        blurb: "별빛 요정과 함께 자기 전 5분, 스티커를 붙이며 채우는 요가.",
        desc: "별빛 요정이 요가 동작을 보여 주면 아이가 따라 하고, 끝나면 스티커를 한 장 붙이며 9일 별표를 채웁니다. 색·모양·어디에 달지 골라 나만의 아이템을 만들고, 스티커판과 함께할 친구 목록이 한 화면에 있어요.",
        comfort: "잠들기 전에 앱을 끄는 대신 스티커를 한 장 붙이고 끄게 됩니다. 노래하듯 따라 하는 동작이 어느새 하루의 마무리가 돼요.",
        includes: [
          "자기 전 스트레칭 요가 동작",
          "스티커판 · 9일 별표",
          "나만의 아이템 만들기(색 · 모양 · 어디에)",
          "함께할 친구 목록",
          "홈 화면에 추가해 앱처럼 사용"
        ]
      },
      en: {
        name: "Starlight Fairy Yoga",
        sub: "Bedtime stretching · stickers · make-your-own items",
        blurb: "Five calm minutes before bed with a starlight fairy — follow along and collect a sticker.",
        desc: "A starlight fairy shows a yoga move, the child follows, and a sticker goes on the board to fill nine star days. Pick a colour, a shape and where to wear it to build your own item; the sticker board and friend list share one screen.",
        comfort: "Instead of closing the app at bedtime, a child adds one sticker and then closes it. The moves, half song, quietly become the end of the day.",
        includes: [
          "Bedtime stretching moves",
          "Sticker board · 9 star days",
          "Make-your-own item (colour · shape · where)",
          "Friends list",
          "Add to the Home Screen and use it like an app"
        ]
      }
    },

    {
      id: "sketchbook",
      cat: "kids",
      shot: "assets/shots/sketchbook.webp",
      shots: ["assets/shots/sketchbook.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "스케치모음집", en: "Sketchbook" },
      ko: {
        name: "스케치모음집",
        sub: "아이 그림 갤러리 · 성장 비교 · 전시 극장",
        blurb: "아이 그림을 모아 두고 같이 보는, 가족의 작은 미술관.",
        desc: "아이 그림에 움직이는 짤 · 음성 메모 · 태그 · 메모를 붙여 보관합니다. 지난 그림과 나란히 놓고 보는 성장 비교, 음악과 함께 넘기는 추억 전시 극장, 그림 속 인물이 살아 움직이는 AI 애니메이션까지 들어 있어요.",
        comfort: "그림을 폴더에 묻어 두지 않습니다. 지난달 그림 옆에 오늘 그림을 놓고 “이만큼 자랐네”를 함께 보고, 전시 극장에서 가족 앞에 한 번 자랑해 줄 수 있어요.",
        includes: [
          "그림 · 움직이는 짤 · 음성 메모 · 태그 · 메모",
          "성장 비교(나란히 보기)",
          "추억 전시 극장",
          "AI로 그림 움직이기"
        ]
      },
      en: {
        name: "Sketchbook",
        sub: "A children’s art gallery · growth compare · exhibition theatre",
        blurb: "A small family museum where your child’s drawings are kept and watched together.",
        desc: "Keep drawings with moving GIFs, voice notes, tags and notes. Stand last month’s drawing beside today’s in Growth Compare, flip through the Exhibition Theatre with music, and bring a character in a drawing to life with AI motion.",
        comfort: "Drawings are not buried in a folder. Put today’s beside last month’s and see how much they’ve grown — then show the family in the theatre.",
        includes: [
          "Drawings · moving GIFs · voice notes · tags · notes",
          "Growth compare (side by side)",
          "Exhibition theatre",
          "AI motion — make a drawing move"
        ]
      }
    },

    /* ───────────────────────────── LIVING ───────────────────────────── */
    {
      id: "table",
      cat: "living",
      shot: "assets/shots/table.webp",
      shots: ["assets/shots/table.webp"],
      status: "review",
      ref: "크몽 #1016460",
      from: { ko: "19,000원~", en: "from ₩19,000" },
      mailName: { ko: "오늘의 식탁", en: "Today’s Table" },
      ko: {
        name: "오늘의 식탁",
        sub: "주간 식단 · 레시피 · 장보기 · 냉장고",
        blurb: "우리 집 식성으로 짜 주는 주간 식단과 장보기, 냉장고 관리.",
        desc: "재료 58종(중문 병기)과 레시피 30개로 짜 주는 주간 식단, 장보기 리스트, 냉장고 관리가 한 줄로 이어집니다. 뜨거운 성질의 고기는 평소 식단에서 빼고 별식으로만 고를 수 있게 했고, 1~6인 인원에 맞춰 분량이 바뀝니다.",
        comfort: "“오늘 뭐 먹지”로 시작하는 저녁이 줄어듭니다. 장보기와 냉장고가 식단과 이어져 있어, 집에 있는 재료로 오늘의 한 끼가 바로 나와요.",
        includes: [
          "주간 식단(기본 11끼) · 레시피 30개",
          "장보기 리스트 · 냉장고 관리",
          "재료 58종(중문 병기) · 1~6인 분량 환산",
          "뜨거운 성질 고기는 별식으로 분리",
          "사용법 PDF (Standard 포함)"
        ]
      },
      en: {
        name: "Today’s Table",
        sub: "Weekly menu · recipes · groceries · fridge",
        blurb: "A weekly menu, grocery list and fridge tracker built around your family’s own palate.",
        desc: "Fifty-eight ingredients (with Chinese names) and thirty recipes feed a weekly menu, a grocery list and a fridge tracker that flow into one line. “Hot-natured” meats stay out of the everyday menu and appear only as a side dish; portions scale for 1–6 people.",
        comfort: "Fewer evenings that start with “what’s for dinner?”. Groceries and fridge connect to the menu, so tonight’s meal comes straight from what is already home.",
        includes: [
          "Weekly menu (11 meals by default) · 30 recipes",
          "Grocery list · fridge tracker",
          "58 ingredients (with Chinese names) · 1–6 servings",
          "“Hot-natured” meats kept as a separate side",
          "How-to PDF (included in Standard)"
        ]
      },
      tiers: [
        { name: "Standard", price: { ko: "19,000원", en: "₩19,000" }, note: { ko: "기본 셀프 웹앱 링크 · 사용법 PDF(청열·거습·3인분 기준)", en: "Self-serve web app link · how-to PDF (3 servings)" } },
        { name: "Deluxe", price: { ko: "39,000원", en: "₩39,000" }, note: { ko: "우리 집 인원수·못 먹는 재료·선호 식단 맞춤 설정 · 전용 링크", en: "Household size · avoided ingredients · preferred menu · dedicated link" } },
        { name: "Premium", price: { ko: "69,000원", en: "₩69,000" }, note: { ko: "맞춤 레시피 최대 10개 추가 · 현지 마트 검색어 병기 · 전용 링크", en: "Up to 10 custom recipes · local supermarket search terms · dedicated link" } }
      ]
    },

    {
      id: "voyage",
      cat: "living",
      shot: "assets/shots/voyage.webp",
      shots: ["assets/shots/voyage.webp"],
      status: "review",
      ref: "크몽 #1015056",
      from: { ko: "29,000원~", en: "from ₩29,000" },
      mailName: { ko: "Voyage", en: "Voyage" },
      ko: {
        name: "《Voyage》",
        sub: "여행 사진 웹매거진 · PDF · 동선 지도",
        blurb: "여행 사진을 한 권의 잡지처럼 넘겨 보는 웹매거진.",
        desc: "여행 사진을 올리면 날짜와 장소를 알아서 읽고, 표지·목차·DAY별 펼침면·동선 지도·마무리 페이지를 갖춘 잡지로 엮어 줍니다. 페이지를 넘기듯 보는 웹 매거진과 A4 가로 인쇄용 PDF, 문구를 다듬는 인라인 편집이 들어 있어요.",
        comfort: "사진 정리가 숙제가 아니라 책 한 권을 넘기는 기분이 됩니다. 사진만 넣어도 제목과 소개글이 함께 있어, 여행이 한 번 더 살아나요.",
        includes: [
          "웹 매거진(모바일 1쪽 · 데스크톱 펼침면)",
          "표지 · 목차 · DAY 펼침면 · 동선 지도 · FIN 페이지",
          "A4 가로 PDF 인쇄",
          "인라인 편집 · 브라우저 저장(IndexedDB)",
          "셀프 킷 + 제작 대행 (Standard / Deluxe / Premium)"
        ]
      },
      en: {
        name: "Voyage",
        sub: "Travel photo web magazine · PDF · route map",
        blurb: "Turn travel photos into a magazine you flip through like a book.",
        desc: "Upload trip photos and they are sorted by date and place, then bound into a magazine with a cover, contents, day-by-day spreads, a route map and a closing page. Includes a web magazine, an A4 landscape print PDF and in-line editing.",
        comfort: "Sorting photos stops being a chore and feels like flipping through a book. Add photos and the title and introductions come with them — the trip comes alive again.",
        includes: [
          "Web magazine (one page on mobile · spreads on desktop)",
          "Cover · contents · day spreads · route map · FIN page",
          "A4 landscape print PDF",
          "In-line editing · browser saving (IndexedDB)",
          "Self-serve kit + done-for-you editions (Standard / Deluxe / Premium)"
        ]
      },
      tiers: [
        { name: "Standard", price: { ko: "29,000원", en: "₩29,000" }, note: { ko: "셀프 킷 — 《Voyage》 이용 링크 · AI 키 가이드 PDF · 사용법 PDF", en: "Self-serve kit — Voyage link · AI key guide PDF · how-to PDF" } },
        { name: "Deluxe", price: { ko: "59,000원", en: "₩59,000" }, note: { ko: "제작 대행 — 사진 80장 이내 · PDF 25~35쪽 · AI 캡션 · 동선 지도", en: "Done for you — up to 80 photos · 25–35 pages · AI captions · route map" } },
        { name: "Premium", price: { ko: "99,000원", en: "₩99,000" }, note: { ko: "제작 대행 — 사진 150장 이내 · 표지 2안 · PDF + 전용 웹 매거진 · 슬라이드쇼", en: "Done for you — up to 150 photos · 2 covers · PDF + web magazine · slideshow" } }
      ]
    },

    {
      id: "diary",
      cat: "living",
      shot: "assets/shots/diary.webp",
      shots: ["assets/shots/diary.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "오이일기", en: "Oiji Diary" },
      ko: {
        name: "오이일기",
        sub: "AI 친구 댓글 일기장 · 시간대별 글",
        blurb: "오이·커피·쉐삐·루니, 네 친구가 댓글을 다는 일기장.",
        desc: "일기를 쓰면 성격이 다른 네 친구 오이·커피·쉐삐·루니가 시간대에 맞춰 와서 댓글과 대댓글을 남깁니다. 사진, 달력, 검색이 있고 구글 시트에 기록이 쌓여요. 친구는 직접 추가하고 말투를 다듬을 수도 있습니다.",
        comfort: "혼자 쓰는 일기가 아닙니다. 누구에게도 부담 주지 않고 오늘 이야기를 꺼내면, 시간대에 어울리는 친구가 먼저 답해 줍니다.",
        includes: [
          "일기 작성 · 사진 · 달력 · 검색",
          "시간대별 친구 포스팅과 댓글·대댓글",
          "AI 친구 오이 · 커피 · 쉐삐 · 루니",
          "커스텀 친구 추가·수정",
          "구글 시트 연결"
        ]
      },
      en: {
        name: "Oiji Diary",
        sub: "A diary with AI friends in the comments · time-of-day posts",
        blurb: "A diary where four friends — Oiji, Coffee, Pager and Luni — leave comments.",
        desc: "Write a diary entry and four friends with different personalities drop by at the right time of day to leave comments and replies. Photos, a calendar and search are included, and entries are kept in Google Sheets. You can add your own friends and tune their voice.",
        comfort: "This is not a diary you write alone. Say what happened today without burdening anyone, and a friend who fits the hour answers first.",
        includes: [
          "Writing · photos · calendar · search",
          "Time-of-day posts, comments and replies",
          "AI friends Oiji · Coffee · Pager · Luni",
          "Add and edit custom friends",
          "Google Sheets sync"
        ]
      }
    },

    {
      id: "shelter",
      cat: "living",
      shot: "assets/shots/shelter.webp",
      shots: ["assets/shots/shelter.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "마음쉼터", en: "Maeum Shelter" },
      ko: {
        name: "마음쉼터",
        sub: "개인 3D 공간 · 요가원 · 종합 상담실",
        blurb: "문을 닫지 않고 들어갈 수 있는, 나만의 3D 쉼터.",
        desc: "조이스틱으로 걷고 금빛 점을 누르면 교회, 요가원, 바닷가 같은 구역으로 들어갑니다. 요가원에는 태양 경배·하타 이완·저녁 5분 마인드풀 요가 루틴과 싱잉볼 소리가 있고, 78장 타로·점성술·사주·자미두수 종합 상담실이 함께 있어요.",
        comfort: "마음 놓을 곳이 필요할 때, 준비 없이 들어갈 수 있는 공간입니다. 파도 대신 싱잉볼이 울리는 요가원에서 5분만 머물러도 숨이 조금 가벼워져요.",
        includes: [
          "3D 공간 · 조이스틱 이동",
          "요가원: 태양 경배 · 하타 이완 · 저녁 5분 마인드풀",
          "싱잉볼 사운드 · 음성 가이드",
          "78장 타로 · 점성술 · 사주 · 자미두수 상담실",
          "교회 · 바닷가 등 구역"
        ]
      },
      en: {
        name: "Maeum Shelter",
        sub: "A private 3D space · yoga room · reading room",
        blurb: "A 3D shelter that never closes its door to you.",
        desc: "Walk with the joystick and tap a golden point to enter a church, a yoga room or the shore. The yoga room holds Sun Salutation, Hatha unwind and a five-minute evening mindful flow with singing bowls, alongside a 78-card tarot, astrology, saju and zi wei dou shu reading room.",
        comfort: "When you need somewhere to put your mind down, you can walk in without preparing anything. Five minutes in the singing-bowl yoga room makes the breath a little lighter.",
        includes: [
          "3D space · joystick movement",
          "Yoga room: sun salutation · hatha unwind · 5-minute evening flow",
          "Singing bowls · voice guidance",
          "78 tarot cards · astrology · saju · zi wei dou shu reading room",
          "Church · shore and other zones"
        ]
      }
    },

    {
      id: "town",
      cat: "living",
      shot: "assets/shots/town.webp",
      shots: ["assets/shots/town.webp", "assets/shots/town-vista.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "크리스마스 타운", en: "Christmas Town" },
      ko: {
        name: "크리스마스 타운",
        sub: "3D 멀티플레이 · 소원 트리 · 5대 스팟",
        blurb: "가족·지인과 같은 눈밭에 서는 3D 크리스마스 타운.",
        desc: "야외 아이스링크, 마켓 노점, 산타 우체국, 캐럴 종탑, 눈마을 포토존 — 다섯 스팟을 거닐며 소원을 트리에 걸고, 눈싸움을 하고, 포토존 사진을 사진첩에 저장합니다. 실시간 멀티플레이로 멀리 있는 가족도 함께 걸어요.",
        comfort: "멀리 있는 사람과도 같은 자리에 서게 됩니다. 소원을 트리에 걸어 두면 다음에 들어왔을 때도 그대로 남아 있어요.",
        includes: [
          "소원 트리 · 5대 스팟(아이스링크·마켓·산타 우체국·캐럴 종탑·포토존)",
          "실시간 멀티플레이 · 말풍선 · 눈싸움",
          "포토존 스냅샷 · 사진첩 저장",
          "오르골 캐럴 BGM · 하늘 투어"
        ]
      },
      en: {
        name: "Christmas Town",
        sub: "3D multiplayer · wish tree · five spots",
        blurb: "A 3D Christmas town where family far away stand in the same snow.",
        desc: "Stroll five spots — the outdoor ice rink, market stalls, Santa’s post office, the carol bell tower and the snow-village photo spot — hang wishes on the tree, have a snowball fight and save a photo-spot snapshot to your photos. Realtime multiplayer means family far away walk beside you.",
        comfort: "People far away end up standing in the same square. Hang a wish on the tree and it is still there the next time you come in.",
        includes: [
          "Wish tree · 5 spots (ice rink · market · Santa’s post office · carol tower · photo spot)",
          "Realtime multiplayer · chat bubbles · snowball fight",
          "Photo-spot snapshot · save to Photos",
          "Orgel carol BGM · sky tour"
        ]
      }
    },

    /* ───────────────────────────── PLAY / MEDIA ───────────────────────────── */
    {
      id: "kpop",
      cat: "play",
      shot: "assets/shots/kpop.webp",
      shots: ["assets/shots/kpop.webp", "assets/shots/kpop-light.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "K-POP 댄스 연습", en: "K-POP Dance Practice" },
      ko: {
        name: "K-POP 댄스 연습",
        sub: "2분할 미러 · 거울모드 · 다크/라이트",
        blurb: "안무 영상 옆에 내 모습을 띄워 따라 추는 2분할 연습실.",
        desc: "K-POP 안무 영상을 고르면 카메라로 내 모습을 2분할로 띄워 놓고 따라 출 수 있습니다. 0.5배속·A-B 구간 반복·거울모드·카운트다운, 초광각 0.5×·Center Stage 자동 추적, 사진첩 저장까지. 다크 네온과 라이트 미니멀, 두 가지 테마가 있어요.",
        comfort: "거울 앞을 오가지 않아도 됩니다. 안무 옆에 내 모습이 나란히 있어서, 손의 위치와 발이 맞는지 한눈에 보여요.",
        includes: [
          "탐색 피드(거울모드 · 챌린지 · 기초 루틴) 21편",
          "전면·후면 카메라 · 초광각 0.5× · 자동 추적",
          "2분할 동시 녹화 · 사진첩 저장",
          "0.5~1.25배속 · A-B 반복 · 거울모드 · 카운트다운",
          "다크 / 라이트 2테마 · 보관함"
        ]
      },
      en: {
        name: "K-POP Dance Practice",
        sub: "Split-screen mirror · mirrored mode · dark & light",
        blurb: "A split-screen practice room that puts your camera beside the choreography.",
        desc: "Pick a K-POP dance clip and your camera appears in split screen right beside it. 0.5× speed, A–B loop, mirrored mode, countdown, ultra-wide 0.5× with Center Stage tracking and save to Photos. Two themes: dark neon and light minimal.",
        comfort: "You don’t have to run back and forth to the mirror. Your reflection sits right next to the dance, so hand positions and footwork are visible at a glance.",
        includes: [
          "Explore feed (mirrored · challenge · basics) · 21 clips",
          "Front and rear camera · ultra-wide 0.5× · auto tracking",
          "Split-screen recording · save to Photos",
          "0.5–1.25× speed · A–B loop · mirrored mode · countdown",
          "Dark and light themes · saved library"
        ]
      }
    },

    {
      id: "taichi",
      cat: "play",
      shot: "assets/shots/taichi.webp",
      shots: ["assets/shots/taichi.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "태극권 연습", en: "Tai Chi Practice" },
      ko: {
        name: "태극권 연습",
        sub: "24식 · 태극선 52식 · 2분할 녹화",
        blurb: "수업 영상과 내 모습을 나란히 놓고 따라 하는 태극권 연습실.",
        desc: "영상 업로드, 유튜브·BiliBili 링크로 24식과 태극선 52식을 따라 합니다. 배속·거울모드, 2분할 동시 녹화, 캡컷 스타일 편집 스튜디오, 사진첩 저장, A-B 구간 반복, 동작 가이드가 들어 있어요. 수묵·한지·청자·인주 톤의 중국어 간체판도 있습니다.",
        comfort: "동작 이름과 순서를 잃지 않습니다. 24식·52식 구령 가이드가 옆에 있고, 내 모습은 2분할로 함께 찍혀 수업 뒤에 바로 돌아볼 수 있어요.",
        includes: [
          "24식 · 태극공부선 52식 가이드",
          "영상 업로드 · 유튜브 · BiliBili 링크",
          "배속 · 거울모드 · A-B 반복",
          "2분할 동시 녹화 · 편집 스튜디오 · 사진첩 저장",
          "중국어 간체판"
        ]
      },
      en: {
        name: "Tai Chi Practice",
        sub: "24 forms · 52 sword forms · split-screen recording",
        blurb: "A tai chi room that puts your class video and your own form side by side.",
        desc: "Follow the 24 forms and the 52 sword forms with an uploaded video or a YouTube / BiliBili link. Speed and mirror controls, split-screen recording, a CapCut-style editing studio, save to Photos, A–B loop and a form guide. A simplified Chinese edition is included in ink-and-paper tones.",
        comfort: "You never lose the name or order of a move. The 24- and 52-form call guide sits beside you, and your own form is recorded in split screen to review right after class.",
        includes: [
          "24 forms · 52 Tai Chi sword forms guide",
          "Video upload · YouTube · BiliBili links",
          "Speed · mirrored mode · A–B loop",
          "Split-screen recording · editing studio · save to Photos",
          "Simplified Chinese edition"
        ]
      }
    },

    {
      id: "workout",
      cat: "play",
      shot: "assets/shots/workout.webp",
      shots: ["assets/shots/workout.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "운동 PT 코치", en: "PT Coach" },
      ko: {
        name: "운동 PT 코치",
        sub: "요일 맞춤 루틴 · 3D 해부학 일러스트",
        blurb: "오늘 요일 루틴을 먼저 아는 실시간 PT 코치.",
        desc: "월~금 루틴을 요일에 맞춰 바로 열어 줍니다. 3D 해부학 일러스트 115컷, 관절 캐릭터와 타깃 근육 맥동, 음성 카운트, 자동 휴식 타이머, 세트 게이지와 연속 운동일 기록이 들어 있어요.",
        comfort: "루틴을 외우지 않아도 됩니다. 앱이 음성으로 세어 주고 쉬는 시간을 재 주니까, 몸만 따라 움직이면 돼요.",
        includes: [
          "요일 자동 맞춤 루틴(월~금)",
          "3D 해부학 일러스트 115컷",
          "관절 캐릭터 · 타깃 근육 맥동 · 음성 카운트",
          "자동 휴식 타이머 · 세트 게이지 · 연속 운동일"
        ]
      },
      en: {
        name: "PT Coach",
        sub: "Weekday routines · 3D anatomy illustrations",
        blurb: "A real-time PT coach that already knows today’s weekday routine.",
        desc: "Monday to Friday routines open by themselves to match the day. Includes 115 3D anatomy illustrations, a joint character with pulsing target muscles, voice counting, automatic rest timers, set gauges and a streak count.",
        comfort: "You don’t have to remember the routine. The app counts out loud and times the rests, so all you do is move.",
        includes: [
          "Weekday auto routines (Mon–Fri)",
          "115 3D anatomy illustrations",
          "Joint character · pulsing target muscles · voice count",
          "Auto rest timer · set gauge · streak days"
        ]
      }
    },

    {
      id: "library",
      cat: "play",
      shot: "assets/shots/library.webp",
      shots: ["assets/shots/library.webp"],
      status: "soon",
      ref: "",
      from: null,
      mailName: { ko: "문학 서재", en: "The Quiet Library" },
      ko: {
        name: "문학 서재",
        sub: "원서 감상 · 단어 · 문장 해석",
        blurb: "표지를 보고 고르고, 책처럼 넘기며 읽는 원서 서재.",
        desc: "《월든》, 《면도날》, 《제인 에어》, 《죄와 벌》, 프랑스어 원문 《이방인》, 한국 근대 문학 단편선까지 16권을 한 서재에 모았습니다. 단어를 누르면 뜻이, 문장을 길게 누르면 해석이 나오고, 책갈피·밑줄·메모와 책 넘김 효과, 원음 플레이어가 있어요.",
        comfort: "영어 공부 앱처럼 문제를 내지 않습니다. 표지를 보고 고르고, 종이책처럼 넘기며 읽다가 궁금한 단어만 눌러 보세요.",
        includes: [
          "16권(영어 · 프랑스어 원문 · 한국어)",
          "단어 누르면 뜻 · 문장 길게 누르면 해석",
          "책갈피 · 밑줄 · 메모",
          "종이책 같은 넘김 효과 · 원음 플레이어"
        ]
      },
      en: {
        name: "The Quiet Library",
        sub: "Reading originals · tap a word · long-press a sentence",
        blurb: "Pick a book by its cover, then turn the pages like paper.",
        desc: "Sixteen books on one shelf — Walden, The Razor’s Edge, Jane Eyre, Crime and Punishment, Camus’s L’Étranger in French, and a collection of Korean modern short stories. Tap a word for its meaning, long-press a sentence for a translation; add bookmarks, highlights and notes, with page-turn motion and an original-audio player.",
        comfort: "It doesn’t quiz you like a study app. Choose by the cover, read like a paper book, and tap only the words you are curious about.",
        includes: [
          "16 books (English · French original · Korean)",
          "Tap a word for meaning · long-press a sentence for translation",
          "Bookmarks · highlights · notes",
          "Paper-like page turns · original audio player"
        ]
      }
    }
  ]
};
