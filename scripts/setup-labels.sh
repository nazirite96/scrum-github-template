#!/usr/bin/env bash
# Create the labels used by this scrum template in the current repository.
# Usage: ./scripts/setup-labels.sh            (run inside the repository folder)
#        REPO=owner/name ./scripts/setup-labels.sh
set -euo pipefail

repo_flag=()
if [[ -n "${REPO:-}" ]]; then repo_flag=(--repo "$REPO"); fi

label() {
  gh label create "$1" --color "$2" --description "$3" --force ${repo_flag[@]+"${repo_flag[@]}"}
}

label "user-story"       "31538F" "프로덕트 백로그의 할 일 (누가, 왜, 무엇을)"
label "needs-estimate"   "FBCA04" "플래닝 포커로 아직 추정하지 않음"
label "needs-refinement" "C5DEF5" "아직 대강 적은 할 일, 다듬기 필요"

for n in "1/2" 1 2 3 5 8 13; do
  label "estimate: $n" "F98386" "플래닝 포커로 합의한 작업 일수: $n"
done

echo "labels ready"
