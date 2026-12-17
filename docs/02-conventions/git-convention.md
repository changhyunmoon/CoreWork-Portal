# Git 규칙

> 상태: 🟩 확정 · Claude Code에서는 프로젝트 스킬 `corework-git`이 이 규칙대로 처리한다.

이 프로젝트는 학습이 목표다. 구현 PR에는 "무엇을 배웠고 왜 이렇게 구현했는지"를 남겨, PR만 읽고도 다시 공부할 수 있게 한다.

## 브랜치

- `main` — 항상 빌드가 통과하는 상태. 직접 커밋하지 않는다.
- 작업 브랜치: `<type>/<단계 두 자리>-<영문 kebab-case>`
  - 예: `feat/01-dev-environment`, `fix/07-approval-concurrency`
  - 특정 단계에 속하지 않는 작업은 `00` — 예: `docs/00-conventions`
- 마무리 방식은 작업 종류로 정한다.

| 작업 | 방식 | 병합 |
|---|---|---|
| 구현 작업 (브랜치에 `Feat`·`Fix`·`Refactor`·`Perf`·`Test`·`Build` 커밋이 있음) | **GitHub PR** — 본문에 학습 내용과 구현 이유를 정리 ([PR 템플릿](../../.github/pull_request_template.md)) | 사람이 GitHub에서 **Squash merge**. PR 제목이 main의 커밋 제목이 된다 |
| 작은 문서·설정 변경 (`Docs`·`Chore`만) | 로컬 병합 `git merge --no-ff <branch>` | 로컬, 작업 브랜치는 원격에 올리지 않음 |

- PR 제목은 커밋 메시지 제목과 같은 형식(`<Type>(<scope>): <한글 요약>`)으로 쓴다.
- AI는 PR을 만들 수 있지만 병합하지 않는다.
- push: 사람이 명시적으로 요청할 때만. force push 금지.

## 커밋 메시지

```
<Type>(<scope>): <한글 요약>

<본문: 무엇을, 왜 — 필요할 때만, 72자 줄바꿈>

Refs: <관련 문서 경로>            (선택)
Co-Authored-By: <AI 공동 작성자>   (AI가 작성에 참여한 경우)
```

| Type | 용도 |
|---|---|
| Feat | 기능 추가 |
| Fix | 버그 수정 |
| Refactor | 동작 변화 없는 구조 개선 |
| Perf | 성능 개선 (측정 결과 링크) |
| Test | 테스트만 추가·수정 |
| Docs | 문서만 변경 |
| Build | 빌드 설정·의존성 |
| Chore | 기타 (설정 파일, 스크립트) |

- **Type**: 커밋 메시지에서는 첫 글자 대문자(`Feat`, `Fix` …). 브랜치 이름의 type은 소문자.
- **scope**: 도메인(`notice`, `approval` …) 또는 모듈·영역(`core`, `portal`, `build-logic`, `infra`, `docs`). 도메인 안의 변경이면 도메인 이름 우선. 여러 곳에 걸치면 생략.
- **제목**: 50자 이하, 마침표 없음, 명사형 종결(`~추가`, `~수정`, `~분리`). 과거형·존댓말 금지.
- **본문**: 제목만으로 이유가 드러나지 않을 때. "어떻게"보다 "왜"와 고려한 대안.
- **Co-Authored-By**: AI가 코드·문서 작성에 참여한 커밋에 넣는다.

예: `Feat(notice): 공지 제목 검색 API 추가`

## 규칙

- 한 커밋은 한 가지 이유의 변경만 담는다.
- 파일은 경로를 지정해 stage한다 (`git add -A` 지양).
- 코드가 바뀐 커밋은 `./gradlew build`(포맷·테스트 포함)가 통과해야 한다.
- 비밀값(`.env`, `.claude/settings.local.json`, 인증서·키 파일)은 커밋하지 않는다. 예시는 `.env.example`로 남긴다.

## 검사

```bash
python .claude/skills/corework-git/scripts/check_git_names.py branch <브랜치 이름>
python .claude/skills/corework-git/scripts/check_git_names.py message <메시지 파일>
```
