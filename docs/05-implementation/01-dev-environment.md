# 01. 개발 규칙과 실행 환경

- 단계: 01 · 담당: AI (사람 검토) · 시작: 2026-12-16 · 완료: —
- 브랜치: `feat/01-dev-environment`

## 목표

portal-service와 core-service가 각각 독립 실행되고, core-service가 로컬 PostgreSQL에 Flyway·JPA·QueryDSL로 연결된 상태를 만든다.

## 근거 문서

- [ADR-0001 서비스 경계](../03-decisions/0001-service-boundaries.md) · [ADR-0002 도메인·JPA 통합](../03-decisions/0002-domain-model-with-jpa-entity.md)
- [module-structure](../01-architecture/module-structure.md) · [hexagonal-architecture](../01-architecture/hexagonal-architecture.md) · [observability](../01-architecture/observability.md)
- [02-conventions](../02-conventions/) 전체 · [local-setup](../07-guides/local-setup.md)

## 범위

- 포함
  - ~~Gradle 인증서 문제 해결~~ (완료: 개인용 Gradle 홈)
  - `build-logic` convention plugin, `gradle/libs.versions.toml`, `settings.gradle.kts` 모듈 등록
  - ~~`libs:common-web`: `ErrorCode`, `BusinessException`, `ProblemDetail` 변환, `X-Trace-Id` 응답 헤더~~ → 2026-12-17 삭제
  - `services:core-service`: Spring Boot 앱, PostgreSQL 연결, Flyway, JPA, QueryDSL(OpenFeign) 설정, Actuator, Micrometer Tracing
  - `services:portal-service`: Spring Boot 앱(Thymeleaf), Actuator, Micrometer Tracing, core 호출용 RestClient 설정 (호출 구현은 03단계)
  - `infra/docker-compose.yml`(PostgreSQL), `infra/.env.example`, DB init 스크립트
  - Spotless, ArchUnit 규칙 테스트(서비스별 1개), Testcontainers 기반 실행 확인 테스트 1개 (core 컨텍스트 로딩 + Flyway 적용). 테스트는 최소한만 둔다 → [testing-convention](../02-conventions/testing-convention.md)
  - 루트 README에 초기 설정·실행 순서·테스트 명령
- 제외
  - 공지 테이블·API·화면 (02, 03단계)
  - 로그인, Kafka, Redis, Elasticsearch, Prometheus·Grafana, 배포 설정

## 작업 순서

1. ~~Gradle 인증서 문제 해결~~ → 개인용 Gradle 홈으로 해결 ([local-setup](../07-guides/local-setup.md)), `./gradlew --version` 성공
2. ~~버전 카탈로그와 `build-logic` 작성~~ ✅
3. ~~`libs:common-web` 작성~~ → 2026-12-17 삭제 (아래 '초기 상태로 정리' 참고)
4. ~~`infra/` 작성 → `docker compose up -d`로 PostgreSQL 확인~~ ✅
5. ~~core-service 작성 → Flyway 빈 마이그레이션(`V1__init.sql`) 적용, 검증용 임시 엔티티로 Q 클래스 생성 확인 후 제거~~ ✅
6. ~~portal-service 작성~~ ✅
7. ⏸ 보류 — ArchUnit 규칙 테스트(core·portal), core 실행 확인 테스트(Testcontainers). 사용자 결정으로 이번 단계에서는 작성하지 않음 (2026-12-16)
8. README와 [local-setup](../07-guides/local-setup.md) 갱신

## 검증 방법

- [x] `./gradlew build` 성공 (Spotless 포함, 테스트는 7번에서 추가)
- [x] `docker compose -f infra/docker-compose.yml up -d` 후 PostgreSQL 접속 (18.7, `corework_core` 생성)
- [x] core-service 단독 실행, `GET :8081/actuator/health` → `UP` (DB 포함)
- [x] portal-service 단독 실행, `GET :8080/actuator/health` → `UP`. core와 동시 실행 확인
- [x] Flyway 이력 테이블(`flyway_schema_history`) 생성 확인 (V1 적용)
- [x] QueryDSL Q 클래스 생성 확인 (Spring Boot 4.1.3 / Hibernate 7.4) — 런타임 쿼리는 03단계
- [x] 로그에 traceId 출력 확인 (core). ~~응답 헤더 `X-Trace-Id`~~ 삭제
- ~~존재하지 않는 경로 호출 시 `ProblemDetail` + `code`, `traceId` 응답 확인~~ 삭제 (현재 Spring Boot 기본 오류 응답)

## 확인이 필요한 기술 사항

- [x] Spring Boot 4 starter 구성 — `starter-webmvc`, `starter-flyway`, `starter-opentelemetry` 등 기능별 starter 사용
- [x] Micrometer Tracing 브리지 — OpenTelemetry (`spring-boot-starter-opentelemetry`)
- [x] QueryDSL — OpenFeign 7.8 (7.8.2는 apt 미배포). Q 클래스 생성 확인
- [x] Lombok — 1.18.48 (Boot BOM), Java 25 컴파일 정상

## 결과 (2~6번 작업까지)

- 변경 파일: `gradle/libs.versions.toml`, `build-logic/**`, `settings.gradle.kts`, `libs/common-web/**`, `infra/**`, `services/core-service/**`
- 작업 중 정한 것 (문서 반영 완료)
  - `BaseTimeEntity`는 Spring Data Auditing 대신 JPA 콜백 사용 (ADR-0002 제약 때문) → persistence-convention
  - p6spy는 starter 없이 `jdbc:p6spy:` URL 방식 → module-structure
  - OTLP 전송은 수집기 도입 전까지 비활성 → observability
  - PostgreSQL 이미지 `18-alpine` (19.0은 출시 직후라 보류) → local-setup
  - API 오류 처리는 공통 라이브러리가 자동 등록하지 않고 서비스가 상속해 등록 (`CoreApiExceptionHandler`). portal은 화면 오류 처리가 달라서다.
- 6번 portal-service
  - DB 없음. Thymeleaf, RestClient 의존성만 추가 (화면은 02단계, core 호출 구현은 03단계)
  - core 호출용 `coreRestClient`: Boot의 `RestClient.Builder`로 만들어 traceId가 core로 전파되게 함. 연결 1초, 응답 3초 제한
  - 화면 오류 페이지는 02단계로 미룸 (현재 Spring Boot 기본 오류 페이지)
- 남은 작업: 8번 README. 7번 테스트는 보류

## 초기 상태로 정리 (2026-12-17)

사용자 결정으로 01단계에서 만든 공통 코드를 지우고, core·portal을 빈 Spring Boot 앱 상태로 되돌렸다.

- 삭제
  - `libs:common-web` 모듈 전체 (`ErrorCode`, `BusinessException`, `ProblemDetail` 변환, `X-Trace-Id` 필터)와 `corework.spring-library` 플러그인
  - core `global/` (`CoreApiExceptionHandler`, `BaseTimeEntity`, `QuerydslConfig`)
  - portal `global/config/` (`coreRestClient`, `CoreClientProperties`)와 `corework.clients.core` 설정
- 유지: 앱 실행 클래스, `application*.yml`(DB·Flyway·Actuator·Tracing), 의존성(JPA·Flyway·QueryDSL·Thymeleaf·RestClient), `V1__init.sql`, infra
- 문서: [exception-handling](../02-conventions/exception-handling.md)을 🟥 초안으로 되돌림. `BaseTimeEntity`·`QuerydslConfig` 위치 규칙([persistence-convention](../02-conventions/persistence-convention.md))은 유지하고, 필요한 단계에서 다시 만든다. core 호출 RestClient는 03단계에서 만든다.
