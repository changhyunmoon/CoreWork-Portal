"""CoreWork Portal 브랜치 이름·커밋 메시지 형식 검사.

사용법:
  python check_git_names.py branch <브랜치 이름>
  python check_git_names.py message <커밋 메시지 파일>

규칙 원본: docs/02-conventions/git-convention.md
문제가 없으면 "OK"를 출력하고 0으로 끝난다. 문제가 있으면 항목을 출력하고 1로 끝난다.
"""

import re
import sys

TYPES = ("feat", "fix", "refactor", "perf", "test", "docs", "build", "chore")  # 브랜치: 소문자
COMMIT_TYPES = tuple(t.capitalize() for t in TYPES)  # 커밋 메시지: 첫 글자 대문자 (Feat, Fix, ...)
BRANCH_RE = re.compile(rf"^({'|'.join(TYPES)})/\d{{2}}-[a-z0-9]+(-[a-z0-9]+)*$")
HEADER_RE = re.compile(rf"^({'|'.join(COMMIT_TYPES)})(\([a-z0-9-]+\))?: \S.*$")
LOWER_TYPE_RE = re.compile(rf"^({'|'.join(TYPES)})(\(|:)")
HEADER_MAX = 50  # 글자 수 (한글 1자 = 1)
BODY_MAX = 72
PAST_TENSE_RE = re.compile(r"(했다|하였다|했음|됐다|되었다|합니다|했습니다)\.?$")
TRAILER_RE = re.compile(r"^Co-Authored-By: .+ <.+>$")


def check_branch(name: str) -> list[str]:
    if name == "main":
        return []
    if not BRANCH_RE.match(name):
        return [
            f"브랜치 이름 형식 불일치: '{name}' → '<type>/<단계 두 자리>-<영문 kebab-case>' "
            f"(예: feat/01-dev-environment), type: {', '.join(TYPES)}"
        ]
    return []


def check_message(text: str) -> list[str]:
    lines = [line.rstrip("\r") for line in text.splitlines() if not line.startswith("#")]
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return ["커밋 메시지가 비어 있음"]

    problems = []
    header = lines[0]
    if header.startswith("Merge "):
        return []  # git 기본 병합 메시지는 허용
    if LOWER_TYPE_RE.match(header):
        problems.append(f"type은 첫 글자를 대문자로: '{header.split(':')[0]}' → 예: Feat, Fix, Docs")
    elif not HEADER_RE.match(header):
        problems.append(
            f"제목 형식 불일치: '{header}' → '<Type>(<scope>): <한글 요약>', Type: {', '.join(COMMIT_TYPES)}"
        )
    if len(header) > HEADER_MAX:
        problems.append(f"제목이 {len(header)}자 → {HEADER_MAX}자 이하")
    if header.endswith("."):
        problems.append("제목 끝에 마침표를 쓰지 않음")
    if PAST_TENSE_RE.search(header):
        problems.append("제목은 '~추가', '~수정'처럼 명사형으로 끝냄 (과거형·존댓말 금지)")
    if len(lines) > 1 and lines[1].strip():
        problems.append("제목과 본문 사이에 빈 줄 필요")
    for i, line in enumerate(lines[2:], start=3):
        if len(line) > BODY_MAX and not TRAILER_RE.match(line) and "://" not in line:
            problems.append(f"{i}번째 줄이 {len(line)}자 → 본문은 {BODY_MAX}자 이하로 줄바꿈")
    return problems


def main() -> int:
    # Windows에서 파이프로 출력하면 시스템 인코딩(CP949)이 쓰여 한글이 깨지므로 UTF-8로 고정한다.
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3 or sys.argv[1] not in ("branch", "message"):
        print(__doc__)
        return 2
    kind, arg = sys.argv[1], sys.argv[2]
    if kind == "branch":
        problems = check_branch(arg)
    else:
        with open(arg, encoding="utf-8") as f:
            problems = check_message(f.read())
    if problems:
        print("\n".join(f"- {p}" for p in problems))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
