# 예외 처리

> 상태: 🟥 초안 · 2026-12-17 공통 예외 코드(`libs:common-web`)를 삭제하고 다시 정하기로 함. 아래는 이전 안이며 확정 전까지 구현하지 않는다.

## 결정 필요

- [ ] 공통 예외 코드를 둘 위치 (공통 모듈로 분리할지, 서비스마다 둘지)
- [ ] `ErrorCode`·`BusinessException` 형태와 오류 응답 형식
- [ ] 응답에 `traceId`를 넣을지, `X-Trace-Id` 응답 헤더를 둘지
- [ ] 구현 단계

## 구조 (이전 안)

- 공통 모듈(이전 `libs:common-web`)
  - `ErrorCode` 인터페이스: `code()`, `httpStatus()`, `message()`
  - `BusinessException(ErrorCode, ...)` — 업무 규칙 위반의 부모 예외
  - `ProblemDetail` 변환 유틸
- 서비스·도메인별 `ErrorCode` enum: `NoticeErrorCode`, `ApprovalErrorCode` …

## 오류 코드

`<도메인>-<3자리 번호>` — 예: `NOTICE-001`(공지 없음), `COMMON-001`(입력값 오류)

## 오류 응답 (API)

```json
{
  "type": "about:blank",
  "title": "Not Found",
  "status": 404,
  "detail": "공지를 찾을 수 없습니다.",
  "instance": "/api/v1/notices/999",
  "code": "NOTICE-001",
  "traceId": "4bf92f3577b34da6a3ce929d0e0e4736"
}
```

## 처리 위치

| 대상 | 처리 |
|---|---|
| core API | `@RestControllerAdvice` → `ProblemDetail` |
| portal 화면 | 화면용 `@ControllerAdvice` → 오류 페이지 (`error/4xx`, `error/5xx`) |
| portal AJAX | `@RestControllerAdvice(assignableTypes/패키지 지정)` → `ProblemDetail` |
| portal → core 호출 실패 | RestClient 오류를 portal 예외로 변환. core의 `code`는 유지, 연결 실패·타임아웃은 `PORTAL-5xx` 계열 |

## 로그 레벨

| 상황 | 레벨 | 스택 트레이스 |
|---|---|---|
| 4xx (`BusinessException`, 검증 실패) | WARN | 없음 |
| 5xx (예상 못 한 예외) | ERROR | 포함 |
| 하위 서비스 호출 실패 | WARN (재시도·대체 표시 가능 시) / ERROR | 포함 |
