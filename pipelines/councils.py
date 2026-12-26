"""内閣官房のサイトの会議のページから、資料の PDF の一覧・原本・文字起こしを取り込む。

取り込みは shared/council_materials.py。内閣官房のサイトの外にある会議（内閣府・デジタル庁など）は対象にしない。

出力: cas._source.council_links（1 行 = 会議のページの PDF へのリンク）、
      cas._source.council_files（1 行 = 取得した PDF。ページごとの文字起こしを持つ）

出典: 内閣官房ウェブサイト https://www.cas.go.jp/jp/seisakukaigi/index.html
"""

import os

from shared.council_materials import Site, ingest_files, ingest_links

SITE = Site(
    catalog="cas",
    index_url="https://www.cas.go.jp/jp/seisakukaigi/index.html",
    is_council=lambda url: url.startswith(
        ("https://www.cas.go.jp/jp/seisaku/", "https://www.cas.go.jp/jp/seisakukaigi/")
    ),
    user_agent="queria-dataset-cas (+https://queria.io/)",
)
# Sync の timeout_minutes (350) から、一覧の取得と dbt build・fdl commit・push の時間を引いた残り
MAX_MINUTES = int(os.environ.get("CAS_COUNCILS_MAX_MINUTES", "200"))


def download_councils() -> None:
    ingest_files(SITE, ingest_links(SITE, skip_unchanged=True), max_minutes=MAX_MINUTES)
