# 화면 규칙 (Thymeleaf · jQuery)

> 상태: 🟥 초안 · 02단계 시작 전에 확정

## 확정된 것

- 화면은 `portal-service`에서만 렌더링한다.
- 템플릿·JS 파일 위치와 이름 → [naming](naming.md)
- 화면 상태는 **로딩 / 결과 없음 / 요청 실패**를 구분해 표시한다. 조회 실패를 0건으로 보여 주지 않는다.

## 결정 필요 (02단계)

- [ ] 레이아웃 공통화 방식 (fragment / Thymeleaf Layout Dialect)
- [ ] JS 모듈화 방식 (페이지별 IIFE / ES Module)
- [ ] AJAX 공통 처리 (CSRF 헤더, 오류·세션 만료 처리, 로딩 표시)
- [ ] CSS 네이밍 (BEM 등)과 CSS 라이브러리 사용 여부
