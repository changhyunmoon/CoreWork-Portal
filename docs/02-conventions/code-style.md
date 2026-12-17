# 코드 스타일

> 상태: 🟩 확정

## 포맷

- **Spotless + palantir-java-format** (Google Java Style 기반, 4칸 들여쓰기). 커밋 전 `./gradlew spotlessApply`.
- 인코딩 UTF-8, 줄바꿈 LF (`.editorconfig`, `.gitattributes`).
- import는 와일드카드(`*`)를 쓰지 않는다.

## Java

| 항목 | 규칙 |
|---|---|
| `record` | Request/Response DTO, Command/Query, 이벤트, 값 객체에 사용 |
| `var` | 오른쪽에서 타입이 분명할 때만 (`var notices = new ArrayList<Notice>()`) |
| `Optional` | 반환 타입에만. 필드·파라미터에는 쓰지 않는다 |
| null | 패키지마다 `package-info.java`에 JSpecify `@NullMarked`. null 가능 값만 `@Nullable` |
| 생성자 주입 | `final` 필드 + 생성자 주입만. 필드 주입(`@Autowired` 필드) 금지 |
| 접근 제한 | 필요한 만큼만 공개. 유스케이스 구현 클래스는 가능하면 package-private |

## Lombok

| 허용 | 금지 |
|---|---|
| `@Getter`, `@RequiredArgsConstructor`, `@NoArgsConstructor(access = AccessLevel.PROTECTED)` | `@Data`, `@Setter`, `@AllArgsConstructor`, `@EqualsAndHashCode`(엔티티), `@ToString`(연관관계 포함 엔티티) |

`@Builder`는 필요한 경우 생성자 위에만, 필수 값 검증은 생성자에서 한다.

## 주석

- "무엇을"이 아니라 "왜"를 쓴다. 코드로 드러나는 설명은 쓰지 않는다.
- 유스케이스 인터페이스(port.in)에는 업무 의미를 Javadoc 한 줄로 적는다.
