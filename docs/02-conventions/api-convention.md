# API 규칙

> 상태: 🟨 검토 중 · 1차 범위는 확정

## 확정

| 항목 | 규칙 |
|---|---|
| core 업무 API | `/api/v1/<리소스>` (portal이 호출) |
| portal 화면 AJAX | `/ajax/<도메인>/...` |
| 성공 응답 | 래퍼 없이 리소스를 그대로 반환. 목록은 아래 페이지 형식 |
| 오류 응답 | 🟥 초안 — 다시 정하는 중 (이전 안: `ProblemDetail`(RFC 9457) + `code`, `traceId` 확장 필드) → [exception-handling](exception-handling.md) |
| 페이지 요청 | `?page=0&size=20` (0부터 시작, size 최대 100) |
| 페이지 응답 | `{ "content": [...], "page": 0, "size": 20, "totalElements": 123, "totalPages": 7 }` |
| 날짜·시간 | ISO-8601 문자열, 오프셋 포함 (`2026-12-16T09:00:00+09:00`) |
| 입력 검증 | Request record에 Bean Validation, 컨트롤러에서 `@Valid`. 업무 규칙 검증은 도메인에서 |

## 결정 필요 (해당 단계에서)

- [ ] 대량 목록(메일함)의 커서 기반 페이징 도입 — 09·13단계 측정 후
- [ ] API 문서화 도구 (Spring REST Docs / springdoc)
