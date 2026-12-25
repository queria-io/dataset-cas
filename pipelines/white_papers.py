"""白書の掲載ページから、年版ごとの PDF の一覧・原本・文字起こしを取り込む。

取り込みは shared/white_papers.py。

出力: cas._source.white_paper_links（1 行 = 掲載ページの PDF へのリンク）、
      cas._source.white_paper_files（1 行 = 取得した PDF。ページごとの文字起こしを持つ）
"""

import os

from shared.white_papers import WhitePaper, ingest_white_papers

PAPERS = [
    WhitePaper("水循環白書", "https://www.cas.go.jp/jp/seisaku/mizu_junkan/materials/materials/white_paper.html"),
]
# これを超えたら次の PDF に進まず、残りを次の回に回す
MAX_MINUTES = int(os.environ.get("WHITE_PAPERS_MAX_MINUTES", "60"))


def download_white_papers() -> None:
    ingest_white_papers("cas", PAPERS, user_agent="queria-dataset-cas (+https://queria.io/)", max_minutes=MAX_MINUTES)
