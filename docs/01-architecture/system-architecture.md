# 시스템 아키텍처

> 상태: 🟩 확정 (1차 범위)

## 원칙

**서비스 단위 분리 + 서비스 내부 헥사고날 아키텍처.** 하나의 Git 저장소에서 Gradle 멀티 모듈로 관리하며, 각 서비스는 독립적으로 빌드·실행한다.

- 서비스 경계: [service-boundaries.md](service-boundaries.md) · [ADR-0001](../03-decisions/0001-service-boundaries.md)
- 서비스 내부 구조: [hexagonal-architecture.md](hexagonal-architecture.md)
- 모듈 구성: [module-structure.md](module-structure.md)

## 기술 스택

| 영역 | 기술 | 적용 범위 |
|---|---|---|
| 개발 환경 | Java 25 LTS · Spring Boot 4.1.3 · Gradle Wrapper 9.9.4 | 서비스별 독립 실행 Spring Boot 앱 |
| 화면 | HTML5 · CSS3 · JavaScript · jQuery · Thymeleaf | portal-service에서 SSR + 부분 갱신 |
| 인증·인가 | Spring Security · Session | 세션 로그인, 역할별 접근 제어 |
| 서비스 간 통신 | RestClient · Apache Kafka | 즉시 응답 조회는 RestClient, 후속 이벤트는 Kafka |
| 데이터 저장 | PostgreSQL · Flyway | 서비스별 데이터베이스, 스키마 이력 |
| 데이터 접근 | Spring Data JPA · QueryDSL(OpenFeign) | 상태 변경·기본 조회는 JPA, 동적 검색·집계는 QueryDSL |
| 캐시 | Redis | 대시보드·조직도 등 반복 조회 |
| 통합 검색 | Elasticsearch | 공지·결재·메일 검색 인덱스 |
| 추적·모니터링 | Micrometer Tracing · Prometheus · Grafana | traceId 전파, TPS, 응답 시간, JVM, 커넥션 풀 |
| 로그 | ELK (Elasticsearch · Logstash · Kibana) | 서비스별 로그. 업무 검색 인덱스와 분리 |
| 로컬 인프라 | Docker Desktop · Docker Compose | `infra/docker-compose.yml` |
| 배치 (필요시) | Spring Batch · MyBatis | 정기 집계, 대량 정리 |

## 전체 구성도

```mermaid
flowchart LR
    Browser -->|HTTP| Portal[portal-service :8080]
    Portal -->|RestClient| Core[core-service :8081]
    Portal -.->|RestClient · 10단계| Noti[notification-service :8082]
    Portal -.->|RestClient · 11단계| Search[search-service :8083]
    Core --> CoreDB[(PostgreSQL<br/>corework_core)]
    Core -.->|Kafka · 10단계| Noti
    Core -.->|Kafka · 11단계| Search
    Noti -.-> NotiDB[(PostgreSQL<br/>corework_notification)]
    Search -.-> ES[(Elasticsearch)]
    Portal -.->|05·12단계| Redis[(Redis)]
```

점선은 이후 단계에서 추가한다.
