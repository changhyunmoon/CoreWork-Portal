# 관측성 (추적·모니터링·로그)

> 상태: 🟨 검토 중 · 추적 ID·로그 형식은 확정, 메트릭·ELK는 해당 단계에서

## 확정

| 항목 | 결정 |
|---|---|
| 요청 추적 | **Micrometer Tracing + OpenTelemetry 브리지** (`spring-boot-starter-opentelemetry`). traceId가 RestClient·Kafka 호출에 자동 전파된다. 직접 만든 요청 ID 필터는 두지 않는다 |
| 응답 헤더 | 미정. `X-Trace-Id` 응답 헤더는 2026-12-17 공통 모듈과 함께 삭제했고, 오류 처리 구조를 정할 때 함께 결정한다 → [exception-handling](../02-conventions/exception-handling.md) |
| 로그 패턴 | 모든 로그 줄에 `traceId`, `spanId` 출력 |
| 로그 형식 | 로컬 콘솔은 일반 텍스트. ELK 연결 단계에서 Spring Boot 내장 구조화 로그(`logging.structured.format`, ECS)로 전환 |
| SQL 확인 | local 프로필에서만 p6spy로 바인딩 값 포함 SQL 출력 |
| Actuator | 현재 `health`, `info` 노출. `prometheus`는 03단계에서 추가 |
| 수집기 전송 | 수집기가 없는 동안 `management.tracing.export.enabled`, `management.otlp.{metrics,logging}.export.enabled`를 `false`로 둔다. traceId 생성·전파는 영향 없음 |

## 결정 필요 (해당 단계에서)

- [ ] 기본 Grafana 대시보드 구성 — 03단계
- [ ] 로그 적재량이 검색 응답 시간에 미치는 영향 측정 계획 — 11·13단계
