# 네이밍 규칙

> 상태: 🟩 확정 · 도메인 용어는 [용어집](../00-overview/glossary.md)을 따른다.

## 클래스

| 대상 | 규칙 | 예시 |
|---|---|---|
| 유스케이스 인터페이스 | `<동사><대상>UseCase` | `SearchNoticeUseCase`, `ApproveDocumentUseCase` |
| 유스케이스 입력 | `<동사><대상>Command`(변경) / `<동사><대상>Query`(조회) | `ApproveDocumentCommand`, `SearchNoticeQuery` |
| 유스케이스 구현 | `<대상>CommandService` / `<대상>QueryService` | `NoticeQueryService` |
| 출력 포트 | `Load<대상>Port`, `Save<대상>Port`, `Search<대상>Port` | `LoadNoticePort` |
| 영속성 어댑터 | `<대상>PersistenceAdapter` | `NoticePersistenceAdapter` |
| Spring Data Repository | `<대상>Repository` (adapter.out.persistence 안에만) | `NoticeRepository` |
| QueryDSL 구현 | `<대상>QueryRepository` | `NoticeQueryRepository` |
| 외부 호출 어댑터 | `<서비스><대상>Client` | `CoreNoticeClient` |
| 웹 DTO | `<동작><대상>Request` / `<대상><형태>Response` | `SearchNoticeRequest`, `NoticeDetailResponse` |
| 이벤트 | `<대상><과거분사>Event` | `DocumentApprovedEvent` |
| 예외 | `<상황>Exception` | `NoticeNotFoundException` |
| 오류 코드 enum | `<도메인>ErrorCode` | `NoticeErrorCode` |

## 메서드

| 대상 | 규칙 | 예시 |
|---|---|---|
| 조회 (반드시 있음) | `get~` — 없으면 예외 | `getNotice(id)` |
| 조회 (없을 수 있음) | `find~` — `Optional` 반환 | `findNotice(id)` |
| 목록·검색 | `search~` / `list~` | `searchNotices(query)` |
| 도메인 상태 변경 | 업무 동사 | `approve()`, `reject()`, `pin()`, `markAsRead()` |

## DB

| 대상 | 규칙 | 예시 |
|---|---|---|
| 테이블 | snake_case **단수** | `notice`, `approval_line` |
| 컬럼 | snake_case | `created_at`, `department_id` |
| PK | `id` | |
| FK 컬럼 | `<참조 테이블>_id` | `author_id` |
| sequence | `<테이블>_seq` | `notice_seq` |
| 인덱스 | `idx_<테이블>_<컬럼들>` | `idx_notice_created_at` |
| 유니크 | `uk_<테이블>_<컬럼들>` | |
| FK 제약 | `fk_<테이블>_<참조 테이블>` | |

## 기타

| 대상 | 규칙 | 예시 |
|---|---|---|
| URL 경로 | kebab-case, 복수형 리소스 | `/api/v1/notices`, `/approval-documents` |
| JSON 필드 | camelCase | `createdAt` |
| Thymeleaf 템플릿 | `templates/<도메인>/<화면>.html` | `templates/notice/list.html` |
| JS 파일 | `static/js/<도메인>/<화면>.js` | `static/js/notice/list.js` |
| 설정 프로필 | `local`, `test` | `application-local.yml` |
