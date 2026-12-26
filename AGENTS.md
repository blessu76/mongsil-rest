# AGENTS.md — mongsil-rest AI 작업 규칙

이 저장소는 몽실이 키우기 소개 사이트(mongsil.ipe.rest)의 정적 사이트 소스입니다. Codex · Claude 등 AI 도구가 공통으로 지킬 규칙입니다.

## 반드시 지킬 것

- **`scripts/check.sh`가 GREEN이기 전에는 커밋하지 않는다.** 세 단계(단위 시험 → 생성본 최신 여부 → geo 검사)를 모두 통과해야 한다. 실패하면 원인을 고치고 다시 돌린다.
- **생성 HTML은 `scripts/build.py`로만 만든다.** `index.html` · `about/` · 언어별 페이지 · `privacy/` · `terms/` · `journal/` · `sitemap.xml` · `robots.txt` · `llms.txt` · `404.html`은 생성물이므로 손으로 고치지 않는다. 문안은 `content/site/<언어>.json`, 저널 원문은 `content/journal/<slug>/<언어>.md`에서 고치고 다시 생성한다.
- **비공개 웹킷은 `scripts/kit_lock.py`로만 다룬다.** `vendor/ipe_web_kit/`은 커밋하지 않는다(gitignore). 설치·검증은 `python3 scripts/kit_lock.py sync --kit <클론>`(또는 `check`)으로만 하고, `vendor/ipe_web_kit.lock`의 태그·커밋·해시를 임의로 바꾸지 않는다. 웹킷 자체는 읽기만 한다 — 고칠 점이 보이면 고치지 말고 제안을 남긴다.
- **개인정보처리방침·이용약관 문구는 건드리지 않는다.** `content/site/*.json`의 `legal` · `effective` 키와 관련된 문구 변경은 사람의 검토가 필요한 영역이다.
- **비밀값·접속 좌표를 커밋하지 않는다.** `.env` · 키 · 토큰 · 내부 IP · DB 주소 · 개인정보를 코드·커밋 메시지·문서에 넣지 않는다.
- **기획 문서는 이 코드 레포가 아니라 `/Users/davy.kim/Developer/_ipe/foundry/F-032_mongsil/web/`에 둔다.** 이 레포에는 구현·생성 스크립트·발행 자동화만 둔다.

## 자주 쓰는 명령

```sh
python3 scripts/kit_lock.py sync --kit ~/Developer/ipe_web_kit   # 고정 웹킷 설치
python3 scripts/build.py                                          # 페이지·SEO 파일 재생성
bash scripts/check.sh                                             # 커밋 전 초록불 게이트
python3 ops/check_queue.py --queue ~/.ipe/queue/mongsil          # 저널 큐 형식 검사
python3 ops/publish_next.py --queue ~/.ipe/queue/mongsil --dry-run
```

## 주의

- `assets/mongsil.css` 또는 사이트 자체 자산을 고치면 `build.py`의 `CSS_V`도 함께 갱신한다.
- 저널 발행 자동화(`ops/`)는 맥 LaunchAgent에서 돈다. 발행 글의 `copy_review` 검수 규칙을 어기면 발행이 거절된다.
- 자세한 구조와 배포 방식은 `README.md`를 참고한다.
