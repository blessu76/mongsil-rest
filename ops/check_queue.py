#!/usr/bin/env python3
"""큐 폴더의 모든 글 형식을 검사한다. 발행·git 은 하지 않는다.

ops/journal_md.read_editions 재사용 — 12개 언어판 + title/desc/body + copy_review 검수가 갖춰졌는지 확인한다.
사용법: python3 ops/check_queue.py --queue ~/.ipe/queue/mongsil

종료 코드: 0 모두 정상 · 1 불량 글 있음 · 2 큐 비었음 또는 디렉토리 없음
"""
import argparse
import os
import re
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from journal_md import read_editions  # noqa: E402


def check_queue(queue_dir):
    """큐 폴더를 돌아 모든 글의 형식을 검사한다. (정상, 불량) 리스트 반환."""
    if not os.path.isdir(queue_dir):
        return [], [{"folder": queue_dir, "error": "큐 디렉토리가 없음"}]

    names = sorted(n for n in os.listdir(queue_dir)
                   if re.fullmatch(r"\d+-[a-z0-9]+(?:-[a-z0-9]+)*", n)
                   and os.path.isdir(os.path.join(queue_dir, n)))

    results = []
    for name in names:
        folder = os.path.join(queue_dir, name)
        try:
            read_editions(folder)
            results.append({"folder": name, "status": "ok"})
        except (ValueError, OSError, ImportError) as e:
            results.append({"folder": name, "status": "bad", "error": str(e)})
    return results


def main():
    ap = argparse.ArgumentParser(description="큐 폴더의 모든 글 형식을 검사한다.")
    ap.add_argument("--queue", required=True, help="큐 폴더 경로")
    a = ap.parse_args()

    results = check_queue(a.queue)
    if not results:
        print("EMPTY: 큐 폴더가 비었거나 디렉토리가 없음", file=sys.stderr)
        return 2

    ok_count = sum(1 for r in results if r["status"] == "ok")
    bad_count = sum(1 for r in results if r["status"] == "bad")

    print(f"총 {len(results)}개 중 {ok_count}개 정상, {bad_count}개 불량")
    for r in results:
        if r["status"] == "ok":
            print(f"  OK   {r['folder']}")
        else:
            print(f"  BAD  {r['folder']}: {r.get('error', '알 수 없음')}")

    return 1 if bad_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
