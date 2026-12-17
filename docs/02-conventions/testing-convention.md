# 테스트 규칙

> 상태: 🟩 확정

## 원칙

테스트는 **필요한 곳에만** 둔다. 모든 계층·클래스에 테스트를 쓰지 않는다. 테스트가 없는 변경은 직접 실행해 확인하고 작업 기록에 남긴다.

**반드시 쓰는 것**

- 아키텍처 규칙 (ArchUnit) — 서비스마다 1개. AI가 만든 코드가 구조 규칙을 어기는지 자동으로 잡는다.
- 서비스 실행 확인 — 서비스마다 `@SpringBootTest` 1개 (DB를 쓰는 서비스는 Testcontainers). Flyway·엔티티 매핑이 어긋나면 잡는다.
- 업무 규칙 — 결재 상태 전이, 권한 판단처럼 틀리면 데이터가 어긋나는 규칙. 테스트 사례를 먼저 쓴다.
- 동시성 시나리오 — 동시 승인·반려, 읽음 처리 중 수신 등 기획서의 검증 시나리오.

**필요할 때만 쓰는 것**

- 복잡한 동적 쿼리(QueryDSL) — 조건 조합이 많아 손으로 확인하기 어려울 때.
- 버그를 고친 곳 — 같은 버그가 다시 생기지 않게.

**쓰지 않아도 되는 것**

- 단순 조회·CRUD, getter 수준의 코드, 직접 호출해 확인한 설정 코드.

## 도구

JUnit 5 · AssertJ · Mockito · Spring Boot Test · **Testcontainers(PostgreSQL)** · ArchUnit

## 테스트를 쓸 때의 방식

| 대상 | 방식 | DB |
|---|---|---|
| 도메인 규칙 | 순수 단위 테스트 (Spring 없음) | 없음 |
| 유스케이스 | 단위 테스트, port.out은 Mock 또는 Fake | 없음 |
| 영속성 어댑터·QueryDSL | `@DataJpaTest` + Testcontainers | 실제 PostgreSQL |
| 웹 어댑터 | `@WebMvcTest` | 없음 |
| 서비스 실행 확인 | `@SpringBootTest` + Testcontainers (`@ServiceConnection`) | 실제 PostgreSQL |
| 아키텍처 규칙 | ArchUnit | 없음 |

- H2 등 인메모리 DB는 쓰지 않는다. PostgreSQL 전용 SQL과 실행 계획을 그대로 검증하기 위해서다.
- Testcontainers 사용에는 Docker 실행이 필요하다.

## 작성 규칙

- 메서드 이름은 영어, `@DisplayName`은 한글로 업무 의미를 쓴다.
- 본문은 `// given`, `// when`, `// then`으로 나눈다.
- 동시성 시나리오는 `ExecutorService` + `CountDownLatch`로 재현하고 최종 상태와 이력을 함께 검증한다.

## 명령

| 목적 | 명령 |
|---|---|
| 전체 테스트 | `./gradlew test` |
| 서비스별 | `./gradlew :services:core-service:test` |
| 포맷 검사 포함 빌드 | `./gradlew build` |
