---
name: corework-git
description: CoreWork Portal 저장소에서 브랜치 생성, 커밋, 구현 작업의 GitHub PR 생성(학습 내용·구현 이유 정리), 작은 변경의 main 병합, push를 프로젝트 Git 규칙(docs/02-conventions/git-convention.md)에 맞게 처리한다. 이 저장소에서 "커밋해줘", "브랜치 만들어줘", "커밋 메시지 써줘", "변경사항 정리해서 올려줘", "PR 올려줘", "PR 만들어줘", "main에 합쳐줘", "push해줘", "PR 병합했어", "작업 저장해줘", "단계 끝났어"처럼 git 이력을 남기는 요청이 오면 git 명령을 실행하기 전에 반드시 이 스킬을 사용한다. 커밋을 나누는 방법이나 메시지 문구만 묻는 경우에도 사용한다.
---

# CoreWork Git 작업

이 저장소의 git 이력은 단계별 학습·성능 개선 기록이자 포트폴리오다. 나중에 "언제, 왜 이렇게 바꿨는지"를 이력만 보고 따라갈 수 있도록 브랜치 이름과 커밋 메시지를 일정한 형식으로 남긴다.

규칙 원본은 `docs/02-conventions/git-convention.md`다. 이 스킬과 문서가 다르면 문서를 따르고, 차이를 사용자에게 알린다.

## 1. 현재 상태 파악

```bash
git status --short
git branch --show-current
git diff --stat            # 추적 중인 파일 변경
git log --oneline -5       # 최근 메시지 형식 참고
```

어느 단계 작업인지는 `docs/05-implementation/README.md`의 진행 현황(`진행 중` 단계)에서 확인한다.

## 2. 브랜치

형식: `<type>/<단계 두 자리>-<영문 kebab-case 설명>`

| 예 | 의미 |
|---|---|
| `feat/01-dev-environment` | 01단계 개발 환경 |
| `feat/03-notice-search` | 03단계 공지 검색 |
| `fix/07-approval-concurrency` | 07단계 결재 동시성 버그 |
| `docs/00-conventions` | 특정 단계에 속하지 않는 문서·준비 작업은 `00` |

- 지금 `main`에 있고 코드·문서를 바꿀 작업이면, 커밋하기 전에 작업 브랜치를 만든다: `git switch -c <branch>`. main은 "항상 빌드가 통과하는 상태"로 두기 위해서다.
- 이미 그 단계의 작업 브랜치에 있으면 그대로 쓴다.
- 이름은 `python .claude/skills/corework-git/scripts/check_git_names.py branch <이름>`으로 확인한다.

## 3. 커밋 나누기

한 커밋에는 한 가지 이유의 변경만 담는다. 되돌리거나 리뷰할 때 단위가 되기 때문이다.

- 나누는 기준: 빌드 설정 / 공통 라이브러리 / 서비스별 / 인프라 / 문서처럼 **변경 이유**가 다른 덩어리.
- 같은 이유의 코드와 그 문서는 한 커밋에 함께 넣어도 된다 (예: 기능 + 그 기능의 도메인 문서 갱신).
- 여러 커밋으로 나눌 때는 실행 전에 커밋 계획(커밋별 메시지 제목과 파일 묶음)을 짧게 보여 준다. 하나로 충분하면 바로 진행한다.
- 파일은 `git add <경로>`로 명시해서 올린다. `git add -A`/`git add .`는 의도하지 않은 파일이 섞이기 쉬워 쓰지 않는다.

## 4. 커밋 전 점검

1. **비밀값 제외** — 다음이 staged 목록(`git diff --cached --name-only`)에 있으면 커밋하지 말고 알린다: `infra/.env`, `.env`, `.claude/settings.local.json`, `*.p12`, `*.jks`, 비밀번호·토큰이 들어 있는 파일.
2. **빌드** — Java·Gradle 파일이 바뀌었으면 `./gradlew spotlessApply` 후 `./gradlew build`가 통과해야 한다. 실패하면 커밋하지 않고 결과를 보고한다. 문서만 바뀌었으면 생략한다.
3. **문서 동기화** — 단계 작업을 마무리하는 커밋이면 `docs/05-implementation/`의 작업 지시서 결과와 README 진행 현황이 갱신됐는지 확인한다.

## 5. 커밋 메시지

```
<Type>(<scope>): <한글 요약>

<본문: 무엇을 왜 바꿨는지. 필요할 때만>

Refs: <관련 문서 경로>            (선택)
Co-Authored-By: <AI 공동 작성자>   (AI가 작성에 참여한 경우)
```

**Type** — 커밋 메시지에서는 첫 글자를 대문자로 쓴다 (`Feat`, `Fix` …). 브랜치 이름의 type은 소문자 그대로다.

| Type | 용도 |
|---|---|
| Feat | 기능 추가 |
| Fix | 버그 수정 |
| Refactor | 동작 변화 없는 구조 개선 |
| Perf | 성능 개선 (측정 결과는 본문이나 Refs로 `docs/06-performance/results/` 링크) |
| Test | 테스트만 추가·수정 |
| Docs | 문서만 변경 |
| Build | 빌드 설정·의존성·Gradle |
| Chore | 그 밖의 것 (설정 파일, 스크립트 등) |

**scope** — 변경이 한 곳에 모여 있으면 그 이름을 쓰고, 여러 곳에 걸치면 생략한다.

- 도메인: `notice`, `approval`, `mail`, `organization`, `auth`, `attachment`, `audit`, `notification`, `search`, `dashboard`
- 모듈·영역: `core`, `portal`, `build-logic`, `infra`, `docs`
- 도메인 안의 변경이면 서비스보다 도메인 이름을 우선한다 (`core`보다 `notice`).

**제목**

- 50자 이하, 마침표 없음.
- 한글로, "무엇을 했는지"를 명사형으로 끝낸다: `~추가`, `~수정`, `~분리`, `~적용`, `~정리`. (`~했다`, `~합니다` 금지)
- 파일 이름 나열보다 변경의 의미를 쓴다.

**본문** — 제목만으로 이유가 드러나지 않을 때 쓴다. 72자에서 줄바꿈하고, 여러 항목은 `- `로 나열한다. 코드를 보면 알 수 있는 "어떻게"보다 "왜"와 고려한 대안을 남긴다.

**Co-Authored-By** — 이 대화에서 AI가 코드나 문서 작성에 참여했으면 넣는다. 현재 세션이 알려 준 공동 작성자 줄이 있으면 그것을 그대로 쓰고, 없으면 `Co-Authored-By: Claude <noreply@anthropic.com>`을 쓴다. 사용자가 직접 작성한 변경만 커밋할 때는 넣지 않는다.

**실행 방법** — 한글과 여러 줄이 깨지지 않도록 메시지를 파일로 써서 검사한 뒤 그 파일로 커밋한다.

```bash
MSG="$(mktemp)"
cat > "$MSG" <<'MSG_EOF'
Feat(notice): 공지 제목 검색 API 추가

- QueryDSL로 제목 부분 일치 검색과 페이지 조회 구현
- count 쿼리를 분리해 목록 조회와 독립적으로 최적화할 수 있게 함

Refs: docs/04-domains/notice.md
Co-Authored-By: Claude <noreply@anthropic.com>
MSG_EOF
python .claude/skills/corework-git/scripts/check_git_names.py message "$MSG" && git commit -F "$MSG"
```

검사가 실패하면 메시지를 고쳐서 다시 검사한다.

## 6. 마무리 방식 고르기

이 프로젝트는 학습이 목표다. 구현 작업은 PR 본문에 "무엇을 배웠고 왜 이렇게 구현했는지"를 남기고, 사용자가 GitHub에서 직접 읽어 본 뒤 병합한다. 사소한 문서·설정 변경까지 PR을 쓰면 기록할 내용 없이 절차만 늘어나므로 로컬에서 병합한다.

| 브랜치의 커밋 Type | 마무리 방식 |
|---|---|
| `Feat`, `Fix`, `Refactor`, `Perf`, `Test`, `Build` 가 하나라도 있음 (구현 작업) | **7. PR** |
| `Docs`, `Chore` 만 있음 (작은 문서·설정 변경) | **8. 로컬 병합** |

애매하면 사용자에게 어느 쪽으로 할지 묻는다.

## 7. PR (구현 작업)

사용자가 "PR 올려줘", "올려줘"처럼 요청할 때 진행한다. **PR 병합은 사용자가 GitHub에서 직접 한다.** Claude는 PR을 병합하지 않는다 (`gh pr merge` 금지).

### 7-1. 준비

1. `./gradlew build` 통과 확인. 실패하면 PR을 만들지 않고 보고한다.
2. 작업 지시서(`docs/05-implementation/NN-*.md`)의 결과·검증 항목이 갱신됐는지 확인한다.
3. **학습 노트 확인** — 사용자가 Notion에 정리한 학습 노트가 PR 본문의 핵심 재료다.
   - 이 대화에서 Notion 링크를 받았으면 Notion 도구(fetch)로 읽는다.
   - 받지 못했으면 "이번 작업의 학습 노트 Notion 링크가 있나요?"라고 한 번 묻는다. 없으면 대화에서 의논한 내용으로 쓰고, 그렇게 했다고 알린다.

### 7-2. PR 제목

squash merge를 쓰므로 **PR 제목이 main 에 남는 커밋 제목**이 된다. 커밋 메시지 제목과 같은 형식(`<Type>(<scope>): <한글 요약>`, 50자 이하)으로 쓰고 검사한다.

```bash
T="$(mktemp)"; printf '%s\n' "Feat(portal): core 호출 실패를 오류 응답으로 변환" > "$T"
python .claude/skills/corework-git/scripts/check_git_names.py message "$T"
```

Type은 PR 전체의 성격으로 고른다 (기능 추가가 중심이면 `Feat`, 브랜치에 `Build`·`Docs` 커밋이 섞여 있어도).

### 7-3. PR 본문

`.github/pull_request_template.md` 의 섹션을 그대로 채운다. 본문은 나중에 이 PR만 읽고도 "왜 이렇게 만들었는지"를 다시 공부할 수 있게 쓰는 것이 목적이다.

| 섹션 | 쓰는 내용 |
|---|---|
| 개요 | 단계, 작업 지시서 경로, 한 줄 요약 |
| 구현 내용 | 바뀐 것을 기능 단위로. 파일 나열이 아니라 의미 |
| 왜 이렇게 구현했나 | 결정마다 선택 / 고려한 대안 / 이유. 대화에서 의논하고 고른 근거를 그대로 옮긴다 |
| 학습 내용 | 학습 노트의 핵심 개념을 3~7줄로 요약하고, 노트 링크를 단다. 노트 전체를 복사하지 않는다 |
| 검증 | 빌드 결과, 직접 실행해 확인한 것(명령·응답). 테스트를 생략했으면 생략했다고 쓴다 |
| 참고 문서 | ADR, docs 경로 |
| 남은 과제 | 미룬 것, 다음 단계로 넘긴 것 |

- 사용자가 쓴 학습 내용을 사실과 다르게 바꾸지 않는다. 학습 노트에서 틀린 내용을 발견하면 PR에 넣기 전에 사용자에게 알린다.
- 저장소는 공개다. Notion 노트에 회사 정보·개인 정보·비밀값이 있으면 PR에 옮기지 않고 사용자에게 알린다.

### 7-4. 생성

```bash
git push -u origin <branch>
git log --oneline origin/main..HEAD          # PR에 들어갈 커밋 확인
BODY="$(mktemp)"                              # 7-3 의 본문을 파일로 작성
gh pr create --base main --head <branch> --title "<PR 제목>" --body-file "$BODY"
```

만든 PR 주소를 사용자에게 알린다. 병합 전에 수정할 것이 생기면 같은 브랜치에 커밋을 추가하고 push하면 PR에 반영된다. 본문 수정은 `gh pr edit <번호> --body-file <파일>`.

### 7-5. 사용자가 병합한 뒤

사용자가 "병합했어"라고 하면 정리한다.

```bash
gh pr view <번호> --json state --jq .state   # MERGED 인지 확인
git switch main
git pull --ff-only origin main
git branch -D <branch>                       # squash 라서 -d 는 '병합 안 됨'으로 거부된다. MERGED 확인 후에만 -D
git fetch --prune origin                     # GitHub에서 지운 원격 브랜치 정리
```

## 8. 로컬 병합 (작은 문서·설정 변경)

사용자가 병합이나 업로드를 요청했을 때만 한다.

```bash
git switch main
git merge --no-ff <branch>            # 기본 메시지 "Merge branch '<branch>'" 사용
git branch -d <branch>
git push origin main                  # 사용자가 push를 요청한 경우
```

작업 브랜치는 원격에 올리지 않는다.

## 9. push 공통 규칙

- push는 사용자가 "올려줘", "push해줘", "PR 올려줘"처럼 **명시적으로 요청할 때만** 한다. 원격 저장소는 공개 이력이라 되돌리기 어렵다.
- 원격에 올리는 것은 **main**(로컬 병합 후)과 **PR용 작업 브랜치**뿐이다.
- `--force` / `--force-with-lease`는 사용자가 이유와 함께 요청하지 않는 한 쓰지 않는다. PR 브랜치도 마찬가지로, 고칠 것은 새 커밋으로 추가한다.
- push 전에 올라갈 커밋을 보여 준다: `git log --oneline origin/main..HEAD`.

## 10. 보고

작업 후에는 다음을 짧게 알린다.

- 현재 브랜치, 만든 커밋 목록(`git log --oneline` 형식)
- 빌드·검사 결과 (생략했다면 생략한 이유)
- PR을 만들었으면 PR 주소와 "병합은 GitHub에서 직접" 안내. push를 안 했으면 "push는 하지 않음"

## 예시

| 변경 내용 | 좋은 제목 | 나쁜 제목 (이유) |
|---|---|---|
| 공지 목록에 페이지 처리 추가 | `Feat(notice): 공지 목록 페이지 처리 추가` | `update NoticeController.java` (영어·파일명 나열) |
| QueryDSL 버전 7.8.2 → 7.8 | `Build: QueryDSL 버전을 apt 배포된 7.8로 고정` | `build: 버전 수정했습니다.` (소문자 type·이유 없음·존댓말·마침표) |
| 결재 동시 승인 버그 | `Fix(approval): 동시 승인 시 이력 중복 저장 수정` | `Fix: 버그 수정` (무엇인지 알 수 없음) |
| 인덱스 추가로 메일 검색 개선 | `Perf(mail): 받은메일함 조회 복합 인덱스 추가` | `Feat(mail): 인덱스` (type 오용) |
| ADR 작성 | `Docs: 서비스 경계 ADR-0001 작성` | `Docs(docs): ADR` (scope 중복·내용 없음) |
