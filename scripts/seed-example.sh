#!/usr/bin/env bash
# Fill the current repository with the fictional "완주클럽" team's example backlog:
# 10 user-story issues in priority order, Sprint 1 issues closed after the review,
# a planning poker comment, and the Sprint 1 goal on its milestone.
# Run setup-labels.sh and create-sprints.sh (at least 3 sprints) first.
# Usage: ./scripts/seed-example.sh
set -euo pipefail

here="$(cd "$(dirname "$0")/.." && pwd)"
repo="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"

milestone_number() {
  gh api "repos/$repo/milestones?state=all&per_page=100" --jq ".[] | select(.title==\"$1\") | .number"
}

for s in "Sprint 1" "Sprint 2" "Sprint 3"; do
  [[ -n "$(milestone_number "$s")" ]] || { echo "missing milestone: $s (run create-sprints.sh first)" >&2; exit 1; }
done

declare -a closed_issues=()
poker_issue=""

while IFS='|' read -r file title estimate milestone state; do
  [[ -z "$file" ]] && continue
  args=(--repo "$repo" --title "$title" --body-file "$here/example/backlog/$file" --label "user-story")
  if [[ "$estimate" == "-" ]]; then
    args+=(--label "needs-estimate" --label "needs-refinement")
  else
    args+=(--label "estimate: $estimate")
  fi
  if [[ -n "$milestone" ]]; then args+=(--milestone "$milestone"); fi
  url="$(gh issue create "${args[@]}")"
  echo "created: $url  $title"
  if [[ "$state" == "closed" ]]; then closed_issues+=("$url"); fi
  if [[ "$file" == "05-progress.md" ]]; then poker_issue="$url"; fi
done < "$here/example/backlog.txt"

if [[ -n "$poker_issue" ]]; then
  gh issue comment "$poker_issue" --repo "$repo" --body-file - <<'EOF'
**플래닝 포커 기록**

| 사람 | 첫 카드 | 이유 |
|---|---|---|
| 준호 | 8 | 진도 단위가 책 쪽수, 강의 수, 문제 수로 제각각이라 걱정됨 |
| 서연 | 2 | 지난 회사에서 비슷한 기록 화면을 만들어 봄 |
| 도윤 | 5 | 입력 화면은 쉽지만 주 단위 집계가 필요함 |

진도 단위를 "퍼센트 하나"로 단순하게 시작하기로 하고 **5**로 합의했습니다. 추정은 약속이 아니므로 상황에 따라 바뀔 수 있습니다.
EOF
fi

for url in ${closed_issues[@]+"${closed_issues[@]}"}; do
  gh issue close "$url" --repo "$repo" --reason completed \
    --comment "Sprint 1 리뷰에서 완료를 확인했습니다. 기록: docs/sprints/sprint-01/review.md"
done

s1="$(milestone_number "Sprint 1")"
gh api -X PATCH "repos/$repo/milestones/$s1" \
  -f description="스프린트 목표: 새 사용자가 가입하고 스터디 방을 만들어 친구를 초대할 수 있다." \
  -f state="closed" >/dev/null
s2="$(milestone_number "Sprint 2")"
gh api -X PATCH "repos/$repo/milestones/$s2" \
  -f description="스프린트 목표: (Sprint 2 플래닝에서 한 문장으로 적어 주세요)" >/dev/null

echo "example backlog ready"
