# 데이터 아키텍처

> 상태: 🟨 검토 중 · 1차 범위 항목은 확정

## 확정

| 항목 | 결정 |
|---|---|
| DB 분리 | PostgreSQL 인스턴스 1개, **서비스마다 데이터베이스** (`corework_core`, `corework_notification`) |
| PK | `BIGINT` + 테이블별 sequence, `allocationSize = 50` (identity는 JDBC 배치 INSERT가 막혀 사용하지 않음) |
| 스키마 관리 | Flyway만 사용, `spring.jpa.hibernate.ddl-auto=validate` |
| 공통 컬럼 | `created_at`, `updated_at`, `created_by`, `updated_by` (`timestamptz`, 사용자 ID `BIGINT`) |
| 시간 | DB는 `timestamptz`, 애플리케이션은 `Instant`/`OffsetDateTime`, 화면 표시는 Asia/Seoul |
| 원본·검색 데이터 | 원본은 PostgreSQL, 검색용은 Elasticsearch에 별도 색인 |

세부 작성 규칙은 [persistence-convention](../02-conventions/persistence-convention.md).

## 결정 필요 (해당 단계에서)

- [ ] 소프트 삭제 여부 — 공지(06)·메일(09)에서 도메인별로 결정
- [ ] 결재 동시성 제어 방식 (낙관적 락 / 비관적 락 / 조건부 UPDATE) — 07단계
- [ ] 캐시 키 규칙·TTL·무효화 — 12단계
- [ ] 감사 로그 저장 형식 — [audit-log](../04-domains/audit-log.md)
