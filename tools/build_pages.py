#!/usr/bin/env python3
"""Generate the static project pages for the 42 Common Core portfolio.

The generated files are committed as plain HTML; this script exists only to
keep the shared header, footer, meta tags, and page template consistent.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PROJECTS = DOCS / "projects"
SITE = "https://noelclay.github.io/common-core"

FONTS = """
    <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      rel="stylesheet"
      href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css"
    />
    <link
      rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&display=swap"
    />
"""

HEADER = """
    <header class="site-header">
      <div class="container header-inner">
        <a class="brand" href="{prefix}index.html">
          namykim<span class="brand-dot">.</span>
          <span class="brand-sub">42 Gyeongsan</span>
        </a>
        <button
          class="nav-toggle"
          type="button"
          aria-expanded="false"
          aria-controls="site-nav"
          aria-label="메뉴 열기"
        >
          <span></span>
        </button>
        <nav class="nav" id="site-nav" aria-label="주요 메뉴">
          <a href="{prefix}index.html#work">Work</a>
          <a href="{prefix}index.html#milestones">Milestones</a>
          <a href="{prefix}index.html#skills">Skills</a>
          <a href="{prefix}index.html#about">About 42</a>
          <a
            class="nav-github"
            href="https://github.com/NoelClay"
            target="_blank"
            rel="noreferrer"
            >GitHub <span aria-hidden="true">↗</span></a
          >
        </nav>
      </div>
    </header>
"""

FOOTER = """
    <footer class="site-footer">
      <div class="container footer-inner">
        <p class="footer-note">
          © <span data-year>2026</span> Namyoung Kim · 42 Gyeongsan Common Core
        </p>
        <div class="footer-links">
          <a href="{prefix}index.html#work">All projects</a>
          <a href="https://github.com/NoelClay" target="_blank" rel="noreferrer"
            >GitHub ↗</a
          >
          <a href="#top">Back to top ↑</a>
        </div>
      </div>
    </footer>
"""

SOURCE_NOTE = """
        <section class="source-note">
          <h2>소스 코드</h2>
          <p>
            전체 구현은 private 저장소에 있습니다. 인터뷰나 평가에서 코드 구조,
            디버깅 과정, 방어 포인트를 함께 설명할 수 있습니다.
          </p>
          <a
            class="btn btn-secondary"
            href="https://github.com/NoelClay"
            target="_blank"
            rel="noreferrer"
            >GitHub로 연락 <span aria-hidden="true">↗</span></a
          >
        </section>
"""

ASIDE_NOTE = """
        <div class="aside-note">
          <strong>검증 기준</strong><br />
          점수·완료일: 2026.12.02 42 intra.<br />
          구현 설명: 로컬 private 저장소의 코드와 테스트.
        </div>
"""


def page(
    *,
    slug: str,
    name: str,
    title: str,
    description: str,
    milestone: str,
    score: str,
    date: str,
    stack: str,
    subtitle: str,
    summary: list[tuple[str, str]],
    article: str,
    toc: list[tuple[str, str]],
    prev_href: str,
    prev_label: str,
    next_href: str,
    next_label: str,
) -> str:
    prefix = "../"
    summary_html = "\n".join(
        f'            <li><b>{label}</b><span>{text}</span></li>' for label, text in summary
    )
    toc_html = "\n".join(
        f'              <li><a href="#{anchor}">{label}</a></li>' for anchor, label in toc
    )
    hero = f"""
      <section class="project-hero">
        <div class="container">
          <nav class="breadcrumb" aria-label="Breadcrumb">
            <a href="{prefix}index.html">Home</a>
            <span>/</span>
            <a href="{prefix}index.html#milestones">{milestone}</a>
            <span>/</span>
            <span aria-current="page">{name}</span>
          </nav>
          <h1 class="project-title">{name}</h1>
          <p class="project-subtitle">{subtitle}</p>
          <div class="project-meta">
            <span class="meta-chip"><strong>Milestone</strong> {milestone}</span>
            <span class="meta-chip is-score"><strong>Score</strong> {score}</span>
            <span class="meta-chip"><strong>Completed</strong> {date}</span>
            <span class="meta-chip"><strong>Stack</strong> {stack}</span>
            <span class="meta-chip"><strong>Source</strong> Private</span>
          </div>
        </div>
      </section>"""

    return f"""<!doctype html>
<html lang="ko" class="no-js">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{title}</title>
    <meta name="description" content="{description}" />
    <link rel="canonical" href="{SITE}/projects/{slug}.html" />
    <meta name="theme-color" content="#f7f6f2" />
    <meta property="og:type" content="article" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{description}" />
    <meta property="og:url" content="{SITE}/projects/{slug}.html" />
    <meta property="og:image" content="{SITE}/assets/img/og-image.png" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{title}" />
    <meta name="twitter:description" content="{description}" />
    <meta name="twitter:image" content="{SITE}/assets/img/og-image.png" />
{FONTS}
    <link rel="stylesheet" href="{prefix}assets/css/style.css" />
    <script>
      document.documentElement.classList.remove("no-js");
      document.documentElement.classList.add("js");
    </script>
  </head>
  <body id="top">
    <a class="skip-link" href="#main">본문으로 건너뛰기</a>
{HEADER.format(prefix=prefix)}
    <main id="main">
{hero}
      <div class="container project-layout">
        <article class="project-article">
          <div class="summary-box">
            <span class="eyebrow">30-second summary</span>
            <ul class="summary-list">
{summary_html}
            </ul>
          </div>

{article}
{SOURCE_NOTE}
          <nav class="pager" aria-label="프로젝트 이동">
            <a href="{prev_href}">
              <small>← Previous</small>
              <strong>{prev_label}</strong>
            </a>
            <a class="is-next" href="{next_href}">
              <small>Next →</small>
              <strong>{next_label}</strong>
            </a>
          </nav>
        </article>

        <aside class="project-aside">
          <nav class="toc" aria-label="페이지 목차">
            <p class="toc-title">On this page</p>
            <ul>
{toc_html}
            </ul>
          </nav>
{ASIDE_NOTE}
        </aside>
      </div>
    </main>
{FOOTER.format(prefix=prefix)}
    <script src="{prefix}assets/js/main.js" defer></script>
  </body>
</html>
"""


# ---------------------------------------------------------------------------
# libft
# ---------------------------------------------------------------------------

LIBFT_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            libft는 42 Common Core의 첫 프로젝트입니다. C 표준 라이브러리가
            제공하는 문자열·메모리·변환 함수를 직접 구현하고, 하나의 정적
            라이브러리(<code>libft.a</code>)로 묶습니다. 이후 ft_printf,
            push_swap, pipex, so_long이 같은 라이브러리를 링크해 재사용합니다.
          </p>
          <p>
            단순히 “동작하는 함수”를 만드는 것이 아니라, <strong>호출자가
            기대하는 계약</strong>을 지키는 것이 목표였습니다. NULL 입력, size 0,
            겹치는 메모리, 할당 실패처럼 실제 호출에서 문제가 되는 경계를
            코드에 명시했습니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong>Part 1 — libc 23개:</strong> 문자 분류, 문자열 길이·복사·
              비교·검색, 메모리 설정·복사·비교, atoi, calloc, strdup.
            </li>
            <li>
              <strong>Part 2 — 유틸리티 11개:</strong> substr, strjoin, strtrim,
              split, itoa, strmapi, striteri, putchar/putstr/putendl/putnbr_fd.
            </li>
            <li>
              <strong>Part 3 — 연결 리스트 9개:</strong> <code>t_list</code> 기반
              lstnew, add_front/back, size, last, delone, clear, iter, map.
            </li>
            <li>
              <strong>Makefile:</strong> 오브젝트 파일 의존성, <code>clean</code>,
              <code>fclean</code>, <code>re</code>, <code>-Wall -Wextra
              -Werror</code>.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>겹치는 메모리는 복사 방향을 먼저 정한다</h3>
            <p>
              <code>ft_memmove</code>는 원본과 목적지가 겹칠 수 있습니다.
              목적지가 원본보다 뒤에 있으면 뒤에서 앞으로, 아니면 앞에서 뒤로
              복사합니다. 방향을 고정하면 아직 읽지 않은 바이트를 먼저 덮어써
              데이터가 깨집니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>중간 할당 실패가 전체를 오염시키지 않게</h3>
            <p>
              <code>ft_split</code>은 문자열 배열을 만드는 도중 malloc이
              실패하면 지금까지 만든 문자열과 배열을 모두 해제합니다.
              <code>ft_lstmap</code>도 새 노드 생성이 실패하면 기존 리스트를
              정리합니다. 성공 경로뿐 아니라 실패 경로에서도 자원이 남지 않게
              만들었습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>strlcpy / strlcat의 반환값은 “하려던 길이”</h3>
            <p>
              size가 0이면 아무것도 쓰지 않고, size가 1 이상이면 항상 NUL로
              끝냅니다. 반환값은 복사하려고 했던 전체 길이입니다. 호출자가
              잘림 여부를 판단하려면 이 계약이 정확해야 합니다.
            </p>
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/libft-map.svg"
              alt="libft의 Part 1, Part 2, Part 3가 libft.a로 묶이는 구조"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              43개 함수를 세 파트로 나누고 하나의 정적 라이브러리로 묶었습니다.
            </figcaption>
          </figure>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>100 / 100</strong><span>42 평가 · 2026.02.10</span>
            </div>
            <div class="verification-card">
              <strong>43</strong><span>구현한 함수 수</span>
            </div>
            <div class="verification-card">
              <strong>-Werror</strong><span>경고를 에러로 처리</span>
            </div>
          </div>
          <p>
            README 기준으로 Norminette를 통과했고, Valgrind로 누수를
            확인했습니다. 이후 프로젝트에서 <code>libft.a</code>를 그대로
            링크해 사용했습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>API 계약(반환값, NUL 종료, size 의미)을 먼저 읽고 구현하는 습관.</li>
            <li>할당 실패와 부분 초기화를 고려한 자원 정리 순서.</li>
            <li>다음 개선: 경계값 fuzz 테스트와 sanitizer 기반 검증 추가.</li>
          </ul>
"""

# ---------------------------------------------------------------------------
# ft_printf
# ---------------------------------------------------------------------------

FT_PRINTF_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            <code>printf</code>는 가변 인자를 받아 포맷 문자열에 따라 출력하고,
            출력한 문자 수를 반환합니다. ft_printf는 이 동작을 직접
            재구현합니다. 42 평가 범위는 <strong>format specifier 처리</strong>와
            <strong>반환값</strong>이며, flags/width/precision은 포함하지
            않습니다.
          </p>
          <p>
            libft를 링크해 문자열·정수 출력 함수를 재사용했습니다. “printf와
            같은 결과”뿐 아니라 “printf와 같은 길이를 반환하는가”를 함께
            확인하는 것이 핵심이었습니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong>지원 specifier:</strong> <code>%c</code>, <code>%s</code>,
              <code>%p</code>, <code>%d</code>, <code>%i</code>,
              <code>%u</code>, <code>%x</code>, <code>%X</code>,
              <code>%%</code>.
            </li>
            <li>
              <strong>포맷 스캔:</strong> 리터럴 구간을 모아 한 번에 쓰고,
              <code>%</code>를 만나면 다음 문자로 변환 함수를 선택합니다.
            </li>
            <li>
              <strong>정수·포인터 writer:</strong> 부호 있는 10진수, unsigned,
              소문자/대문자 hex, 포인터 주소를 각각 처리합니다.
            </li>
            <li>
              <strong>반환값:</strong> 리터럴 길이 + 변환 길이를 누적하고,
              <code>INT_MAX</code> 초과나 write 실패 시 <code>-1</code>을
              반환합니다.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>리터럴은 한 번에, 변환은 specifier 단위로</h3>
            <p>
              포맷 문자열을 한 글자씩 write하면 시스템 콜이 너무 많아집니다.
              <code>%</code>를 만날 때까지의 리터럴 구간을 모아 한 번에 쓰고,
              변환 결과만 별도로 출력했습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>va_list는 specifier가 타입을 결정한다</h3>
            <p>
              <code>%c</code>는 int, <code>%s</code>는 char *, <code>%p</code>는
              void *, <code>%u</code>/<code>%x</code>는 unsigned int로
              <code>va_arg</code>를 호출합니다. 잘못된 타입으로 읽으면 그
              뒤의 인자까지 밀리므로, dispatch를 한 곳에 모아 순서를
              고정했습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>출력 결과와 반환값을 같은 경로에서 센다</h3>
            <p>
              변환 함수가 실제로 쓴 길이를 반환하고, 상위 루틴이 이를 누적합니다.
              write 실패나 <code>INT_MAX</code> 초과는 즉시 <code>-1</code>로
              전파해 “출력은 됐는데 반환값이 틀린” 상태를 만들지 않습니다.
            </p>
          </div>

          <div class="callout">
            <strong>지원 범위:</strong> 이 평가본은 specifier-only 파서입니다.
            flags, width, precision, <code>%f</code>는 구현되어 있지 않습니다.
            다음 개선은 포맷 상태 머신을 추가해 이들을 확장하는 것입니다.
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/ft-printf-flow.svg"
              alt="포맷 문자열에서 리터럴과 % specifier를 분리해 writer로 보내는 흐름"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              리터럴과 변환을 분리하고, specifier별 writer가 길이를 반환합니다.
            </figcaption>
          </figure>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>100 / 100</strong><span>42 평가 · 2026.06.23</span>
            </div>
            <div class="verification-card">
              <strong>9</strong><span>지원 specifier</span>
            </div>
            <div class="verification-card">
              <strong>libft</strong><span>직접 만든 라이브러리와 링크</span>
            </div>
          </div>
          <p>
            테스트 코드에서 <code>printf</code>와 <code>ft_printf</code>의
            출력 문자열과 반환 길이를 나란히 비교했습니다. 포인터·hex·unsigned
            경계값을 포함해 확인했습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>가변 인자 ABI와 <code>va_list</code> 소비 순서.</li>
            <li>포맷 문자열을 “리터럴 + 변환”으로 나누는 파서 사고.</li>
            <li>다음 개선: flags/width/precision 상태 머신, <code>%f</code>.</li>
          </ul>
"""

# ---------------------------------------------------------------------------
# get_next_line
# ---------------------------------------------------------------------------

GNL_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            <code>read()</code>는 “한 줄”을 보장하지 않습니다. 원하는 줄보다
            많이 읽을 수도 있고, <code>BUFFER_SIZE</code>만큼만 읽을 수도
            있습니다. get_next_line은 파일 디스크립터에서 정확히 한 줄씩
            반환하고, 다음 호출을 위해 남은 데이터를 보존하는 함수입니다.
          </p>
          <p>
            42 평가 범위는 <strong>mandatory single-fd</strong>입니다. 여러
            fd를 동시에 처리하는 bonus는 이 평가본에 포함되어 있지 않습니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong><code>t_ans</code>:</strong> 반환할 문자열 포인터
              (<code>str</code>), 현재 길이(<code>idx</code>), 할당 용량
              (<code>size</code>)을 담는 스택 구조체.
            </li>
            <li>
              <strong><code>rd_buf</code>:</strong> <code>read()</code>가
              <code>BUFFER_SIZE</code>만큼 담는 임시 힙 버퍼. 호출이 끝나면
              해제합니다.
            </li>
            <li>
              <strong><code>rem_buf</code>:</strong> <code>\\n</code> 이후
              남은 데이터를 다음 호출까지 보관하는 <code>static char *</code>.
            </li>
            <li>
              <strong>Doubling:</strong> 줄이 길어지면 <code>ans.size * 2</code>로
              재할당해 <code>O(N²)</code> 복사와 잦은 단편화를 줄입니다.
            </li>
            <li>
              <strong>정리:</strong> EOF/에러 시 <code>free(rem_buf)</code> 후
              <code>rem_buf = NULL</code>로 dangling static pointer를
              제거합니다.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>세 공간의 책임을 분리한다</h3>
            <p>
              <code>rd_buf</code>는 “방금 읽은 덩어리”, <code>rem_buf</code>는
              “다음 호출로 넘길 찌꺼기”, <code>ans</code>는 “이번에 반환할
              줄”입니다. 하나의 버퍼에 모두 넣으면 줄 경계와 수명이 섞여
              디버깅이 어려워집니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>2배 확장으로 재할당 횟수를 줄인다</h3>
            <p>
              <code>BUFFER_SIZE</code>가 10인데 줄이 10,000자라면, 10바이트씩
              늘리는 방식은 <code>O(N²)</code> 복사와 잦은 malloc/free를
              만듭니다. C++ vector처럼 용량을 2배로 늘려 할당 횟수를
              <code>log₂N</code> 수준으로 줄였습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>남은 데이터는 왼쪽으로 제자리 이동</h3>
            <p>
              <code>\\n</code>을 찾으면 그 직후부터의 바이트를
              <code>rem_buf[0]</code>으로 덮어쓰고 NUL을 붙입니다. 왼쪽으로
              복사하는 이동은 아직 읽지 않은 데이터를 덮어쓰지 않으므로
              안전합니다.
            </p>
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/gnl-memory.svg"
              alt="read 버퍼, static remainder 버퍼, ans 구조체의 역할과 데이터 흐름"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              임시 버퍼·정적 remainder·반환 구조체를 분리해 줄 경계를
              보존합니다.
            </figcaption>
          </figure>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>100 / 100</strong><span>42 평가 · 2026.06.20</span>
            </div>
            <div class="verification-card">
              <strong>120</strong><span>기본 BUFFER_SIZE</span>
            </div>
            <div class="verification-card">
              <strong>static</strong><span>호출 간 remainder 보존</span>
            </div>
          </div>
          <p>
            <code>-D BUFFER_SIZE=…</code>로 버퍼 크기를 바꿔 컴파일하고,
            EOF·빈 파일·개행만 있는 파일·긴 줄을 확인했습니다. free 이후
            static 포인터를 NULL로 되돌려 후속 호출에서의 segfault를
            방지했습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>static 변수의 수명과 “free 후 NULL”의 필요성.</li>
            <li>read()의 반환값·EOF·에러를 구분하는 파일 I/O 사고.</li>
            <li>다음 개선: 다중 fd를 위한 per-fd remainder 관리(bonus).</li>
          </ul>
"""

# ---------------------------------------------------------------------------
# born2beroot
# ---------------------------------------------------------------------------

B2BR_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            born2beroot는 Debian 가상 머신을 처음부터 설치하고, 서버로 쓰기
            위한 보안 정책을 적용하는 시스템 관리 프로젝트입니다. 단순히
            설치만 하는 것이 아니라, 왜 그 설정이 필요한지 평가에서 설명할 수
            있어야 합니다.
          </p>
          <p>
            Debian 12 minimal 설치, LVM 파티션, SSH, UFW, sudo, 비밀번호
            정책, AppArmor, cron 모니터링을 구성했고, bonus로 Lighttpd +
            MariaDB + PHP + WordPress + Fail2ban 스택을 올렸습니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong>VM & storage:</strong> VirtualBox/UTM에서 Debian 12
              최소 설치, LVM 기반 파티션 구성.
            </li>
            <li>
              <strong>계정 & 권한:</strong> 사용자/그룹, sudo 정책, 비밀번호
              만료·복잡도 정책.
            </li>
            <li>
              <strong>네트워크 & 접근:</strong> SSH 포트/root 로그인 정책,
              UFW 기본 차단, AppArmor 프로필.
            </li>
            <li>
              <strong>모니터링:</strong> <code>monitoring.sh</code>가 시스템
              정보를 수집해 <code>wall</code>로 브로드캐스트, cron으로 주기
              실행.
            </li>
            <li>
              <strong>Bonus:</strong> Lighttpd, MariaDB, PHP, WordPress,
              Fail2ban을 설치하고 서비스로 운영.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>LVM으로 파티션을 유연하게</h3>
            <p>
              고정 파티션 대신 Physical Volume → Volume Group → Logical
              Volume 계층을 사용했습니다. 서버 운영 중 파일 시스템을
              확장하거나 스냅샷을 뜨는 전제를 이해하고 구성했습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>기본 차단, 최소 권한</h3>
            <p>
              UFW는 들어오는 트래픽을 기본 차단하고 필요한 포트만 열었습니다.
              SSH는 root 로그인을 막고, sudo는 허용된 명령/사용자로 제한했습니다.
              “편해서 열어둔 포트”를 만들지 않는 것이 목표였습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>모니터링은 읽기 전용으로, 주기적으로</h3>
            <p>
              <code>monitoring.sh</code>는 시스템 정보를 읽어 출력만 합니다.
              cron으로 주기 실행하고 <code>wall</code>로 모든 로그인 세션에
              브로드캐스트합니다. 서버 상태를 바꾸지 않는 스크립트로
              유지했습니다.
            </p>
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/born2beroot-architecture.svg"
              alt="호스트 위 Debian VM, LVM/SSH/UFW/sudo/모니터링, bonus LEMP 스택 구조"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              VM 내부의 보안 계층과 bonus 서비스를 분리해 구성했습니다.
            </figcaption>
          </figure>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>125 / 100</strong><span>42 평가 · 2026.06.23</span>
            </div>
            <div class="verification-card">
              <strong>Bonus</strong><span>LEMP + WordPress + Fail2ban</span>
            </div>
            <div class="verification-card">
              <strong>Defense</strong><span>설정 이유를 직접 설명</span>
            </div>
          </div>
          <p>
            평가에서는 각 보안 설정의 목적, LVM 구조, SSH/UFW 정책,
            모니터링 스크립트의 동작을 질문받고 설명했습니다. 비밀번호·키·실제
            호스트 정보는 이 페이지에 공개하지 않습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>서버 보안은 “기능 추가”보다 “기본값을 안전하게” 만드는 일.</li>
            <li>설정 파일과 문서를 함께 남겨야 평가와 운영이 가능하다.</li>
            <li>다음 개선: 자동화된 설정 검증 스크립트와 최소 권한 테스트.</li>
          </ul>
"""

# ---------------------------------------------------------------------------
# push_swap
# ---------------------------------------------------------------------------

PUSH_SWAP_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            push_swap은 두 개의 스택(A, B)과 제한된 11개 연산만으로 숫자를
            오름차순 정렬하는 프로그램입니다. 정렬 결과 자체보다 <strong>출력한
            명령어의 총개수</strong>가 평가를 결정합니다. 내부 실행 속도는
            중요하지 않지만, 더 적은 명령을 찾는 계산은 정확해야 합니다.
          </p>
          <p>
            사용할 수 있는 연산은 <code>sa/sb/ss</code>, <code>pa/pb</code>,
            <code>ra/rb/rr</code>, <code>rra/rrb/rrr</code>입니다. 각 연산은
            스택의 위/아래에서 O(1)에 가깝게 동작해야 하므로, 내부 자료구조를
            원형 양방향 리스트 기반 deque로 구현했습니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong>Deque:</strong> head/tail/size를 가진 원형 양방향
              리스트. 양 끝 push/pop/rotate를 O(1)로 처리합니다.
            </li>
            <li>
              <strong>Input validation:</strong> 공백 분리, 정수 변환,
              <code>INT_MIN/INT_MAX</code> 범위, 중복 검사. 실패 시
              <code>Error</code>와 종료 코드 1.
            </li>
            <li>
              <strong>Turk algorithm:</strong> A에 3개만 남을 때까지 B로
              내리면서 B를 내림차순으로 유지하고, 다시 A로 옮깁니다.
            </li>
            <li>
              <strong>Cost calculation:</strong> 각 A 노드의 B 내 목표 위치를
              찾고, 회전 방향·횟수를 비교해 가장 싼 이동을 선택합니다.
              같은 방향이면 <code>rr</code>/<code>rrr</code>로 회전을
              합칩니다.
            </li>
            <li>
              <strong>Checker bonus:</strong> 출력된 명령을 읽어 실제로
              정렬되는지 검증하는 프로그램.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>배열이 아니라 deque</h3>
            <p>
              스택이라고 부르지만 <code>ra</code>/<code>rra</code>는 양 끝에서
              회전합니다. 배열로 구현하면 회전마다 O(N) 이동이 필요합니다.
              원형 양방향 리스트는 포인터 교체만으로 양 끝 연산을 처리합니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>A에 3개만 남기고, B는 내림차순으로</h3>
            <p>
              3개는 <code>sort_three</code>로 끝낼 수 있고, B를 내림차순으로
              유지하면 A로 되돌릴 때 목표 위치가 단순해집니다. 작은 문제로
              줄인 뒤, 각 단계에서 가장 싼 이동을 고르는 구조입니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>비용은 “회전 횟수”로 비교한다</h3>
            <p>
              A와 B의 회전 방향이 같으면 더 큰 쪽 횟수만큼, 다르면 두 횟수의
              합만큼 비용이 듭니다. 이 비용을 모든 후보에 대해 계산해 최소를
              선택하고, 같은 방향 회전은 <code>rr</code>/<code>rrr</code>로
              묶습니다.
            </p>
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/push-swap-benchmark.svg"
              alt="100개와 500개 입력의 최소·평균·최대 명령어 수 막대 그래프"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              2026.12.02 로컬 빌드에서 측정한 명령어 수. 60회 모두 checker가
              OK를 반환했습니다.
            </figcaption>
          </figure>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>125 / 100</strong><span>42 평가 · 2026.10.23</span>
            </div>
            <div class="verification-card">
              <strong>564</strong><span>100개 평균 명령 (40회)</span>
            </div>
            <div class="verification-card">
              <strong>5,102</strong><span>500개 평균 명령 (20회)</span>
            </div>
          </div>
          <p>
            100개 입력은 최소 525 · 최대 635, 500개 입력은 최소 4,814 · 최대
            5,363이었습니다. 각 회차의 출력을 <code>checker</code>에 넣어
            <code>OK</code>를 확인했고, 60회 모두 실패가 없었습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>자료구조 선택이 연산 수와 코드 복잡도에 직접 영향을 준다.</li>
            <li>“정답”보다 “더 적은 비용의 정답”을 측정하는 습관.</li>
            <li>다음 개선: 입력 분포별 벤치마크와 시각화 도구 추가.</li>
          </ul>
"""

# ---------------------------------------------------------------------------
# pipex
# ---------------------------------------------------------------------------

PIPEX_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            pipex는 shell의 <code>&lt; infile cmd1 | cmd2 &gt; outfile</code>을
            C로 재현합니다. <code>fork</code>로 두 자식 프로세스를 만들고,
            <code>pipe</code>로 데이터 통로를 열고, <code>dup2</code>로
            stdin/stdout을 재배선한 뒤 <code>execve</code>로 명령을
            실행합니다.
          </p>
          <p>
            겉으로는 “명령 두 개를 이어 붙이는 일”이지만, 실제로는 파일
            디스크립터의 수명, 파이프의 참조 카운트, 자식 종료 코드, PATH
            탐색을 모두 다루는 프로젝트입니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong>child 1:</strong> infile을 열고 <code>dup2(infd, 0)</code>,
              <code>dup2(pipefd[1], 1)</code>로 입력/출력을 연결한 뒤
              <code>cmd1</code> 실행.
            </li>
            <li>
              <strong>child 2:</strong> outfile을 열고
              <code>dup2(pipefd[0], 0)</code>, <code>dup2(outfd, 1)</code>로
              파이프를 입력에 연결한 뒤 <code>cmd2</code> 실행.
            </li>
            <li>
              <strong>PATH 탐색:</strong> 명령에 <code>/</code>가 있으면 그
              경로를, 없으면 <code>PATH</code>를 순회해 실행 파일을 찾습니다.
            </li>
            <li>
              <strong>종료 코드:</strong> <code>WIFEXITED</code>/<code>WEXITSTATUS</code>로
              마지막 자식의 상태를 반환하고, 시그널 종료는
              <code>128 + signo</code>로 처리합니다.
            </li>
            <li>
              <strong>FD 정리:</strong> 부모와 자식에서 사용하지 않는 pipe
              끝을 닫고, <code>0666 &amp; ~umask</code>로 outfile 권한을
              shell과 맞춥니다.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>fork와 execve 사이에서 FD를 세팅한다</h3>
            <p>
              이미 컴파일된 <code>cmd1</code>/<code>cmd2</code>의 내부를 고칠
              수는 없습니다. 자식이 <code>execve</code>로 덮어써지기 전에
              <code>dup2</code>로 0번/1번 FD를 바꿔 두면, 새 프로그램은
              바뀐 표준 입출력을 그대로 물려받습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>pipe 참조 카운트와 close 순서</h3>
            <p>
              <code>read</code>는 쓰기 끝이 모두 닫혀야 EOF를 봅니다. 부모가
              <code>pipefd[1]</code>을 들고 있으면 자식이 끝나도 read가
              영원히 기다립니다. 반대로 <code>pid2</code>를 만들기 전에
              <code>waitpid(pid1)</code>을 호출하면 64KB 이상 출력에서
              deadlock이 생깁니다. 두 자식을 먼저 만들고, 부모의 pipe 끝을
              닫은 뒤 기다리는 순서로 구현했습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>F_OK와 X_OK를 구분한다</h3>
            <p>
              경로에 <code>/</code>가 포함된 명령은 존재 여부만
              <code>F_OK</code>로 확인하고 <code>execve</code>에 맡깁니다.
              실행 권한이 없으면 <code>execve</code>가 실패해
              <code>126</code>으로 처리됩니다. 여기서 <code>X_OK</code>로
              미리 걸러 버리면 “파일은 있는데 권한이 없는” 경우와 “없는
              명령”이 모두 <code>127</code>로 뭉개집니다.
            </p>
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/pipex-pipeline.svg"
              alt="infile, child 1, pipe, child 2, outfile로 이어지는 FD 흐름과 dup2 위치"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              두 자식은 동시에 실행되고, 부모는 사용하지 않는 pipe 끝을 닫고
              기다립니다.
            </figcaption>
          </figure>

          <div class="terminal">
            <div class="terminal-bar" aria-hidden="true">
              <span></span><span></span><span></span><em>pipex</em>
            </div>
            <pre><span class="prompt">$</span> ./pipex infile "cat" "wc -l" outfile
<span class="ok">→ shell: &lt; infile cat | wc -l &gt; outfile</span>
<span class="prompt">$</span> ./pipex infile "nocmd" "wc -l" outfile
<span class="warn">→ 127 (command not found)</span>
<span class="prompt">$</span> ./pipex infile "cat" "./noexec" outfile
<span class="warn">→ 126 (permission denied)</span></pre>
          </div>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>100 / 100</strong><span>42 평가 · 2026.10.30</span>
            </div>
            <div class="verification-card">
              <strong>12 / 14</strong><span>자체 비교 자동 일치</span>
            </div>
            <div class="verification-card">
              <strong>126 / 127</strong><span>권한 오류 / 없는 명령</span>
            </div>
          </div>
          <p>
            cat/grep/wc 파이프라인, PATH 탐색, 없는 명령(127), 실행 권한
            없음(126), 출력 파일 권한, EOF 전파를 확인했습니다. 자체 비교
            스크립트 14개 중 2개는 <code>ls</code>가 출력 파일 생성 시점을
            비교하는 테스트 하네스 경합으로 자동 일치하지 않았고, 코드 동작
            자체는 수동으로 확인했습니다. “14/14 통과”라고 주장하지 않습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>FD는 “닫으면 끝”이 아니라 참조 카운트와 수명이 있는 자원이다.</li>
            <li>에러 메시지와 종료 코드는 별개이며, shell 호환성은 코드로 증명해야 한다.</li>
            <li>다음 개선: 다중 pipe/here-doc bonus와 테스트 하네스 경합 제거.</li>
          </ul>
"""

# ---------------------------------------------------------------------------
# so_long
# ---------------------------------------------------------------------------

SO_LONG_ARTICLE = """
          <h2 id="context">이 프로젝트는</h2>
          <p>
            so_long은 MiniLibX로 만든 2D 타일 기반 탈출 게임입니다. 플레이어는
            <code>W/A/S/D</code>로 이동해 모든 수집품(<code>C</code>)을 모은 뒤
            출구(<code>E</code>)로 나가야 합니다. 맵은 <code>.ber</code> 파일로
            주어지고, 게임은 맵 규칙과 도달 가능성을 먼저 검증합니다.
          </p>
          <p>
            42 평가본은 <strong>32×32 XPM 텍스처</strong>와
            <strong>타일별 직접 렌더링</strong>을 사용합니다. 초기에는 64×64
            에셋도 실험했지만, 2026-10-31 리팩터링에서 32×32로 정리했습니다.
            README에 적힌 단일 프레임버퍼/더블 버퍼링 설계는 최종 코드에
            포함되어 있지 않습니다.
          </p>

          <h2 id="built">내가 구현한 것</h2>
          <ul>
            <li>
              <strong>Map parsing:</strong> <code>get_next_line</code>으로
              <code>.ber</code>를 읽고, 확장자·빈 줄·직사각형·NULL 종료 2D
              배열을 검증합니다.
            </li>
            <li>
              <strong>Map rules:</strong> 외곽 벽, <code>P</code> 1개,
              <code>E</code> 1개, <code>C</code> 1개 이상, 허용 문자만 있는지
              확인합니다.
            </li>
            <li>
              <strong>BFS reachability:</strong> 맵 복사본에서 힙 큐로 BFS를
              돌려 모든 <code>C</code>와 <code>E</code>에 도달 가능한지
              확인합니다.
            </li>
            <li>
              <strong>Textures:</strong> 5종 XPM을 한 번씩 로드하고, 실제
              <code>width/height</code>가 <code>TILE_SIZE</code>(32)와
              다르면 이미지를 파괴하고 실패 처리합니다.
            </li>
            <li>
              <strong>Rendering & events:</strong> 바닥 위에 벽/출구/수집품을
              그리고 플레이어를 오버레이합니다. <code>mlx_hook</code>으로
              키 입력과 창 닫기를 처리합니다.
            </li>
            <li>
              <strong>Teardown:</strong> textures → window → display → map
              순서로 역순 해제합니다.
            </li>
          </ul>

          <h2 id="decisions">핵심 엔지니어링 결정</h2>
          <div class="decision">
            <span class="decision-label">Decision 01</span>
            <h3>재귀 DFS 대신 힙 큐 BFS</h3>
            <p>
              큰 맵에서 재귀 DFS는 OS 콜스택 한계를 넘어 segfault를 만들 수
              있습니다. <code>rows × cols</code> 크기의 큐를 힙에 할당하고
              BFS로 상하좌우를 확장해 경로를 검증했습니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 02</span>
            <h3>원본 맵이 아니라 복사본에서 탐색</h3>
            <p>
              방문 표시를 원본 맵에 덮어쓰면 이후 렌더링이 깨집니다. 맵을
              복사해 <code>X</code>로 방문 표시를 하고, 탐색이 끝나면 복사본만
              해제합니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 03</span>
            <h3>XPM 크기를 로드 직후 검증</h3>
            <p>
              64×64 XPM을 32×32 타일로 그리면 메모리 범위를 벗어나거나
              텍스처가 밀립니다. <code>mlx_xpm_file_to_image</code>가 돌려준
              실제 크기가 <code>TILE_SIZE</code>와 다르면 즉시
              <code>mlx_destroy_image</code>로 해제하고 실패합니다.
            </p>
          </div>
          <div class="decision">
            <span class="decision-label">Decision 04</span>
            <h3>전역 변수 없이 하나의 <code>t_game</code></h3>
            <p>
              MiniLibX 콜백은 <code>void *param</code> 하나만 받습니다. 맵,
              플레이어 좌표, 수집품 수, 이동 횟수, 텍스처, MLX 포인터를
              <code>t_game</code> 하나에 모아 콜백에서 역참조합니다. 전역
              변수를 쓰지 않고 상태 전이를 한 곳에 모을 수 있습니다.
            </p>
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/so-long-preview.png"
              alt="so_long의 실제 simple.ber 맵과 32×32 XPM 타일로 구성한 정적 프리뷰"
              width="1692"
              height="668"
              loading="lazy"
            />
            <figcaption>
              실제 <code>simple.ber</code>와 <code>textures/</code> 32×32
              에셋으로 만든 정적 프리뷰. 실행 중 스크린샷이 아니라 초기 맵
              렌더링입니다.
            </figcaption>
          </figure>

          <div class="callout">
            <strong>평가본 기준:</strong> 최종 제출본은 32×32 XPM과 타일별
            직접 렌더링을 사용합니다. 초기 64×64 실험과 README의
            framebuffer/더블 버퍼링 설명은 최종 코드에 포함되지 않았습니다.
            이 페이지는 코드와 git 이력으로 확인한 내용만 설명합니다.
          </div>

          <figure class="diagram">
            <img
              src="../assets/img/so-long-architecture.svg"
              alt="main, map validation, init_game, mlx_loop와 각 소스 파일의 역할"
              width="640"
              height="360"
              loading="lazy"
            />
            <figcaption>
              맵 검증 → 게임 초기화 → 이벤트 루프 → 역순 자원 해제.
            </figcaption>
          </figure>

          <h2 id="verification">검증</h2>
          <div class="verification-grid">
            <div class="verification-card">
              <strong>100 / 100</strong><span>42 평가 · 2026.11.01</span>
            </div>
            <div class="verification-card">
              <strong>32×32</strong><span>평가본 XPM 타일 크기</span>
            </div>
            <div class="verification-card">
              <strong>0 globals</strong><span>단일 t_game 상태 구조체</span>
            </div>
          </div>
          <p>
            직사각형이 아닌 맵, 외곽 벽이 깨진 맵, <code>P/E/C</code> 개수가
            잘못된 맵, 도달 불가능한 수집품이 있는 맵을 거부하는지 확인했습니다.
            이 페이지의 프리뷰는 실제 맵과 에셋을 사용하지만, 로컬 재빌드는
            MiniLibX 설정 문제로 수행하지 못했으므로 “재빌드 성공”이라고
            주장하지 않습니다.
          </p>

          <h2 id="learned">배운 점 / 다음 개선</h2>
          <ul>
            <li>그래픽스 프로그램도 결국 입력 검증과 자원 수명의 문제다.</li>
            <li>이벤트 콜백에서는 전역 변수 대신 명시적인 상태 구조체가 낫다.</li>
            <li>다음 개선: 애니메이션/적 AI bonus, 그리고 64×64·framebuffer 설계를 실제로 측정해 비교.</li>
          </ul>
"""


PAGES = [
    dict(
        slug="libft",
        name="libft",
        title="libft — 42 Common Core | Namyoung Kim",
        description="C 표준 라이브러리의 핵심 동작을 직접 구현한 42 libft 프로젝트. 43개 함수, memmove overlap, split/list allocation failure, Makefile. 100/100.",
        milestone="Milestone 0",
        score="100 / 100",
        date="2026.02.10",
        stack="C · Make",
        subtitle="C 표준 라이브러리를 직접 구현하며, 메모리와 문자열의 경계를 익힌 프로젝트.",
        summary=[
            ("Problem", "libc 함수를 그대로 쓰지 않고, 호출자가 기대하는 동작 계약을 직접 구현해야 합니다."),
            ("Approach", "43개 함수를 libc·유틸리티·연결 리스트로 나누고, overlap·할당 실패·경계 조건을 코드에 명시했습니다."),
            ("Result", "42 평가 100/100. 이후 ft_printf, push_swap, pipex, so_long이 같은 libft.a를 링크했습니다."),
        ],
        article=LIBFT_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="../index.html#milestones",
        prev_label="Milestone 0",
        next_href="ft_printf.html",
        next_label="ft_printf",
    ),
    dict(
        slug="ft_printf",
        name="ft_printf",
        title="ft_printf — 42 Common Core | Namyoung Kim",
        description="가변 인자와 format specifier를 직접 파싱해 printf를 재구현한 42 프로젝트. %c %s %p %d %i %u %x %X %%. 100/100.",
        milestone="Milestone 1",
        score="100 / 100",
        date="2026.06.23",
        stack="C · libft · stdarg",
        subtitle="가변 인자와 format specifier를 직접 파싱해 printf를 재구현한 프로젝트.",
        summary=[
            ("Problem", "printf의 가변 인자 소비, 포맷 문자열 파싱, 출력 길이 반환을 모두 재현해야 합니다."),
            ("Approach", "%를 기준으로 리터럴과 변환을 분리하고, specifier별 writer가 실제 출력 길이를 반환하게 했습니다."),
            ("Result", "42 평가 100/100. 지원 범위는 specifier-only이며 flags/width/precision은 다음 개선으로 남겼습니다."),
        ],
        article=FT_PRINTF_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="libft.html",
        prev_label="libft",
        next_href="get_next_line.html",
        next_label="get_next_line",
    ),
    dict(
        slug="get_next_line",
        name="get_next_line",
        title="get_next_line — 42 Common Core | Namyoung Kim",
        description="fd에서 한 줄씩 안전하게 읽는 get_next_line. static remainder, BUFFER_SIZE, doubling, dangling pointer cleanup. 100/100.",
        milestone="Milestone 1",
        score="100 / 100",
        date="2026.06.20",
        stack="C · read · static",
        subtitle="fd에서 한 줄씩 안전하게 읽어오는 함수. static remainder와 doubling을 직접 설계했습니다.",
        summary=[
            ("Problem", "read()는 줄 경계를 보장하지 않으므로, 다음 호출을 위해 남은 데이터를 보존해야 합니다."),
            ("Approach", "rd_buf(임시), rem_buf(static), ans(스택 메타데이터 + 힙 문자열)로 역할을 분리하고 doubling으로 확장했습니다."),
            ("Result", "42 평가 100/100. mandatory single-fd 구현이며, 다중 fd bonus는 포함하지 않았습니다."),
        ],
        article=GNL_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="ft_printf.html",
        prev_label="ft_printf",
        next_href="born2beroot.html",
        next_label="born2beroot",
    ),
    dict(
        slug="born2beroot",
        name="born2beroot",
        title="born2beroot — 42 Common Core | Namyoung Kim",
        description="Debian 12 VM을 구축하고 LVM, SSH, UFW, sudo, monitoring, LEMP bonus로 서버를 조인 42 시스템 관리 프로젝트. 125/100.",
        milestone="Milestone 1",
        score="125 / 100",
        date="2026.06.23",
        stack="Debian 12 · Shell · VirtualBox",
        subtitle="Debian 12 가상 머신을 세우고, 최소 권한과 기본 차단으로 서버를 조인 프로젝트.",
        summary=[
            ("Problem", "VM, 파티션, 계정, 네트워크, 보안 정책, 모니터링을 처음부터 구성하고 설명해야 합니다."),
            ("Approach", "Debian 12 minimal + LVM, SSH/UFW/sudo/password policy, cron monitoring, bonus LEMP 스택을 적용했습니다."),
            ("Result", "42 평가 125/100 (bonus 포함). 비밀번호·키·실제 호스트 정보는 공개하지 않습니다."),
        ],
        article=B2BR_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="get_next_line.html",
        prev_label="get_next_line",
        next_href="push_swap.html",
        next_label="push_swap",
    ),
    dict(
        slug="push_swap",
        name="push_swap",
        title="push_swap — 42 Common Core | Namyoung Kim",
        description="두 스택과 제한된 연산으로 최소 명령 정렬을 구현한 42 push_swap. deque, Turk algorithm, checker bonus, 500개 평균 5,102 명령. 125/100.",
        milestone="Milestone 2",
        score="125 / 100",
        date="2026.10.23",
        stack="C · Algorithms · Deque",
        subtitle="두 스택과 11개 연산으로 숫자를 정렬하되, 출력 명령어 수를 최소화하는 프로젝트.",
        summary=[
            ("Problem", "제한된 연산으로 정렬하고, 평가 기준인 출력 명령어 수를 최소화해야 합니다."),
            ("Approach", "원형 양방향 deque, Turk algorithm, 회전 비용 계산, rr/rrr 결합, checker bonus를 구현했습니다."),
            ("Result", "42 평가 125/100. 500개 입력 20회 평균 5,102개 명령, checker 60/60 OK."),
        ],
        article=PUSH_SWAP_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="born2beroot.html",
        prev_label="born2beroot",
        next_href="pipex.html",
        next_label="pipex",
    ),
    dict(
        slug="pipex",
        name="pipex",
        title="pipex — 42 Common Core | Namyoung Kim",
        description="fork, pipe, dup2, execve로 shell 파이프라인과 리다이렉션을 재현한 42 pipex. FD 수명, deadlock, 126/127 종료 코드. 100/100.",
        milestone="Milestone 2",
        score="100 / 100",
        date="2026.10.30",
        stack="C · Unix · Processes",
        subtitle="shell의 &lt; infile cmd1 | cmd2 &gt; outfile을 fork, pipe, dup2, execve로 재현한 프로젝트.",
        summary=[
            ("Problem", "파이프라인과 리다이렉션을 직접 구현하고, FD 수명·종료 코드·PATH 탐색을 맞춰야 합니다."),
            ("Approach", "두 자식 프로세스, dup2 재배선, 부모의 pipe close, waitpid, 126/127 에러 처리를 구현했습니다."),
            ("Result", "42 평가 100/100. 정상 파이프·PATH·에러 코드를 검증했고, 자체 비교 2건은 하네스 경합으로 분리했습니다."),
        ],
        article=PIPEX_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="push_swap.html",
        prev_label="push_swap",
        next_href="so_long.html",
        next_label="so_long",
    ),
    dict(
        slug="so_long",
        name="so_long",
        title="so_long — 42 Common Core | Namyoung Kim",
        description="MiniLibX로 만든 2D 탈출 게임. BFS 맵 검증, 32×32 XPM, 타일 직접 렌더링, 이벤트 훅, 역순 자원 해제. 100/100.",
        milestone="Milestone 2",
        score="100 / 100",
        date="2026.11.01",
        stack="C · MiniLibX · X11",
        subtitle="MiniLibX로 만든 2D 탈출 게임. 맵 검증, BFS, XPM 타일, 이벤트 루프를 직접 다뤘습니다.",
        summary=[
            ("Problem", ".ber 맵을 검증하고, 플레이어를 움직여 모든 C를 모은 뒤 E로 탈출하는 게임을 만들어야 합니다."),
            ("Approach", "GNL 파서, 맵 규칙 검사, BFS 도달성, 32×32 XPM 검증, 타일 직접 렌더링, mlx_hook, 역순 teardown을 구현했습니다."),
            ("Result", "42 평가 100/100. 최종 제출본은 32×32 직접 렌더링이며, 64×64/더블 버퍼링은 주장하지 않습니다."),
        ],
        article=SO_LONG_ARTICLE,
        toc=[
            ("context", "이 프로젝트는"),
            ("built", "내가 구현한 것"),
            ("decisions", "핵심 엔지니어링 결정"),
            ("verification", "검증"),
            ("learned", "배운 점 / 다음 개선"),
        ],
        prev_href="pipex.html",
        prev_label="pipex",
        next_href="../index.html#milestones",
        next_label="Milestone 2 complete",
    ),
]


def main() -> None:
    PROJECTS.mkdir(parents=True, exist_ok=True)
    for data in PAGES:
        html = page(**data)
        out = PROJECTS / f"{data['slug']}.html"
        out.write_text(html, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
