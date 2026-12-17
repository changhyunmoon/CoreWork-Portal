# 서비스 경계

> 상태: 🟩 확정 · 근거: [ADR-0001](../03-decisions/0001-service-boundaries.md)

## 원칙

- 각 서비스는 **자기 데이터의 변경을 책임진다.** 다른 서비스의 DB에 직접 접근하지 않는다.
- 다른 서비스에 필요한 정보는 API(RestClient) 또는 이벤트(Kafka)로 전달한다.
- `core-service` 안의 도메인끼리도 **다른 도메인의 Repository·영속성 어댑터를 직접 쓰지 않는다.** 그 도메인의 유스케이스(port.in)를 호출한다.

## 서비스 목록

| 서비스 | 포트 | 책임 | 소유 데이터 | 도입 단계 |
|---|---|---|---|---|
| `portal-service` | 8080 | Thymeleaf 화면, 로그인 진입점, 하위 서비스 호출·조합(BFF) | 없음 | 01 |
| `core-service` | 8081 | 조직·인증·공지·결재·메일·첨부·감사 로그 업무 규칙과 API | PostgreSQL `corework_core` | 01 |
| `notification-service` | 8082 | 업무 이벤트 구독, 알림 생성·읽음 처리 | PostgreSQL `corework_notification` | 10 |
| `search-service` | 8083 | 검색 색인 반영, 통합 검색 | Elasticsearch | 11 |
| `batch-service` | 8084 | 정기 집계·대량 정리 | (미정) | 14, 필요할 때만 |

## core-service 내부 도메인

| 도메인 패키지 | 내용 | 구현 단계 |
|---|---|---|
| `organization` | 부서, 임직원, 직급, 역할 | 04 |
| `auth` | 로그인 사용자, 권한 | 05 |
| `notice` | 공지 | 03, 06 |
| `approval` | 전자결재 | 07 |
| `attachment` | 첨부파일 | 08 |
| `mail` | 사내 메일 | 09 |
| `audit` | 감사 로그 | 공통 |

## 요청 흐름 (1차 구현)

```
브라우저 → portal-service(8080) → RestClient → core-service(8081) → PostgreSQL(corework_core)
```

## 아직 열려 있는 항목

- [ ] 포털 세션 저장 위치와 core로 사용자 정보를 전달하는 방식 → 05단계, [security-architecture](security-architecture.md)
