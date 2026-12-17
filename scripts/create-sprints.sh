#!/usr/bin/env bash
# Create sprint milestones "Sprint 1", "Sprint 2", ... in the current repository.
# Usage: ./scripts/create-sprints.sh START_MONDAY [COUNT] [WEEKS]
#   START_MONDAY  first day of Sprint 1, YYYY-MM-DD
#   COUNT         number of sprints (default 6, about 3 months of 2-week sprints)
#   WEEKS         sprint length in weeks (default 2)
# Existing milestones with the same title are left untouched.
set -euo pipefail

start="${1:?usage: create-sprints.sh START_MONDAY [COUNT] [WEEKS]}"
count="${2:-6}"
weeks="${3:-2}"
repo="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"

existing="$(gh api "repos/$repo/milestones?state=all&per_page=100" --jq '.[].title')"

for i in $(seq 1 "$count"); do
  title="Sprint $i"
  if grep -qx "$title" <<<"$existing"; then
    echo "skip: $title (already exists)"
    continue
  fi
  # due date = Friday of the last week of this sprint
  due="$(python3 -c "import datetime as d,sys; s=d.date.fromisoformat(sys.argv[1]); w=int(sys.argv[2]); i=int(sys.argv[3]); print((s+d.timedelta(days=7*w*(i-1)+7*w-3)).isoformat())" "$start" "$weeks" "$i")"
  gh api "repos/$repo/milestones" \
    -f title="$title" \
    -f due_on="${due}T23:59:59Z" \
    -f description="스프린트 목표: (스프린트 플래닝에서 한 문장으로 적어 주세요)" >/dev/null
  echo "created: $title (due $due)"
done
