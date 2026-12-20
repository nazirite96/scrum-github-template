# 스크럼 GitHub 템플릿

GitHub 이슈, 라벨, 마일스톤, 프로젝트 보드만으로 스크럼을 한 바퀴 돌려 보는 예시 저장소입니다.
가상의 「포포 제국」 원정대가 비전은 **우주 정복**, 첫 분기 목표는 **지구 정복**, 첫 스프린트 목표는 **한국 정복**으로 잡고, 첫 스프린트를 마친 상태까지 들어 있습니다.

- 슬라이드로 먼저 보기: [스크럼 한 바퀴](https://nazirite96.github.io/scrum-github-template/slides/) (19장, `N` 발표자 노트, `P` 발표자 창)
- 문서로 보기: [docs/](docs/index.md)
- 예시 백로그: 이 저장소의 [Issues](../../issues)와 [Milestones](../../milestones)

> 「포포 제국」, 「포포 원정대」와 등장인물은 이 저장소를 위해 만든 가상의 예시입니다.
> 개념 설명은 유튜브 채널 「일하는 우리(working us,)」의 스크럼 영상 시리즈를 참고했습니다([참고 자료](#참고-자료)).

## 스크럼을 GitHub에 옮기면

| 스크럼 | 이 저장소에서 | 예시 |
|---|---|---|
| 비전 | `docs/vision.md` 한 문장 | [vision.md](docs/vision.md) |
| 로드맵 | `docs/roadmap.md` 분기별 굵직한 일 3개 | [roadmap.md](docs/roadmap.md) |
| 프로덕트 백로그 | `user-story` 라벨이 붙은 열린 이슈, 순서는 프로젝트 보드에서 정함 | [product-backlog.md](docs/product-backlog.md) |
| 유저 스토리 | 이슈 템플릿 「유저 스토리」 (누가 · 왜 · 무엇을) | [템플릿](.github/ISSUE_TEMPLATE/user-story.yml) |
| 플래닝 포커 | 이슈 댓글로 카드를 공개하고, 합의한 숫자를 `estimate: N` 라벨로 붙임 | [planning-poker.md](docs/planning-poker.md) |
| 릴리즈 플래닝 | 마일스톤 `Sprint 1`, `Sprint 2`, … 에 이슈를 나눠 넣음 | [release-plan.md](docs/release-plan.md) |
| 스프린트 백로그 | 이번 스프린트 마일스톤에 묶인 이슈 | Sprint 2 마일스톤 |
| 세부 할 일 | 이슈 본문의 체크리스트, 시간 단위 추정 | Sprint 1 이슈들 |
| 스프린트 목표 | 마일스톤 설명에 한 문장 | Sprint 1 마일스톤 |
| 데일리 스크럼 · 리뷰 · 회고 | `docs/sprints/sprint-NN/` 에 기록 | [sprint-01](docs/sprints/sprint-01/) |

스프린트 하나가 어떻게 돌아가는지는 [docs/sprint-guide.md](docs/sprint-guide.md)에 정리했습니다.

## 내 팀에서 쓰기

준비물은 [GitHub CLI](https://cli.github.com/)(`gh`)와 로그인입니다.

1. 이 저장소 위쪽의 **Use this template** 버튼으로 내 저장소를 만들고 내려받습니다.
2. 저장소 폴더 안에서 라벨을 만듭니다.
   ```bash
   ./scripts/setup-labels.sh
   ```
3. 스프린트 마일스톤을 만듭니다. 첫 스프린트가 시작하는 월요일 날짜, 스프린트 개수, 스프린트 길이(주)를 넘깁니다.
   ```bash
   ./scripts/create-sprints.sh 2027-01-04 6 2
   ```
4. (선택) 포포 원정대 예시 백로그를 내 저장소에 그대로 만들어 보고 싶다면 실행합니다. 이슈 10개가 생기고, 그 가운데 3개는 완료 상태로 닫힙니다.
   ```bash
   ./scripts/seed-example.sh
   ```
5. 프로젝트 보드를 만듭니다. 이 단계는 화면에서 하는 편이 간단합니다.
   - 저장소의 **Projects** 탭 → **New project** → **Board**
   - 열 이름을 `Product Backlog`, `Sprint Backlog`, `In Progress`, `Done`으로 바꿉니다.
   - **+ Add item**으로 `user-story` 이슈를 모두 넣고, `Product Backlog` 열 안에서 우선순위대로 위아래를 정렬합니다.
   - 명령줄로 만들려면 먼저 `gh auth refresh -s project`로 권한을 추가해야 합니다.
6. `docs/vision.md`와 `docs/roadmap.md`를 내 팀 내용으로 고쳐 씁니다. 빈 양식은 [docs/templates/](docs/templates/)에 있습니다.

## 폴더 구조

```text
.github/ISSUE_TEMPLATE/   유저 스토리 이슈 양식
docs/                     비전, 로드맵, 백로그, 플래닝 포커, 릴리즈 플래닝, 스프린트 안내
docs/sprints/sprint-01/   포포 원정대의 첫 스프린트(한국 정복) 기록(플래닝, 데일리 스크럼, 리뷰, 회고)
docs/templates/           빈 양식
docs/slides/              「스크럼 한 바퀴」 슬라이드(GitHub Pages로 공개)
example/                  seed-example.sh 가 만드는 예시 이슈 본문
scripts/                  라벨·마일스톤·예시 이슈 생성 스크립트, 슬라이드 생성 스크립트
```

## 슬라이드 다시 만들기

`docs/slides/index.html`은 `scripts/build_deck.py`가 생성합니다.
[modulabs-slides](https://github.com/nazirite96/modulabs-slides) 스킬의 `modulabs-red` 템플릿이 필요하고,
기본 위치(`~/.claude/skills/modulabs-slides/templates/modulabs-red`)가 아니라면 `MODULABS_TPL` 환경 변수로 경로를 지정합니다.

```bash
python3 scripts/build_deck.py
```

## 참고 자료

개념과 단계 구성은 유튜브 채널 「일하는 우리(working us,)」의 스크럼 영상을 참고했습니다.

1. [5분만에 애자일(Agile)의 대표주자 스크럼(Scrum) 완벽 마스터하기](https://www.youtube.com/watch?v=2ukuT00ubuk)
2. [스크럼 1단계. 비전 설정하기](https://www.youtube.com/watch?v=S4n5lr0Az1Y)
3. [스크럼 2단계. 로드맵 & 프로덕트 백로그](https://www.youtube.com/watch?v=0v7_lVadZ9E)
4. [스크럼 3단계. 유저스토리(Userstory)](https://www.youtube.com/watch?v=_vyhlcK3zK4)
5. [스크럼 4단계. 플래닝 포커(Planning Poker)](https://www.youtube.com/watch?v=iVDkDpyAVRk)
6. [스크럼 5단계. 릴리즈 플래닝](https://www.youtube.com/watch?v=y3QKByTPVfw)
7. [스크럼 6단계. 스프린트 개요](https://www.youtube.com/watch?v=6YsgggG_hdM)
8. [스크럼 7단계. 스프린트 플래닝과 스프린트 백로그](https://www.youtube.com/watch?v=1zdK5zVs-Cc)

## 라이선스

문서, 양식, 스크립트는 [MIT 라이선스](LICENSE)로 자유롭게 고쳐 쓸 수 있습니다.
슬라이드의 모두의연구소 로고(`docs/slides/assets/modulabs-logo-white.png`)는 모두의연구소의 상표이므로 이 라이선스에 포함되지 않습니다.
