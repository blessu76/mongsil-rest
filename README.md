# mongsil.ipe.rest

몽실이 키우기(Mongsil) 소개 사이트의 소스 저장소입니다. 정적 HTML을 미리 생성해 GitHub Pages로 제공하며, 도메인(`mongsil.ipe.rest`)은 `CNAME`에 있습니다. 별도의 서버 런타임이나 데이터베이스 없이 정적 파일과 발행용 스크립트만으로 동작합니다.

## 개요 · 소개

- 몽실이 키우기는 죽지 않는 다마고치류 펫 돌봄 게임을 소개하는 사이트입니다. 서두르지 않아도 괜찮다는 결을 문안과 저널로 전합니다.
- 사이트는 홈 · 소개 · 저널 · 개인정보처리방침 · 이용약관으로 이루어지고, 한국어를 루트(`/`)에, 나머지 언어를 하위 경로(`/<언어>/`)에 둡니다.
- 공통 12개 언어를 지원합니다: `en`, `ko`, `ja`, `zh-Hant`, `es`, `pt-BR`, `fr`, `de`, `id`, `th`, `vi`, `tr`. 이 목록은 비공개 웹킷(`ipe_web_kit`)의 `languages.SUPPORTED`를 따릅니다.
- 생성 HTML, 사이트맵, `robots.txt`, `llms.txt`, 언어 전환 스크립트는 레포에 함께 커밋합니다. 페이지를 직접 손으로 고치지 않고 항상 `scripts/build.py`로 다시 만듭니다.
- 운영: ipe() (ipe Studio · 개인 개발자 Davy Kim). 광고 없음, 자체 서버·별도 계정 없음, 기기 저장 및 선택적 iCloud 동기화.

## 빠른 시작 (설치 · 실행)

준비물은 Python 3(표준 라이브러리만 사용)와 로컬 `ipe_web_kit` 클론입니다. 웹킷은 비공개라 레포에 들어 있지 않고 `vendor/ipe_web_kit.lock`(태그·커밋·파일 목록 해시)으로만 고정됩니다.

```sh
# 1) 고정된 웹킷을 로컬 클론에서 vendor/ 로 설치 (lock 의 태그를 그대로 사용)
python3 scripts/kit_lock.py sync --kit ~/Developer/ipe_web_kit

# 2) 페이지·사이트맵·llms.txt·404 생성 (assets/ipe-lang.js 도 함께 복사)
python3 scripts/build.py

# 3) 커밋 전 초록불 확인 (단위 시험 → 생성본 최신 여부 → geo 검사)
bash scripts/check.sh
```

로컬에서 눈으로 볼 때는 정적 서버를 쓰면 됩니다.

```sh
python3 -m http.server 8000    # http://localhost:8000/ (루트 = 한국어)
```

## 폴더 구조

```
build/없음 — 생성물은 레포 루트에 곧바로 커밋됩니다
├─ index.html, about/, en/, ja/ …       build.py 가 만든 언어별 페이지 (루트 = ko)
├─ privacy/, terms/                     개인정보처리방침 · 이용약관 (언어별 하위 경로)
├─ journal/<slug>/<언어>/               저널 글 페이지 (발행분)
├─ 404.html                             GitHub Pages 가 쓰는 404 (noindex)
├─ sitemap.xml, robots.txt, llms.txt    SEO · LLM 안내 파일 (build.py 생성)
├─ CNAME                                커스텀 도메인 (mongsil.ipe.rest)
├─ assets/                              CSS · 이미지 · 언어 전환 스크립트
│   ├─ mongsil.css, mongsil-lang.js     사이트 자체 자산 (CSS_V 로 캐시 무효화)
│   ├─ ipe-lang.js                      웹킷 langswitch 가 복사하는 공용 스크립트
│   └─ img/                             hero.svg · icon.svg · og-share.png
├─ content/
│   ├─ site/<언어>.json                 화면 문안 · 네비 · 법적 문구 (12개 언어)
│   └─ journal/<slug>/<언어>.md         저널 원문 (front matter + Markdown)
├─ scripts/
│   ├─ build.py                         모든 페이지·SEO 파일 생성기
│   ├─ check.sh                         커밋 전 초록불 게이트 (unit → build → geocheck)
│   ├─ kit_lock.py                      비공개 웹킷 고정 · 설치 · 검증
│   ├─ journal_md.py                    저널 front matter 파서 · Markdown 렌더러
│   └─ generate_og_share.py             공유 이미지 보조 스크립트
├─ ops/                                 저널 발행 자동화 (맥 LaunchAgent)
│   ├─ journal_gate.py                  오후 랜덤 발행 게이트 (12:00~17:44 KST)
│   ├─ publish_next.py                  큐 맨 앞 글 발행 (build → check → commit)
│   ├─ check_queue.py                   큐 전체 형식 검사
│   ├─ queue_seed/                      초기 큐 시드 글
│   └─ rest.ipe.mongsil-publish.plist   LaunchAgent 정의
├─ tests/                               unittest (test_site.py · test_kit_lock.py)
└─ vendor/
    ├─ ipe_web_kit.lock                 고정 태그·커밋·매니페스트 해시
    └─ ipe_web_kit/                     설치된 비공개 웹킷 (gitignore · 커밋하지 않음)
```

## 페이지와 문안

- 한국어는 루트, 나머지는 `/<언어>/`입니다. 공통 12개 언어는 웹킷 언어 목록을 따릅니다.
- 각 언어의 홈·소개·저널 목록·개인정보처리방침·이용약관을 `scripts/build.py`가 생성합니다. 문안은 `content/site/<언어>.json`에서 고칩니다.
- 저널 원문은 `content/journal/<글>/<언어>.md`입니다. 기존 한국어·영어 글은 두 원본 주소에서 계속 읽을 수 있습니다. 번역판이 없는 언어의 목록은 영어 원문으로 연결합니다.
- `assets/mongsil.css` 또는 사이트 자체 자산을 수정할 때는 `scripts/build.py`의 `CSS_V`도 갱신합니다.

## 아키텍처

`scripts/build.py`가 유일한 페이지 생성기입니다. 웹킷의 `languages` · `langswitch` · `seo` 모듈과 `scripts/journal_md.py`를 불러와, 렌더러 함수(`page_home` · `page_about` · `page_journal` · `page_post` · `page_legal` · `page_404`)로 각 페이지 문자열을 만든 뒤 파일로 씁니다.

- **문안 분리**: 화면에 보이는 글자는 코드가 아니라 `content/site/<언어>.json`에 있습니다. 이 파일은 `nav`(메뉴) · `site`(본문 문안) · `legal`(법적 고지) · `effective`(시행일) 키로 나뉩니다. 문안을 고치려면 코드가 아니라 이 JSON을 고칩니다.
- **다국어 · SEO**: 각 페이지는 `seo.alternate_links`로 hreflang 대체 링크를 만들고 `x-default`는 한국어로 둡니다. 홈에는 JSON-LD(`WebSite` + `VideoGame`)를 넣되 날짜·가격·평점·스토어 URL 같은 확인되지 않은 사실은 넣지 않습니다. 루트의 자동 언어 이동은 검색엔진·공유 링크에 불리해 끕니다(언어 전환은 사용자가 직접).
- **저널 정렬**: `journal_md.load_posts`가 각 글의 언어판을 읽어 발행일·시각(`date` · `time`) 내림차순으로 정렬합니다. 번역판이 없는 언어의 목록은 영어 원문으로 연결하고 `original` 표시를 붙입니다.
- **캐시 무효화**: `assets/mongsil.css` 또는 사이트 자체 자산을 고치면 `build.py`의 `CSS_V`도 함께 올립니다. `ipe-lang.js`는 `langswitch.asset_version()`을 씁니다.
- **생성물 커밋**: 생성 HTML과 공개용 언어 스크립트는 레포에 포함합니다. 그래서 `check.sh`가 "생성본이 최신인지"를 검사합니다.

## 테스트 · 품질

`scripts/check.sh`가 커밋 전 초록불 게이트입니다. 세 단계를 차례로 돌리고, 모두 통과해야 `GREEN`을 찍습니다.

1. **단위 시험** — `python3 -m unittest discover -s tests`. `tests/test_site.py`(57개)는 페이지 최신 여부·메뉴·hreflang·캐시 무효화·금지어·저널 발행·언어 링크를, `tests/test_kit_lock.py`(7개)는 웹킷 lock 일치·불일치·미설치를 임시 폴더에서 검증합니다.
2. **생성본 최신 여부** — 임시 폴더에 레포를 복사해 `build.py`를 다시 돌린 뒤, 커밋된 HTML · `assets/ipe-lang.js` · `sitemap.xml` · `robots.txt` · `llms.txt`를 비교합니다. 다르면 `stale`로 실패하니 `python3 scripts/build.py`를 다시 돌려 커밋합니다.
3. **geo 검사** — 빌드 사본을 `_site`처럼 두고 `python3 -m ipe_web_kit.geocheck <사본> --host mongsil.ipe.rest`로 검사합니다.

`tests/test_site.py`는 `FORBIDDEN` 목록(예: "릴리즈", "Firebase")과 분석 스크립트 태그(`gtag` · googletagmanager 등)가 생성물에 들어가지 않았는지도 확인합니다.

## 빌드 · 배포

- **빌드**: `python3 scripts/build.py`. 별도 번들러·패키지 매니저 없이 표준 라이브러리만 씁니다.
- **웹킷 고정**: 비공개 웹킷은 `vendor/ipe_web_kit.lock`의 `tag` · `commit` · `manifest_sha256`으로 고정합니다. `vendor/ipe_web_kit/`은 gitignore되어 커밋하지 않습니다. 설치·검증은 `python3 scripts/kit_lock.py check`(또는 `sync --kit <클론>`)로만 합니다.
- **배포**: GitHub Pages가 레포의 정적 파일을 그대로 서빙합니다. 도메인은 `CNAME`. 빌드 산출물을 별도로 업로드하지 않고, 생성물을 커밋해 push하면 그대로 반영됩니다.
- **저널 자동 발행**: `ops/rest.ipe.mongsil-publish.plist`의 LaunchAgent가 오후(12:00 KST부터 15분마다) `ops/journal_gate.py`를 부릅니다. 게이트는 12:00~17:44 KST 사이의 슬롯 시각을 정하고, 그 시각이 되면 `ops/publish_next.py`를 돌립니다. 발행은 작업 트리 확인 → `git pull --ff-only origin main` → 큐 맨 앞 글을 `content/journal/<slug>/`로 복사하며 발행 시각을 찍음 → `scripts/build.py` → `scripts/check.sh` → `git commit` 순서입니다. **push는 기본 꺼짐**이고 `MONGSIL_PUSH=1`일 때만 별도 단계로 합니다(플리스트가 설정). push가 거절·실패해도 발행은 성공으로 보고 큐 폴더를 `.published/`로 옮깁니다.
- **발행 클론의 웹킷**: 발행 시 고정 웹킷이 없으면 `~/Developer/ipe_web_kit` 또는 `MONGSIL_WEB_KIT` 경로의 로컬 클론에서 준비합니다(`kit_lock.ensure_for_publish`). CI에서는 `IPE_WEB_KIT_DEPLOY_KEY` 시크릿으로 처리합니다.

```sh
python3 ops/check_queue.py --queue ~/.ipe/queue/mongsil         # 큐 전체 형식 검사
python3 ops/publish_next.py --queue ~/.ipe/queue/mongsil --dry-run   # 쓰지 않고 첫 글·예정 시각만
```

## AI 작업 안내

- AI(Codex · Claude 등) 공통 작업 규칙은 [`AGENTS.md`](AGENTS.md)에 있습니다.
- Claude Code용 진입점은 [`CLAUDE.md`](CLAUDE.md)이며, 내용은 `AGENTS.md`를 가리키는 한 줄입니다.
- 요약: `check.sh`가 초록이기 전에는 커밋하지 않습니다. 생성 HTML은 `build.py`로만 만들고 손으로 고치지 않습니다. 비공개 웹킷은 `kit_lock.py`로만 설치·검증합니다. 개인정보처리방침·이용약관 문구는 건드리지 않습니다. 비밀값·접속 좌표를 커밋하지 않습니다.
- 기획 문서는 이 코드 레포가 아니라 `/Users/davy.kim/Developer/_ipe/foundry/F-032_mongsil/web/`에 둡니다.

## 저널 발행 (수동)

자동 발행과 같은 스크립트를 손으로도 돌릴 수 있습니다.

- 큐 위치는 기본 `~/.ipe/queue/mongsil/`이고, `NN-slug` 형식 폴더의 맨 앞 글부터 처리합니다.
- 번역판을 넣는 글은 12개 언어판 모두에 `copy_review: iris` 및 `copy_review_date` 검수일을 적어야 합니다. 기존 한국어·영어 원문 큐는 그대로 발행할 수 있습니다.
- 발행 시각은 틱 시각이 아니라 그날의 슬롯 시각으로 찍히며, `publish_next.py --date --time`으로 명시합니다.

```sh
python3 ops/publish_next.py --queue ~/.ipe/queue/mongsil --dry-run   # 아무것도 쓰지 않음
python3 ops/publish_next.py --queue ~/.ipe/queue/mongsil --date 2026-12-26 --time 14:23
```
