# 42 Common Core Portfolio — Design

- 작성일: 2026-12-02
- 소유자: Namyoung Kim (`namykim`, 42 Gyeongsan)
- 상태: 승인 대기

## 1. Intent

42 Gyeongsan Common Core에서 완료한 프로젝트를 **채용 담당자와 기술 면접관이 30초 안에 이해하고, 5분 안에 기술적 깊이를 확인할 수 있는 공개 포트폴리오**로 만든다.

현재 `common-core` 저장소의 README는 프로젝트 이름과 점수만 나열되어 있어 다음 문제가 있다.

- so_long이 빠져 있고, 실제로 구현하지 않은 FdF가 들어가 있다.
- 점수와 완료일이 없거나 `—`로 비어 있다.
- 각 프로젝트가 무엇을 하는지, 어떤 엔지니어링 역량을 보여주는지 설명이 없다.
- private 저장소 링크가 걸려 있어 외부에서는 404가 난다.

이 문서는 위 문제를 해결하는 공개 GitHub Pages 사이트와 README 허브의 설계를 정의한다.

## 2. Goals

1. 42를 모르는 채용 담당자도 각 프로젝트의 목적·난이도·성과를 이해할 수 있다.
2. 점수, 완료일, 검증 결과를 실제 42 intra 데이터 기준으로 표시한다.
3. 프로젝트별 기술적 의사결정과 트레이드오프를 보여준다.
4. private 소스는 공개하지 않으면서도 신뢰할 수 있는 근거(점수, 데모, 다이어그램, 제한된 코드 설명)를 제공한다.
5. 모바일·데스크톱에서 읽기 좋고, 인쇄해도 깨지지 않는 정적 사이트를 만든다.
6. 이후 Milestone 3+ 프로젝트를 같은 템플릿으로 계속 추가할 수 있다.

## 3. Non-goals

- 42 서브젝트의 전체 풀이 코드를 공개하지 않는다.
- private 저장소를 public으로 전환하지 않는다.
- 블로그, CMS, 로그인, 댓글, 검색 기능은 만들지 않는다.
- React/Next.js/Astro等의 빌드 파이프라인을 도입하지 않는다.
- 채용 지원용 이력서 PDF 자체를 대체하지 않는다. 사이트는 보조 자료다.

## 4. Anti-goals

- 점수나 테스트 결과를 실제보다 좋게 포장하지 않는다.
- 확인하지 않은 “무결점”, “최적화”, “0 leaks” 같은 표현을 근거 없이 쓰지 않는다.
- private 저장소의 전체 코드를 복사해 붙이지 않는다.
- 화려한 애니메이션 때문에 본문 가독성을 해치지 않는다.
- 42 내부 용어(Moulinette, blackhole 등)를 설명 없이 나열하지 않는다.

## 5. Constraints

- **소스 공개 금지:** 모든 프로젝트 저장소는 private로 유지한다. 공개 사이트에는 설명·다이어그램·소량의 축약 예시만 둔다.
- **공개 저장소:** `NoelClay/common-core`만 public이며, GitHub Pages는 이 저장소의 `main` / `docs`에서 배포한다.
- **데이터 출처:** 점수와 완료일은 42 intra 프로필에서 2026-12-02에 수집한 값을 사용한다.
- **개인정보:** intra의 전화번호·이메일은 공개하지 않는다. 연락은 GitHub 프로필로 연결한다.
- **언어:** 한국어 우선. 프로젝트명·기술명은 영어를 유지하고, 첫 화면에 짧은 영어 요약을 둔다.
- **정적 사이트:** HTML/CSS/JS만 사용하고 빌드 없이 GitHub Pages에서 동작해야 한다.
- **접근성:** 키보드 탐색, 색 대비, `prefers-reduced-motion`을 지원한다.

## 6. Approaches Considered

| 방식 | 설명 | 장점 | 단점 | 결정 |
|---|---|---|---|---|
| A. 저장소 전체 public | 프로젝트 repo를 public으로 전환 | 링크가 단순하고 코드 전체를 보여줌 | 서브젝트 풀이 전체 공개, 사용자 정책 위반 | ❌ |
| B. collaborator 초대 | private 유지, 채용 담당자별 초대 | 코드 전체 공유 | 매번 초대 필요, 채용 담당자에게 부담 | ❌ |
| C. 공개 쇼케이스 + Pages | 설명·데모·다이어그램 공개, 소스는 private | recruiter 친화적, 소스 보호, 검색 노출 | 사이트 제작·유지 비용 | ✅ |

C안을 선택한다. 이유: 채용 담당자는 코드 전체보다 “무엇을 만들었고, 어떤 제약을 어떻게 풀었고, 결과가 어땠는지”를 먼저 본다. Pages는 이를 가장 빠르게 전달하면서 private 소스를 보호한다.

## 7. Verified Data

2026-12-02 기준 42 intra에서 확인한 값이다.

| Milestone | Project | Score | Completed | Notes |
|---|---|---|---|---|
| 0 | libft | 100 | 2026-02-10 | 43 functions, linked-list part included |
| 1 | get_next_line | 100 | 2026-06-20 | static remainder buffer, doubling |
| 1 | ft_printf | 100 | 2026-06-23 | variadic format parser |
| 1 | born2beroot | 125 | 2026-06-23 | Debian 12, bonus services |
| Exam | Exam Rank 02 | 100 | 2026-07-02 | timed exam |
| 2 | push_swap | 125 | 2026-10-23 | Turk algorithm, checker bonus |
| 2 | pipex | 100 | 2026-10-30 | mandatory only |
| 2 | so_long | 100 | 2026-11-01 | BFS validation, 32×32 XPM, direct tile rendering |

- **FdF는 실제 구현 완료 목록에서 제외한다.** 자료조사·학습만 했고, intra 완료 기록이 없다.
- **데이터 캡처:** `docs/superpowers/specs/data/intra-2026-12-02.json`에 개인정보를 제외한 점수·완료일 스냅샷을 저장했다. 사이트의 모든 수치는 이 파일을 기준으로 검증한다.
- 현재 상태: **Milestone 2 완료**. 다음 목표: Milestone 3 (minishell, philosophers), Exam Rank 03.
- 캠퍼스: 42 Gyeongsan. 레벨: 3 (29%). 위 값은 사이트에 표시하지 않거나, 필요 시 “Cadet” 정도만 사용한다.

### push_swap 실측 (2026-12-02, 로컬 빌드)

- n=100: 40회, 평균 564.12개, 최소 525, 최대 635
- n=500: 20회, 평균 5,101.65개, 최소 4,814, 최대 5,363
- checker 검증: 모든 회차 `OK`
- 이 수치는 사이트의 “검증” 섹션에 그래프로 표시한다.

### pipex 테스트

- 자체 비교 스크립트 14개 시나리오 중 12개 자동 일치.
- 2개(`ls -l | wc -l`, `sleep 1 | ls`)는 테스트 하네스가 출력 파일(`sh_out`/`px_out`) 생성 시점을 다르게 비교해 생기는 경합이지, pipex 동작 실패가 아니다.
- 사이트에는 “정상 파이프라인, PATH 탐색, 126/127 종료 코드, FD 정리 시나리오를 검증”이라고만 쓰고, “14/14 통과”라고 쓰지 않는다.

### Fact-check corrections (2026-12-02, reviewer findings)

리뷰어가 코드와 git 이력을 대조해 찾은 사실 오류다. 사이트와 README는 아래 수정된 사실을 따른다.

1. **so_long의 실제 제출본은 32×32 직접 렌더링이다.**
   - HEAD `f932e6b` (2026-11-01 15:14)와 평가 기록 2026-11-01 18:17이 일치한다.
   - 코드: `TILE_SIZE 32`, `./textures/*.xpm` (32×32), `mlx_put_image_to_window`를 타일마다 호출. `mlx_new_image` 기반 프레임버퍼/더블 버퍼링은 최종 코드에 없다.
   - `textures_64/` 폴더는 남아 있지만 게임이 로드하지 않는다.
   - 64×64 버전은 2026-10-30 `58cbd76`에 존재했고, 2026-10-31 리팩터링에서 32×32로 정리됐다.
   - **사이트 서사:** 최종 구현은 32×32 XPM + 타일 직접 렌더링. 64×64는 “초기 실험 후 32×32로 단순화한 트레이드오프”로만 언급한다. 더블 버퍼링은 README의 설계 메모에만 있고 확인한 코드에는 구현이 없으므로, “구현했다”고 쓰지 않는다.
   - **프리뷰:** `textures/`(32×32)를 사용해 실제 게임과 일치시킨다. 표시만 확대하고 `image-rendering: pixelated`를 적용한다.
2. **ft_printf는 specifier-only 파서다.**
   - 코드는 `%c %s %p %d %i %u %x %X %%`만 분기한다. flag/width/precision 처리는 없다.
   - **사이트 서사:** “specifier dispatch parser”로 표기하고, width/precision은 “다음 개선”으로만 언급한다. 다이어그램도 `%` → specifier 분기까지만 그린다.
3. **so_long README의 64×64/더블 버퍼링 설명은 코드와 불일치한다.**
   - 사이트에는 잘못된 설명을 옮기지 않는다. 원본 README 수정은 별도 후속 작업으로 남긴다(사용자 확인 필요).

## 8. Information Architecture

```
/                         메인 (한 페이지 요약)
/projects/libft.html
/projects/ft_printf.html
/projects/get_next_line.html
/projects/born2beroot.html
/projects/push_swap.html
/projects/pipex.html
/projects/so_long.html
/404.html
```

### 메인 페이지 섹션

1. **Header:** Work / Milestones / Skills / About / GitHub
2. **Hero:** 이름, 한 줄 포지셔닝, 42 Gyeongsan, Milestone 2 완료, CTA 2개
3. **Proof strip:** 7 projects · 3 milestones · 2×125 · Exam Rank 02 100
4. **Selected work:** push_swap, so_long, pipex 3개 대형 카드
5. **Milestone timeline:** 0→2 전체 프로젝트, 점수·완료일
6. **Skills:** C, Unix/Linux, Algorithms, Graphics, System Administration, Tools
7. **How I work:** 측정·검증·문서화 원칙 3개
8. **About 42:** 비전공 recruiter용 42 커리큘럼 설명
9. **Contact:** GitHub CTA, private repo 안내
10. **Footer:** 최종 갱신일, 사이트 링크

### 프로젝트 페이지 템플릿

1. Breadcrumb + title + meta (milestone, score, completed, stack, source status)
2. **30초 요약:** 문제 / 접근 / 결과 3줄
3. **이 프로젝트는:** 42를 모르는 독자를 위한 설명
4. **내가 구현한 것:** 4~6개 불릿
5. **핵심 엔지니어링 결정:** 2~4개 블록, 각각 문제→선택→트레이드오프
6. **검증:** 42 점수, 완료일, 실측 테스트/벤치마크
7. **배운 점 / 다음 개선:** 2~3개
8. **소스 코드:** private 안내 + GitHub CTA
9. **다음 프로젝트 링크**

## 9. Page Content Plan

| Page | Recruiter one-liner | Key engineering topics | Visual |
|---|---|---|---|
| libft | C 표준 라이브러리의 핵심 동작을 직접 구현한 기반 라이브러리 | memory overlap, size_t 경계, linked list, Makefile | module map |
| ft_printf | 가변 인자와 포맷 문자열을 파싱해 printf를 재구현 | va_list, specifier dispatch, 반환값, 엣지 케이스 | specifier parser flow |
| get_next_line | fd에서 한 줄씩 안전하게 읽는 함수 | static remainder, BUFFER_SIZE, doubling, dangling pointer | memory layout |
| born2beroot | Debian VM을 보안 정책에 맞게 구축·운영 | LVM, SSH, UFW, sudo, password policy, monitoring | VM architecture |
| push_swap | 제한된 연산으로 스택을 최소 횟수에 가깝게 정렬 | deque, Turk algorithm, cost calculation, benchmark | benchmark chart |
| pipex | shell의 pipe와 redirection을 fork/exec로 재현 | pipe, dup2, FD lifecycle, PATH resolution, exit code | FD pipeline |
| so_long | MiniLibX로 만든 2D 탈출 게임 | BFS map validation, 32×32 XPM, direct tile rendering, event hooks, teardown | map preview + architecture |

### 프로젝트별 강조 포인트

- **libft:** 43개 함수, `ft_memmove`의 overlap 처리, `ft_split`/`ft_lstmap`의 할당 실패 처리, Makefile 의존성.
- **ft_printf:** `%c %s %p %d %i %u %x %X %%` specifier dispatch, `va_list` 소비, `printf` 반환값과의 일치, width/precision 미지원을 “다음 개선”으로 명시.
- **get_next_line:** `rem_buf` static 버퍼, `rd_buf` 임시 버퍼, `ans` stack 구조체의 역할 분리, 2배 확장, free 후 NULL 대입.
- **born2beroot:** Debian 12, LVM, UFW, SSH 포트/root 로그인 정책, sudo 제한, 비밀번호 정책, monitoring script, bonus WordPress/Lighttpd/MariaDB/PHP/Fail2ban.
- **push_swap:** 원형 양방향 리스트 기반 deque, A에 3개만 남기는 전략, B 내림차순 유지, `rr`/`rrr` 동시 회전, Turk cost, checker bonus, 실측 그래프.
- **pipex:** `fork` → `dup2` → `close` → `execve` 순서, pipe 64KB와 참조 카운트, 부모의 FD close 누락 시 deadlock, `F_OK` vs `X_OK`, 126/127/128+signal.
- **so_long:** `.ber` 파싱, 직사각형/외곽 벽/문자 개수 검증, BFS로 C/E 도달 가능성 확인, 32×32 XPM 5종 1회 로딩과 크기 검증, 타일 직접 렌더링, `mlx_hook` 콜백, 역순 자원 해제. 64×64는 초기 실험 후 32×32로 단순화한 것으로만 다루고, 더블 버퍼링은 구현 주장 없이 설계 메모로만 언급한다.

## 10. Visual Design

### 톤

- “채용 담당자가 읽는 기술 포트폴리오”에 맞는 차분한 종이/잉크 톤.
- 42의 흑백 + 파랑을 참고하되, 노란 포인트로 점수/성과를 강조.
- 코드/터미널 요소는 mono 폰트로 개발자 정체성을 유지.
- 과한 그라데이션, 글래스모피즘, 자동 재생 애니메이션은 사용하지 않는다.

### Palette

| Token | Value | Usage |
|---|---|---|
| `--ink` | `#101828` | 본문/제목 |
| `--muted` | `#667085` | 보조 텍스트 |
| `--paper` | `#f8f7f4` | 배경 |
| `--surface` | `#ffffff` | 카드 |
| `--line` | `#e4e7ec` | 보더 |
| `--accent` | `#1d4ed8` | 링크/CTA |
| `--accent-soft` | `#dbeafe` | 배지 배경 |
| `--gold` | `#b45309` | 점수/성과 |
| `--success` | `#15803d` | 검증/통과 |

### Typography

- 본문: `Pretendard` (CDN) → `-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`
- 코드/라벨: `"JetBrains Mono"` (CDN) → `ui-monospace, SFMono-Regular, Menlo, monospace`
- H1: clamp(2.5rem, 5vw, 4.5rem), 700
- H2: clamp(1.75rem, 3vw, 2.5rem), 700
- Body: 1.0625rem / 1.75
- Max content width: 1120px; article width: 760px

### Components

- `score-badge`: `100` / `125` + “/100” 작은 표기
- `tag`: `C`, `Unix`, `Graphics`, `Algorithms` 등
- `project-card`: 비주얼 + 제목 + 한 줄 설명 + 점수/날짜 + 태그
- `timeline`: milestone별 세로 타임라인, 완료/예정 상태
- `terminal`: 실제 명령과 출력을 보여주는 코드 블록
- `diagram-card`: SVG 다이어그램 + 캡션
- `callout`: “42를 모르는 분께” 설명 박스
- `source-note`: private repo 안내 + GitHub CTA

### Motion

- 섹션 진입 시 8px fade-up, 300ms, `IntersectionObserver`.
- `prefers-reduced-motion: reduce`에서는 모두 비활성화.
- 호버는 보더/그림자만 미세하게.

### Responsive

- ≥1024px: 12-column grid, selected work 3열
- 720–1023px: 2열, hero 1열
- <720px: 1열, nav 햄버거, timeline 세로

## 11. Assets

| Asset | Method | Notes |
|---|---|---|
| so_long map preview | 실제 `.ber` + `textures/*.xpm` (32×32)을 Python으로 합성 | “실제 게임 에셋 기준 정적 프리뷰”로 표기, 표시만 확대 |
| push_swap benchmark chart | 실측 데이터로 SVG 생성 | 100/500 평균·최소·최대 |
| pipex FD pipeline | 손으로 SVG | infile → child1 → pipe → child2 → outfile |
| gnl memory layout | 손으로 SVG | `rd_buf`, `rem_buf`, `ans` |
| ft_printf parser flow | 손으로 SVG | `%` → specifier dispatch (flags/width/precision 미지원) |
| libft module map | 손으로 SVG | Part 1/2/3 |
| born2beroot VM architecture | 손으로 SVG | host → VM → services/security |
| OG image | 간단한 SVG → PNG | 제목/이름/한 줄 소개 |

- 스크린샷을 만들 수 없는 경우(예: Xvfb 없음) 실제 실행 화면이라고 표기하지 않는다.
- 모든 이미지는 `alt` 텍스트와 캡션을 가진다.
- 이미지 파일은 `docs/assets/img/`에 두고, 원본 생성 스크립트는 `tools/`에 둔다.

## 12. Technical Implementation

```
common-core/
├── README.md                  # 간결한 허브
├── docs/                      # GitHub Pages root
│   ├── _config.yml            # Jekyll exclude 설정
│   ├── index.html
│   ├── 404.html
│   ├── robots.txt
│   ├── sitemap.xml
│   ├── projects/
│   │   ├── libft.html
│   │   ├── ft_printf.html
│   │   ├── get_next_line.html
│   │   ├── born2beroot.html
│   │   ├── push_swap.html
│   │   ├── pipex.html
│   │   └── so_long.html
│   ├── assets/
│   │   ├── css/style.css
│   │   ├── js/main.js
│   │   └── img/*.svg, *.png
│   └── superpowers/specs/...  # Jekyll exclude
└── tools/
    └── render_so_long_preview.py
```

- 공통 header/footer는 각 HTML에 직접 포함한다. 빌드 없는 정적 사이트이므로 템플릿 엔진을 쓰지 않는다.
- CSS는 단일 파일, CSS 변수 기반.
- JS는 모바일 nav, 현재 페이지 표시, copy 버튼, scroll reveal만 담당한다. JS가 없어도 콘텐츠는 모두 보인다.
- 외부 의존성은 Pretendard/JetBrains Mono CDN뿐이며, 실패 시 시스템 폰트로 폴백한다.
- `docs/_config.yml`에 `exclude: [superpowers]`를 넣어 설계 문서가 사이트에 배포되지 않게 한다.

## 13. README Hub

현재 README를 다음 구조로 교체한다.

1. 한 줄 소개 + 사이트 링크 + 상태 배지
2. “42 Common Core” 설명 2문장
3. 완료 프로젝트 표 (Milestone, Project, Score, Completed, 한 줄 설명)
4. “자세한 프로젝트 설명은 사이트에서” CTA
5. private 소스 안내
6. Piscine 링크

- FdF 제거, so_long 추가.
- 점수와 완료일은 실제 값 사용.
- private repo 링크는 걸지 않는다.

## 14. Privacy & Source Policy

- 공개 사이트에 전화번호, 개인 이메일, intra URL을 넣지 않는다.
- GitHub 프로필(`https://github.com/NoelClay`)만 연락처로 둔다.
- 프로젝트 코드는 전체 공개하지 않는다. 코드 블록은 최대 15줄 이내의 설명용 축약 예시만 허용한다.
- “소스는 private이며, 인터뷰/평가 시 접근 권한을 제공할 수 있습니다”라는 문구를 프로젝트 페이지 하단에 둔다.
- private repo URL을 직접 링크하지 않는다.

## 15. Verification Plan

1. **데이터 검증:** 모든 점수/완료일을 `docs/superpowers/specs/data/intra-2026-12-02.json`과 대조한다. 이 파일이 캡처 역할을 한다.
2. **빌드 검증:** push_swap, pipex는 로컬 빌드 성공. so_long은 MiniLibX 설정 문제로 현재 빌드 불가 → 사이트에 “평가 완료”만 쓰고 “로컬 재빌드 성공”이라고 쓰지 않는다.
3. **서사 검증:** so_long 페이지에 64×64/더블 버퍼링 주장이 없고, ft_printf 페이지에 flag/width/precision 지원 주장이 없는지 확인한다.
3. **링크 검증:** 내부 링크, GitHub 링크, 404 페이지 확인.
4. **접근성:** Lighthouse Accessibility/SEO/Best Practices 95+ 목표, 키보드 탭 이동 확인.
5. **반응형:** 360px, 768px, 1280px에서 확인.
6. **프라이버시:** 전화번호/이메일/private URL이 HTML에 없는지 `grep`으로 확인.
7. **Pages 배포:** `main` / `docs`로 Pages 활성화 후 실제 URL에서 200 확인.
8. **README:** 표와 링크가 실제 값과 일치하는지 확인.

## 16. Deployment

1. 사이트 파일을 `docs/`에 커밋.
2. `gh api`로 `NoelClay/common-core`의 Pages를 `main` / `/docs`로 활성화.
3. Pages 빌드 완료 후 `https://noelclay.github.io/common-core/` 확인.
4. README 허브 업데이트.
5. `main`에 push.

## 17. Resolved Decisions

1. **so_long 평가본:** HEAD `f932e6b`(2026-11-01 15:14)와 평가 기록(2026-11-01 18:17)이 일치하고, 10-31 리팩터링 설계 문서가 32×32 직접 렌더링을 채택했으므로 **32×32 직접 렌더링을 실제 구현으로 확정**한다. 64×64는 초기 실험이며, 더블 버퍼링은 구현 주장을 하지 않는다.
2. **so_long README:** private 저장소의 README는 코드와 불일치하지만, 이번 작업은 공개 사이트가 우선이다. 사이트에는 정확한 내용만 쓰고, 원본 README 수정은 별도 후속 작업으로 둔다.
3. **나머지:** 공개 연락처는 GitHub만 사용하고, private 접근 문구는 “인터뷰/평가 시 제공”으로 하며, pipex는 14/14를 주장하지 않고, Exam Rank 02는 메인 페이지 배지로만 표시하고, 사이트는 한국어 우선 + 영어 한 줄 요약으로 한다.

## 18. What Is Left to the Builder

- 위 IA에 따라 HTML/CSS/JS를 작성한다.
- 실제 데이터와 프로젝트 내용을 기반으로 카피를 작성한다.
- so_long 프리뷰, push_swap 차트, 나머지 SVG를 만든다.
- README를 허브로 재작성한다.
- Pages를 활성화하고 배포한다.
- 검증 계획을 실행하고 결과를 기록한다.

## 19. Definition of Done

- 7개 프로젝트 페이지와 메인 페이지가 모바일/데스크톱에서 정상 렌더링된다.
- 모든 점수/완료일이 실제 값과 일치한다.
- FdF가 완료 목록에 없고 so_long이 포함되어 있다.
- so_long 페이지가 실제 제출본(32×32 직접 렌더링)을 설명하며 64×64/더블 버퍼링을 구현했다고 주장하지 않는다.
- ft_printf 페이지가 flag/width/precision을 지원한다고 주장하지 않는다.
- private 소스 전체가 공개되지 않는다.
- 전화번호/이메일/private URL이 공개 HTML에 없다.
- `https://noelclay.github.io/common-core/`가 200으로 열린다.
- README에서 사이트로 이동할 수 있다.
- Lighthouse Accessibility 95+.
