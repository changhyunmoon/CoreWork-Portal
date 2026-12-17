# 서비스 간 통신

> 상태: 🟥 초안

## 원칙

- **즉시 응답이 필요한 조회** → RestClient (동기)
- **결재 승인 등 후속 처리 이벤트** → Kafka (비동기)

## 동기 호출 (RestClient)

- [ ] 내부 API URL 규칙 (예: `/internal/v1/...`)
- [x] 타임아웃: portal → core 연결 1초, 응답 3초 (`corework.clients.core.*`). 재시도는 하지 않음 — 조회 실패는 화면에 실패로 표시
- [ ] 서비스별 타임아웃 조정 — 12단계 대시보드에서 위젯별로 측정 후
- [ ] 장애 시 처리 (위젯별 실패 표시, fallback) — "조회 실패가 0건으로 보이지 않게"
- [ ] 사용자 정보 전달 방식 (헤더, 토큰 등) → [security-architecture](security-architecture.md)
- [x] 요청 추적: Micrometer Tracing이 W3C `traceparent` 헤더로 자동 전파 → [observability](observability.md)

## 비동기 이벤트 (Kafka)

- [ ] 토픽 네이밍 규칙
- [ ] 이벤트 메시지 공통 형식 (eventId, eventType, occurredAt, payload…)
- [ ] 저장 후 발행 실패 대응 (Transactional Outbox 등)
- [ ] 중복 수신 대응 (멱등 처리 키)
- [ ] 재처리·DLT 정책

## 이벤트 목록 (확정 후 작성)

| 이벤트 | 발행 서비스 | 구독 서비스 | 트리거 |
|---|---|---|---|
| | | | |
