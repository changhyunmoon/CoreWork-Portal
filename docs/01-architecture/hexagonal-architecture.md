# 헥사고날 아키텍처

> 상태: 🟩 확정 · 근거: [ADR-0002](../03-decisions/0002-domain-model-with-jpa-entity.md)

## 원칙

- 결재 승인·반려 같은 **업무 규칙은 도메인**에 둔다.
- 외부 연동에 필요한 기능은 **포트**(interface)로 정의한다.
- 웹 요청 처리·DB 접근·메시지 송수신은 **어댑터**로 구현한다.

## 계층과 의존성 방향

```
adapter.in (web, messaging)  ──▶  application.port.in  ◀── application.service ──▶ application.port.out ◀── adapter.out (persistence, client, messaging)
                                                           │
                                                           ▼
                                                         domain
```

| 계층 | 담는 것 | 의존 가능 대상 |
|---|---|---|
| `domain` | 엔티티(JPA 엔티티 겸용), 값 객체, 도메인 규칙, 도메인 예외 | `jakarta.persistence`, 같은 도메인의 `domain`만 |
| `application.port.in` | 유스케이스 인터페이스, Command/Query 객체 | `domain` |
| `application.port.out` | 저장·조회·외부 호출 포트 인터페이스 | `domain` |
| `application.service` | 유스케이스 구현, **트랜잭션 경계** | `port.in`, `port.out`, `domain` |
| `adapter.in` | Controller, 메시지 리스너, Request/Response DTO | `port.in` |
| `adapter.out` | 영속성(Spring Data JPA, QueryDSL), 외부 HTTP·Kafka 클라이언트 | `port.out`, `domain` |

## 규칙

1. 도메인 클래스는 Spring(`org.springframework.*`)에 의존하지 않는다. JPA 어노테이션만 허용한다.
2. 도메인 상태는 setter가 아니라 업무 메서드로 바꾼다.
3. `@Transactional`은 `application.service`에만 붙인다.
4. Controller는 유스케이스 인터페이스에만 의존한다. 서비스 구현 클래스나 Repository를 주입받지 않는다.
5. 애플리케이션 서비스는 Spring Data Repository를 직접 쓰지 않고 `port.out`을 쓴다.
6. 어댑터끼리 직접 호출하지 않는다.
7. 유스케이스 인터페이스는 **기능 하나당 하나**로 만든다. 구현 클래스는 관련 유스케이스 여러 개를 구현할 수 있다.

## 규칙 검사

각 서비스에 ArchUnit 테스트를 두어 위 규칙 1, 3~6과 [도메인 간 직접 참조 금지](service-boundaries.md)를 검사한다.
