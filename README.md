# 훅컷48 (Hookcut 48)

상품 링크와 짧은 브리프를 받아 48시간 안에 세로형 광고소재 3종을 납품하는 신규 B2B 크리에이티브 서비스의 판매 MVP다.

## 상품

- 고객: 스마트스토어·자사몰·SNS 판매를 운영하는 소형 DTC 브랜드
- 가격: 런칭가 290,000원(부가세 별도)
- 납품: 8–15초 9:16 영상 3종, 썸네일 3장, 광고 카피 3세트, 수정 1회
- 목표: 4건 × 290,000원 = 1,160,000원 매출
- 제한: 브리프와 소재 확정 후 영업일 기준 48시간, 첫 주 4건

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

## 문의 채널 연결

`index.html`의 `<body data-contact-url="">`에 실제 문의 URL을 넣는다. 신청 폼은 내용을 클립보드에 복사한 뒤 해당 URL을 새 창으로 연다.

예시:

```html
<body data-contact-url="https://open.kakao.com/o/EXAMPLE">
```

## 검증

```bash
ffprobe -v error -show_entries format=duration,size:stream=width,height,r_frame_rate,codec_name assets/video/moru-demo.mp4
```

랜딩은 Playwright 또는 실제 브라우저에서 데스크톱·모바일 폭으로 확인한다.
