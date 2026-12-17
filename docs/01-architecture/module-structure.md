# Gradle 모듈 구성

> 상태: 🟩 확정

## 디렉터리 레이아웃

```
corework-portal/
├── build-logic/                    # 공통 빌드 설정 (convention plugin, included build)
├── gradle/
│   ├── libs.versions.toml          # 버전 카탈로그
│   └── wrapper/
├── services/
│   ├── portal-service/
│   └── core-service/
├── infra/
│   └── docker-compose.yml          # 로컬 인프라
└── docs/
```

`notification-service`, `search-service`는 해당 단계(10, 11)에서 `services/` 아래에 추가한다.

## 원칙

- **서비스 하나 = Gradle 모듈 하나.** 헥사고날 계층은 패키지로 나누고 ArchUnit으로 검사한다.
- 공통 빌드 설정은 `build-logic`의 convention plugin으로 적용한다. 루트 `subprojects {}`/`allprojects {}` 블록은 쓰지 않는다.
- 의존성 버전은 `gradle/libs.versions.toml`에 둔다. Spring 관련 버전은 Spring Boot BOM을 따른다.
- 공통 라이브러리(`libs/*`)는 지금 없다. 둘 때는 서비스 간 공유가 꼭 필요한 기술 코드만 두고, **도메인 클래스, DTO, 엔티티를 넣지 않는다.**

## Convention plugin

| 플러그인 ID | 적용 대상 | 내용 |
|---|---|---|
| `corework.java-conventions` | 모든 모듈 | Java 25 toolchain, 인코딩, Spring Boot BOM, Lombok, JSpecify, Spotless, JUnit Platform |
| `corework.spring-service` | `services/*` | Spring Boot 플러그인, 공통 의존성(webmvc, validation, actuator, opentelemetry) |

## 모듈 목록

| 모듈 | 종류 | 설명 | 의존 모듈 |
|---|---|---|---|
| `services:portal-service` | app | 화면(Thymeleaf), core 호출(RestClient). DB 없음 | — |
| `services:core-service` | app | 업무 도메인, PostgreSQL | — |

## 주요 라이브러리

| 용도 | 선택 | 비고 |
|---|---|---|
| QueryDSL | OpenFeign 포크 `io.github.openfeign.querydsl` 7.8 | 원본 `com.querydsl`은 관리 중단 상태. Hibernate 7.4에서 Q 클래스 생성 확인 (런타임 쿼리는 03단계에서 확인) |
| 포매터 | Spotless + palantir-java-format | |
| 아키텍처 테스트 | ArchUnit | |
| 통합 테스트 DB | Testcontainers PostgreSQL | |
| SQL 로그 | p6spy 3.9.1 (local 프로필의 `jdbc:p6spy:` URL로만 활성화, Boot 4 호환이 확인되지 않은 starter 대신 드라이버 래핑 방식) | |
