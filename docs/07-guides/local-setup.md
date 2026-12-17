# 로컬 개발 환경

> 상태: 🟨 검토 중 · 01단계에서 실제 실행 결과로 완성

## 필요 도구

| 도구 | 버전 | 비고 |
|---|---|---|
| JDK | 25 LTS | Temurin 25 |
| Gradle | Wrapper 9.9.4 | `./gradlew` 사용, 별도 설치 불필요 |
| Docker Desktop | 최신 | WSL2 백엔드. 로컬 인프라와 Testcontainers에 필요 |
| IntelliJ IDEA | 2026.2 | |

## 로컬 인프라

`infra/docker-compose.yml`로 실행한다. 1단계에는 PostgreSQL만 포함한다.

| 컨테이너 | 포트 | 도입 단계 |
|---|---|---|
| PostgreSQL 18 | 5432 | 01 |
| Prometheus / Grafana | 9090 / 3000 | 03 |
| Redis | 6379 | 05 또는 12 |
| Kafka | 9092 | 10 |
| Elasticsearch / Kibana / Logstash | 9200 / 5601 / 5044 | 11 |

- 접속 정보는 `infra/.env`에 둔다 (커밋 금지). 처음에는 `infra/.env.example`을 복사해 비밀번호를 바꾼다.
- core-service의 local 프로필은 `infra/.env`를 직접 읽는다 (`spring.config.import`). 접속 정보를 두 곳에 적지 않는다.
- PostgreSQL 이미지: `postgres:18-alpine`
- 데이터베이스: `corework_core` (01), `corework_notification` (10) — 컨테이너 첫 실행 시 init 스크립트로 생성.

```bash
docker compose -f infra/docker-compose.yml up -d
```

## 서비스

| 서비스 | 포트 | 실행 |
|---|---|---|
| core-service | 8081 | `./gradlew :services:core-service:bootRun --args='--spring.profiles.active=local'` |
| portal-service | 8080 | `./gradlew :services:portal-service:bootRun` (DB 없음, 프로필 불필요) |

실행 순서: 인프라 → core → portal

## 개인용 Gradle 홈 (이 PC 전용 설정)

이 PC의 전역 Gradle 설정(`~/.gradle/gradle.properties`)은 회사 업무용으로, 사내 Nexus 인증서 하나만 담긴 trustStore를 지정한다.
그대로 쓰면 공개 저장소(services.gradle.org, Maven Central) 접속이 PKIX 오류로 실패하므로, 이 프로젝트는 **별도 Gradle 홈**을 쓴다.

| 실행 위치 | 설정 |
|---|---|
| Claude Code | `.claude/settings.local.json`의 `env.GRADLE_USER_HOME` (커밋 제외) |
| IntelliJ | `Settings > Build Tools > Gradle > Gradle user home` → `C:\mch-workspace\.gradle-home` |
| 터미널 | `./gradlew -g C:\mch-workspace\.gradle-home <task>` 또는 그 셸에서만 `GRADLE_USER_HOME` 지정 |

사용자 환경 변수로 `GRADLE_USER_HOME`을 등록하지 않는다. 회사 프로젝트까지 바뀐다.

## IntelliJ에서 열기

1. `File > Open` → 저장소 루트의 `settings.gradle.kts` 선택 → *Open as Project*
2. `Settings > Build Tools > Gradle` → Gradle JVM: JDK 25, Gradle user home: 위 경로
3. `Settings > Build > Compiler > Annotation Processors` → 활성화 (Lombok, QueryDSL)
4. `Settings > Editor > Code Style` → EditorConfig 사용 확인

## 알려진 문제

- **Gradle 실행 시 `PKIX path building failed`** — 개인용 Gradle 홈이 적용되지 않아 회사용 `~/.gradle/gradle.properties`의 trustStore 설정이 쓰인 경우다. 위 "개인용 Gradle 홈" 설정을 확인한다. JDK 자체의 인증서 문제가 아니다.
