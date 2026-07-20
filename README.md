# 훅컷48 (Hookcut 48)

상품 링크와 원본 제품 사진을 받아 48시간 안에 방향안을 공유하고, 72시간 안에 한 SKU의 판매소재를 묶어서 리프레시하는 신규 B2B 크리에이티브 서비스의 판매 MVP다.

## 상품

- 고객: 스마트스토어·자사몰을 운영하는 소형 DTC 브랜드
- 우선 업종: 반려동물용품, 생활·주방용품, 뷰티 소품, 포장 식품, 소형 홈리빙
- 가격: 런칭가 390,000원(VAT 포함)
- 납품:
  - 모바일 판매페이지 진단 1장
  - AI 보조 제품 연출컷 3장
  - 네이버·쿠팡용 1:1 썸네일 5종
  - 최대 15,000px 모바일 상세페이지 1본
  - 15초 세로형 숏폼 1개
  - 후킹 카피 3안
  - 수정 1회
- 목표: 3건 × 390,000원 = 1,170,000원 결제
- 제한: 상품 자료 확정 후 48시간 방향안, 영업일 기준 72시간 최종 납품, 첫 주 3건

## 로컬 실행

```bash
python3 -m http.server 4173
```

브라우저에서 `http://127.0.0.1:4173`을 연다.

## 데모 재생성

```bash
python3 scripts/render_demo.py
```

요구사항: Python 3, Pillow, ffmpeg, LINE Seed Sans KR 폰트.

## 문의 채널

현재 공개 저장소의 GitHub Issue Form을 임시 문의 채널로 연결했다. 실제 판매 시작 전 `index.html`의 `<body data-contact-url="…">`을 프로젝트 전용 이메일, 카카오 오픈채팅 또는 인스타그램 DM URL로 교체하는 편이 전환에 유리하다.

신청 폼은 내용을 클립보드에 복사한 뒤 해당 URL을 새 창으로 연다.

## 검증

```bash
ffprobe -v error -show_entries format=duration,size:stream=width,height,r_frame_rate,codec_name assets/video/moru-demo.mp4
```

랜딩은 Playwright 또는 실제 브라우저에서 데스크톱·390px 모바일 폭으로 확인한다.
