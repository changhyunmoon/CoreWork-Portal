# ADR-0001: 서비스 경계 — portal / core / notification / search

- 상태: 채택
- 날짜: 2026-12-16

## 배경

서비스 구성안이 두 가지였다.

- 저장소 README: `core`(화면 + 전 도메인) / `notification` / `search`
- Notion 구현 가이드: 도메인별 MSA (`portal`, `notice`, `approval`, `mail` …)

프로젝트의 핵심 목표는 **결재 정합성**과 **측정에 근거한 성능 개선**이다. 혼자 로컬에서 개발·측정한다.

## 선택지

1. **README안** — 프로세스가 적고 결재↔조직을 한 트랜잭션으로 처리한다. 대신 1차 구현에 서비스 간 호출이 없어 Notion의 "포털 → RestClient → 공지" 흐름이 성립하지 않는다.
2. **도메인별 MSA** — 경계가 가장 명확하다. 대신 로컬에서 7~8개 프로세스를 띄워야 하고, 결재가 조직·권한을 볼 때마다 원격 호출이 생겨 정합성·성능 측정의 변수가 늘어난다.
3. **절충안** — `portal`(화면, DB 없음) / `core`(업무 도메인을 패키지로 분리) / `notification` / `search`.

## 결정

**3번 절충안**을 채택한다.

| 서비스 | 책임 | 데이터 |
|---|---|---|
| `portal-service` | Thymeleaf 화면, 세션 로그인 진입점, 하위 서비스 호출·조합(BFF) | 없음 (세션 저장소는 05단계에서 결정) |
| `core-service` | 조직·인증·공지·결재·메일·첨부·감사 로그 업무 규칙과 API | `corework_core` DB |
| `notification-service` | 업무 이벤트 구독, 사용자별 알림 생성·읽음 처리 (10단계) | `corework_notification` DB |
| `search-service` | 검색 색인 반영과 통합 검색 (11단계) | Elasticsearch |
| `batch-service` | 정기 집계·대량 정리 (14단계, 필요할 때만) | — |

## 근거

- 1차 구현의 요청 흐름(브라우저 → portal → RestClient → core → PostgreSQL)이 그대로 성립한다.
- 결재와 조직·권한이 같은 DB에 있어 상태 변경과 이력 저장을 하나의 로컬 트랜잭션으로 보장할 수 있다.
- 비동기 분리 효과를 측정할 대상(알림, 검색)은 별도 서비스로 남아 있다.
- core 안의 도메인을 패키지 단위로 분리해 두면, 나중에 서비스로 떼어낼 때 패키지를 옮기면 된다.

## 영향

- core 내부 도메인 간에도 **다른 도메인의 Repository·엔티티를 직접 쓰지 않는다.** 다른 도메인의 기능은 그 도메인의 유스케이스(port.in)를 통해 호출한다. (ArchUnit으로 검사)
- portal은 DB를 갖지 않으며 업무 규칙을 두지 않는다.
- 저장소 README의 아키텍처 설명을 이 결정에 맞게 고친다.
