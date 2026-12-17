# 패키지 구조

> 상태: 🟩 확정 · [헥사고날 아키텍처](../01-architecture/hexagonal-architecture.md)를 따른다.

## 규칙

- 최상위 패키지: `com.corework.<서비스>` (예: `com.corework.core`, `com.corework.portal`)
- **도메인 우선**: 도메인 패키지 아래에 계층을 둔다. 나중에 도메인을 다른 서비스로 옮길 때 패키지째 옮긴다.

## core-service

```
com.corework.core
├── CoreApplication.java
├── notice
│   ├── domain                      # Notice (JPA 엔티티 겸 도메인), 값 객체, 도메인 예외
│   ├── application
│   │   ├── port
│   │   │   ├── in                  # SearchNoticeUseCase, GetNoticeUseCase, Command/Query record
│   │   │   └── out                 # LoadNoticePort, SearchNoticePort
│   │   └── service                 # NoticeQueryService (유스케이스 구현, @Transactional)
│   └── adapter
│       ├── in
│       │   └── web                 # NoticeApiController, Request/Response record
│       └── out
│           └── persistence         # NoticePersistenceAdapter, NoticeRepository(Spring Data), NoticeQueryRepository(QueryDSL)
├── organization …                  # 같은 구조
└── global
    ├── config                      # JPA·QueryDSL·Web 설정
    └── error                       # core 전용 ErrorCode 등
```

## portal-service

```
com.corework.portal
├── PortalApplication.java
├── notice
│   ├── adapter
│   │   ├── in
│   │   │   └── web                 # NoticePageController (Thymeleaf 화면)
│   │   └── out
│   │       └── client              # CoreNoticeClient (RestClient)
│   └── application …               # 화면 조합 로직이 생기면 추가
└── global
    ├── config                      # RestClient, Thymeleaf 설정
    └── error                       # 화면용 오류 처리
```

portal에는 업무 규칙이 없으므로 `domain` 패키지를 두지 않는다.

## 컨트롤러 구분

| 종류 | 위치 | 이름 | 응답 |
|---|---|---|---|
| 화면 | portal `adapter.in.web` | `~PageController` | Thymeleaf 뷰 |
| 화면용 AJAX | portal `adapter.in.web` | `~AjaxController` | JSON |
| 업무 API | core `adapter.in.web` | `~ApiController` | JSON |
