"""内閣官房のデータパイプライン。

1. plans: 行政事業レビューが挙げる計画・通知等の PDF を取得し、ページごとの本文の Parquet にする
2. councils: 会議のページから資料の PDF の一覧・原本・文字起こしを取り込む
3. dbt: dbt ビルド
"""

import logging

from dbt.cli.main import dbtRunner

from pipelines import councils, plans, white_papers

# dbt を読み込むとルートロガーが先に設定されるので、force で上書きする
logging.basicConfig(level=logging.INFO, format="%(message)s", force=True)
logger = logging.getLogger("pipelines")


def dbt_build():
    dbt = dbtRunner()
    for command in (["deps"], ["build"], ["docs", "generate"]):
        if not dbt.invoke(command).success:
            raise SystemExit(f"dbt {' '.join(command)} failed")


def main():
    logger.info("1/3: plans (行政事業レビューが挙げる計画・通知等)")
    plans.download_plans()
    plans.build_plans_parquet()
    logger.info("white_papers (白書)")
    white_papers.download_white_papers()
    logger.info("2/3: councils (会議の資料)")
    councils.download_councils()
    logger.info("3/3: dbt build")
    dbt_build()


if __name__ == "__main__":
    main()
