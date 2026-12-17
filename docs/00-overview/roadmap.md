# 단계별 로드맵

> 상태: 🟨 검토 중 · 진행 현황은 [05-implementation](../05-implementation/README.md)에서 관리한다.

첫 목표: **브라우저에서 공지 한 건을 읽는 것.** 로컬 PostgreSQL에 넣은 공지를 제목으로 검색하고, 목록에서 상세 화면까지 열어 본다.

## 1차 · AI와 함께 기반 만들기

| 단계 | 내용 | 관련 문서 |
|---|---|---|
| 01 | 개발 규칙(AGENTS.md)과 실행 환경, 멀티 모듈, PostgreSQL·Flyway·JPA·QueryDSL, 공통 예외·요청 ID 로깅 | 01-architecture, 02-conventions, 07-guides/local-setup |
| 02 | 공통 화면(Thymeleaf 레이아웃)과 공지 UI, 로그인·대시보드 샘플 | 02-conventions/frontend |
| 03 | 공지 조회로 전체 연결 확인 (브라우저 → portal → RestClient → core → DB), Prometheus·Grafana | 04-domains/notice, 01-architecture/observability |

**완료 기준** — README만 보고 서비스를 다시 실행할 수 있다. 검색 후 다음 페이지에서 공지를 열면 DB와 같은 내용이 보인다. 각 요청이 어떤 코드를 거치는지 직접 설명할 수 있다.

## 2차 · 업무 규칙 직접 구현하기

결재 상태 전이, 권한 판단, 트랜잭션 범위는 **사람이 직접** 정하고 구현한다. AI는 설계·테스트 사례 검토를 맡는다.

| 단계 | 내용 |
|---|---|
| 04 | 조직과 임직원 |
| 05 | 로그인과 접근 권한 |
| 06 | 공지사항 완성 |
| 07 | 전자결재와 동시성 |
| 08 | 공통 첨부파일 |
| 09 | 사내 메일 |

## 3차 · 서비스 연결과 성능 검증

SQL과 캐시 전략은 직접 조정하고 AI에는 실험 결과와 코드 검토를 맡긴다.

| 단계 | 내용 |
|---|---|
| 10 | Kafka 이벤트와 실시간 알림 |
| 11 | 통합 검색 (Elasticsearch) |
| 12 | 대시보드 실제 데이터 연결 |
| 13 | 부하 테스트와 성능 개선 |
| 14 | 배치 처리 (필요할 때만) |
