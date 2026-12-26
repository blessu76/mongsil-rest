# AGENTS.md — mongsil-rest AI 작업 규칙

이 저장소는 몽실이 키우기 소개 사이트(mongsil.ipe.rest)의 정적 사이트 소스입니다. Codex · Claude 등 AI 도구가 공통으로 지킬 규칙입니다.

## 명령 (Commands)

```sh
python3 scripts/kit_lock.py sync --kit ~/Developer/ipe_web_kit   # 고정 웹킷 설치(lock 태그 그대로)
python3 scripts/build.py                                          # 페이지·SEO 파일 재생성
bash scripts/check.sh                                             # 커밋 전 초록불 게이트 (unit → 생성본 최신 → geocheck)
python3 ops/check_queue.py --queue ~/.ipe/queue/mongsil          # 저널 큐 형식 검사
python3 ops/publish_next.py --queue ~/.ipe/queue/mongsil --dry-run
python3 -m http.server 8000                                       # 로컬 확인 (루트 = 한국어)
```

## 코드 지도 (Code map)

- **페이지 원본(문안)**: `content/site/<언어>.json` — `nav` · `site` · `legal` · `effective` 키. 코드가 아니라 여기서 고친다.
- **저널 원문**: `content/journal/<slug>/<언어>.md` (front matter + Markdown).
- **빌드 스크립트**: `scripts/build.py`가 유일한 페이지 생성기. 렌더러 `page_home` · `page_about` · `page_journal` · `page_post` · `page_legal` · `page_404`. 문안·저널은 `scripts/journal_md.py`(front matter 파서)와 웹킷 `languages` · `langswitch` · `seo` 모듈을 불러 쓴다.
- **검사 · 고정**: `scripts/check.sh`(초록불 게이트), `scripts/kit_lock.py`(웹킷 설치·검증), `tests/`(`test_site.py` · `test_kit_lock.py`), `vendor/ipe_web_kit.lock`(태그·커밋·매니페스트 해시).
- **발행 자동화**: `ops/` — `journal_gate.py`(오후 슬롯), `publish_next.py`(build → check → commit), `rest.ipe.mongsil-publish.plist`(LaunchAgent).
- **언어 폴더**: 한국어는 루트(`/`), 나머지 11개는 `/<언어>/`(`en` · `ja` · `zh-Hant` · `es` · `pt-BR` · `fr` · `de` · `id` · `th` · `vi` · `tr`) — 웹킷 `languages.SUPPORTED`를 따른다.
- **새 페이지 넣을 자리**: 렌더러 함수와 문안 키를 `scripts/build.py`·`content/site/<언어>.json`에 더하고, 언어별 경로·hreflang·`sitemap.xml`은 `build.py`가 생성하게 둔다.
- **손으로 고치면 안 되는 생성 파일**: `index.html` · `about/` · 언어별 페이지 · `privacy/` · `terms/` · `journal/` · `sitemap.xml` · `robots.txt` · `llms.txt` · `404.html` · `assets/ipe-lang.js`.
- 자세한 구조와 배포 방식은 `README.md`를 참고한다.

## 규칙 (Rules)

- **`scripts/check.sh`가 GREEN이기 전에는 커밋하지 않는다.** 단위 시험 → 생성본 최신 여부 → geo 검사 세 단계를 모두 통과해야 한다. 실패하면 원인을 고치고 다시 돌린다.
- **생성 HTML은 `scripts/build.py`로만 만든다.** 문안은 `content/site/<언어>.json`, 저널 원문은 `content/journal/<slug>/<언어>.md`에서 고치고 다시 생성한다.
- **비공개 웹킷은 `scripts/kit_lock.py`로만 다룬다.** 설치·검증은 `python3 scripts/kit_lock.py sync --kit <클론>`(또는 `check`)으로만 하고, `vendor/ipe_web_kit.lock`의 태그·커밋·해시를 임의로 바꾸지 않는다. 웹킷 자체는 읽기만 한다.
- **`assets/mongsil.css`나 사이트 자체 자산을 고치면 `build.py`의 `CSS_V`도 함께 갱신한다**(캐시 무효화).
- **기획 문서는 이 코드 레포가 아니라 `/Users/davy.kim/Developer/_ipe/foundry/F-032_mongsil/web/`에 둔다.** 이 레포에는 구현·생성 스크립트·발행 자동화만 둔다.
- 저널 발행 자동화(`ops/`)는 맥 LaunchAgent에서 돈다. 발행 글의 `copy_review` 검수 규칙을 어기면 발행이 거절된다.

## 하지 말 것 (Don't)

- `vendor/ipe_web_kit/`(비공개 웹킷)을 직접 고치거나 커밋하지 않는다(gitignore). 고칠 점이 보이면 고치지 말고 제안을 남긴다.
- 생성물(`index.html` · 언어별 페이지 · `sitemap.xml` · `llms.txt` 등)을 손으로 수정하지 않는다 — `build.py`로 다시 만든다.
- 개인정보처리방침·이용약관 문구(`content/site/*.json`의 `legal` · `effective`)를 임의로 고치지 않는다 — 사람 검토가 필요한 영역이다.
- 비밀값·접속 좌표를 커밋하지 않는다 — `.env` · 키 · 토큰 · 내부 IP · DB 주소 · 개인정보를 코드·커밋 메시지·문서에 넣지 않는다.
- 강제 push(`--force`)·`--no-verify`로 검사나 이력을 우회하지 않는다.
- `assets/ipe-lang.js`를 손으로 고치지 않는다 — 웹킷 `langswitch`가 복사한다.

## 브랜치·커밋

- 기본 브랜치는 `main`이며 GitHub Pages가 이 브랜치의 정적 파일을 그대로 서빙한다(도메인 `CNAME` = `mongsil.ipe.rest`).
- 작업 브랜치에서 일하고, push 전 `bash scripts/check.sh`가 GREEN인지 확인한다. 생성물을 커밋해야 push가 그대로 반영된다.
- 발행 자동화는 `git pull --ff-only origin main` 뒤 build·check·commit 순서로 돈다. push는 기본 꺼짐이고 `MONGSIL_PUSH=1`일 때만 한다.

## 완료 기준 (Definition of done)

- `bash scripts/check.sh`가 **GREEN**(단위 시험 · 생성본 최신 · geo 검사 모두 통과).
- 화면이 바뀌는 변경이면 375px·320px 폭에서 렌더를 확인한다.
- 관련 문서(`AGENTS.md` · `README.md`)를 갱신했고, 삭제된 파일이 0개다.
- 확인 필요: CI에서 도는 검사 목록(README 「저널 자동 발행」의 `IPE_WEB_KIT_DEPLOY_KEY` 관련 CI는 레포에서 직접 확인하지 못함).
