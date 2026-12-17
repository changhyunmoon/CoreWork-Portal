# 영속성 규칙 (JPA · QueryDSL · Flyway)

> 상태: 🟩 확정 · 데이터 구조 원칙은 [data-architecture](../01-architecture/data-architecture.md)

## Flyway

| 항목 | 규칙 |
|---|---|
| 위치 | `src/main/resources/db/migration` |
| 파일 이름 | `V{순번}__{설명}.sql` — 예: `V1__create_notice.sql` |
| 수정 | **적용된 마이그레이션 파일은 수정하지 않는다.** 새 버전을 추가한다 |
| 샘플 데이터 | `src/main/resources/db/seed` — `application-local.yml`에서만 `spring.flyway.locations`에 추가. 이름은 `V{n}_1__seed_<설명>.sql` (migration 버전과 겹치지 않게) |
| 테스트 데이터 | 테스트 코드 또는 `src/test/resources`에서 준비. seed에 의존하지 않는다 |

## JPA

| 항목 | 규칙 |
|---|---|
| `ddl-auto` | `validate` |
| `open-in-view` | `false` |
| PK | `@SequenceGenerator(sequenceName = "<table>_seq", allocationSize = 50)` |
| 연관관계 | **같은 애그리거트 안에서만** 객체 참조, 단방향 우선. 다른 애그리거트·도메인은 ID로 참조 |
| fetch | 모든 연관관계 `LAZY`. 필요한 곳에서 fetch join 또는 DTO 프로젝션 |
| 엔티티 생성자 | `protected` 기본 생성자 + 필수 값을 받는 생성자/정적 팩토리 |
| 공통 컬럼 | `global.domain.BaseTimeEntity`(`created_at`, `updated_at`) — 도메인이 Spring에 의존하지 않도록 Spring Data Auditing 대신 JPA `@PrePersist`/`@PreUpdate` 사용. `created_by`는 05단계 로그인 후 연결 |
| 낙관적 락 | 동시 수정이 업무상 문제가 되는 엔티티에 `@Version` (결재는 07단계에서 결정) |

## QueryDSL

- 라이브러리: OpenFeign 포크 `io.github.openfeign.querydsl` 7.8 (7.8.2는 `querydsl-apt`가 배포되지 않아 제외)
- `JPAQueryFactory` 빈은 `global.config.QuerydslConfig`에서 등록한다.
- 동적 조건·목록·집계 조회에만 사용. 단순 CRUD는 Spring Data JPA.
- 목록 조회는 엔티티 대신 **DTO 프로젝션**으로 필요한 컬럼만 조회한다.
- 페이징 시 content 쿼리와 count 쿼리를 분리한다.
- Q 클래스는 `build/generated`에 생성하고 커밋하지 않는다.

## 성능 관련

- N+1이 의심되면 실행된 SQL(p6spy)로 확인한다.
- 인덱스를 추가할 때는 변경 전후 실행 계획(`EXPLAIN ANALYZE`)을 [06-performance](../06-performance/README.md)에 남긴다.
