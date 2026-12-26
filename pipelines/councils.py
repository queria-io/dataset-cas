"""内閣官房のサイトの会議のページから、資料の PDF の一覧・原本・文字起こしを取り込む。

取り込みは shared/council_materials.py。内閣官房のサイトの外にある会議（内閣府・デジタル庁など）は対象にしない。

出力: cas._source.council_links（1 行 = 会議のページの PDF へのリンク）、
      cas._source.council_files（1 行 = 取得した PDF。ページごとの文字起こしを持つ）

出典: 内閣官房ウェブサイト https://www.cas.go.jp/jp/seisakukaigi/index.html
"""

import os
import time

from shared.council_materials import Site, ingest_files, ingest_links

SITE = Site(
    catalog="cas",
    index_url="https://www.cas.go.jp/jp/seisakukaigi/index.html",
    is_council=lambda url: url.startswith(
        ("https://www.cas.go.jp/jp/seisaku/", "https://www.cas.go.jp/jp/seisakukaigi/")
    ),
    user_agent="queria-dataset-cas (+https://queria.io/)",
)
# 会議の資料の取得を終える時刻（ビルドの開始からの分）。Sync の timeout_minutes (350) から、
# dbt build・fdl commit・push の時間を引いた残り。一覧の取得にかかった時間は、資料の取得から減らす
FINISH_MINUTES = int(os.environ.get("CAS_COUNCILS_FINISH_MINUTES", "270"))
STARTED = time.monotonic()


def remaining_minutes() -> float:
    return max(0, FINISH_MINUTES - (time.monotonic() - STARTED) / 60)


def download_councils() -> None:
    links = ingest_links(SITE, skip_unchanged=True)
    ingest_files(SITE, links, max_minutes=remaining_minutes())
