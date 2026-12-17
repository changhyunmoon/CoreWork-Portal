# AGENTS.md

AI 에이전트가 이 저장소에서 작업할 때 따르는 규칙. 세부 내용은 `docs/`가 기준이며, 이 파일은 요약과 진입점이다.

## 프로젝트

CoreWork Portal — 전자결재·사내 메일·공지·알림을 모은 사내 포털. 개요: [docs/00-overview/project-overview.md](docs/00-overview/project-overview.md)

## 작업 전 반드시

1. [docs/README.md](docs/README.md)에서 관련 문서를 찾아 읽는다. 진행 중인 작업 지시서는 [docs/05-implementation/](docs/05-implementation/README.md)에 있다.
2. 근거 문서가 `🟥 초안`이면 구현하지 말고, 무엇을 결정해야 하는지 먼저 묻는다.
3. 변경할 파일과 구현 순서를 먼저 제시하고 승인받는다.
4. 구현 중 새로 정한 것은 문서에 반영하고, 되돌리기 어려운 결정은 ADR로 남긴다.

## 기술 스택

Java 25 · Spring Boot 4.1.3 · Gradle Wrapper 9.9.4 · Thymeleaf/jQuery · Spring Security(Session) · RestClient/Kafka · PostgreSQL/Flyway · Spring Data JPA/QueryDSL(OpenFeign) · Redis · Elasticsearch · Micrometer Tracing · Docker Compose

## 서비스 경계 ([ADR-0001](docs/03-decisions/0001-service-boundaries.md))

| 서비스 | 포트 | 책임 |
|---|---|---|
| `portal-service` | 8080 | 화면, 하위 서비스 호출·조합. DB와 업무 규칙 없음 |
| `core-service` | 8081 | 조직·인증·공지·결재·메일·첨부·감사 로그. DB `corework_core` |
| `notification-service` | 8082 | 알림 (10단계) |
| `search-service` | 8083 | 통합 검색 (11단계) |

- 다른 서비스의 DB에 접근하지 않는다.
- core 안에서도 다른 도메인의 Repository·영속성 어댑터를 쓰지 않는다. 그 도메인의 유스케이스를 호출한다.

## 헥사고날 규칙 ([상세](docs/01-architecture/hexagonal-architecture.md))

- 패키지: `com.corework.<서비스>.<도메인>.{domain, application.port.in, application.port.out, application.service, adapter.in.web, adapter.out.persistence}`
- 도메인 클래스 = JPA 엔티티 ([ADR-0002](docs/03-decisions/0002-domain-model-with-jpa-entity.md)). `jakarta.persistence` 외 Spring 의존 금지, setter 금지.
- `@Transactional`은 `application.service`에만. Controller는 UseCase 인터페이스에만 의존.
- 애플리케이션 서비스는 Spring Data Repository를 직접 쓰지 않고 `port.out`을 쓴다.

## 코드 작성 규칙 ([02-conventions](docs/02-conventions/))

- 포맷: Spotless(palantir-java-format). 커밋 전 `./gradlew spotlessApply`.
- Lombok은 `@Getter`, `@RequiredArgsConstructor`, `@NoArgsConstructor(access = PROTECTED)`만. `@Data`·`@Setter` 금지.
- DTO·Command·Query·이벤트는 `record`. 패키지마다 JSpecify `@NullMarked`.
- 이름: `SearchNoticeUseCase`, `NoticeQueryService`, `LoadNoticePort`, `NoticePersistenceAdapter` ([naming](docs/02-conventions/naming.md))
- DB: 테이블 snake_case 단수, PK `BIGINT` + sequence(`allocationSize=50`), `ddl-auto=validate`, 스키마 변경은 Flyway(`V{n}__desc.sql`)만. 적용된 마이그레이션은 수정 금지.
- 오류: 🟥 초안 — 구조를 다시 정하는 중이다. 구현 전에 [exception-handling](docs/02-conventions/exception-handling.md)에서 결정할 것을 먼저 묻는다.
- 로그: SLF4J 파라미터 방식, 민감정보 금지. 추적은 Micrometer Tracing traceId.
- 테스트: 필요한 곳에만 쓴다 — ArchUnit 구조 검사·서비스 실행 확인(서비스별 1개), 업무 규칙·동시성 시나리오. 단순 CRUD는 생략. DB 테스트는 Testcontainers PostgreSQL(H2 금지), `@DisplayName`은 한글 ([testing-convention](docs/02-conventions/testing-convention.md))
- Git: 브랜치 `<type>/<NN>-<설명>`, 커밋 `<Type>(<scope>): <한글 요약>`(Type 첫 글자 대문자: `Feat`, `Fix` …), 구현 작업은 GitHub PR(본문에 학습 내용·구현 이유, 사람이 Squash merge), 작은 문서·설정 변경은 로컬 `--no-ff` 병합. push는 요청 시만, AI는 PR을 병합하지 않음. Claude Code에서는 `corework-git` 스킬 사용 ([git-convention](docs/02-conventions/git-convention.md))

## AI에 맡기지 않는 것

- 결재 상태 전이, 권한 판단, 트랜잭션 범위의 **결정** (검토·테스트 사례 제안은 가능)
- SQL·캐시 전략의 최종 결정
- 요청 없는 `git push`, PR 병합, 원격 저장소 설정 변경

## 명령

| 목적 | 명령 |
|---|---|
| 로컬 인프라 | `docker compose -f infra/docker-compose.yml up -d` |
| 빌드 (포맷·테스트 포함) | `./gradlew build` |
| 포맷 적용 | `./gradlew spotlessApply` |
| 테스트 | `./gradlew test` |
| core 실행 | `./gradlew :services:core-service:bootRun --args='--spring.profiles.active=local'` |
| portal 실행 | `./gradlew :services:portal-service:bootRun` |
