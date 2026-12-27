# 内閣官房

内閣官房のウェブサイト（www.cas.go.jp）が公開する資料を収録した Queria のデータセット（`queria/cas`）です。

## 白書（white_papers）

2021 年（令和3年版）からの水循環白書の PDF を収録しています。

| テーブル | 内容 |
| --- | --- |
| `white_papers.documents` | 1 行が 1 つの PDF の URL。白書の名前・年版・題名・原本 |
| `white_papers.pages` | 1 行が 1 ページの文字起こし |

- PDF の原本をアセットとして保存しています（`asset_sha256`）。図表には内閣官房以外の著作物が含まれることがあります
- 文字の入っていないページは、国立国会図書館の [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite)（CC BY 4.0）で読んでいます（`transcription` が `ocr`）
- 府省のサイトに PDF が載っている年版だけを収録しています。国立国会図書館のアーカイブに移った年版は含みません
- 取り込みは dataset-shared の `white_papers.py` で行います。1 秒に 1 回の頻度で、新しい年版から取得します

## 計画・通知等（plans）


[行政事業レビュー見える化サイト](https://rssystem.go.jp)のレビューシート（政策・施策、法令等、2024 年度から）が「関係する計画・通知等」に挙げる URL のうち、内閣官房のサイト（www.cas.go.jp）の PDF を取得し、ページごとの本文にしています。首相官邸のサイトの会議のページ（www.kantei.go.jp/jp/singi/）は内閣官房のサイト（www.cas.go.jp/jp/seisakukaigi/）に移転したので、シートの URL が官邸のものも移転先から取得します（`plans.documents` の `fetched_url`）。

| テーブル | 内容 |
| --- | --- |
| `plans.documents` | 1 行が 1 つの計画・通知等の PDF の URL。名前・sha256・ページ数・取得日時 |
| `plans.pages` | 1 行が 1 ページ。PDF から取り出して NFKC で正規化した本文 |

- 文字コードの対応表が無いフォントの文字は、Adobe-Japan1 の CID とみなして文字に戻しています（`cid_repaired_chars`）
- ほかのサイトの文書と HTML のページは入っていません。シートの URL のうち、取得できなかったもの（リンク切れなど）と開けない PDF も入っていません
- 全文検索の索引は持っていません。`plans.pages` の `text` を検索してください
- 取得と Parquet 化は dataset-shared の `review_plans.py` で行います。PDF は 1 秒に 1 回の頻度で取得します

## 会議の資料（councils）

「[本部・会議等](https://www.cas.go.jp/jp/seisakukaigi/index.html)」の一覧にある会議のうち、内閣官房のサイトにあるものの資料（PDF）を収録しています。

| テーブル | 内容 |
| --- | --- |
| `councils.materials` | 1 行が 1 つの PDF の URL。会議・回・開催日・題名・作成者の区分 |
| `councils.pages` | 1 行が 1 ページ。府省が作った資料の文字起こし |

- 府省が作った資料は、PDF の原本をアセットとして保存しています（`councils.materials` の `asset_sha256`）。企業・団体・有識者が出した資料と、作成者が分からない資料は、題名とリンクだけを持ちます
- 文字の入っていないページは、国立国会図書館の [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite)（CC BY 4.0）で読んでいます（`councils.pages` の `transcription` が `ocr`）
- 取り込みは dataset-shared の `council_materials.py` で行います。1 秒に 1 回の頻度で、新しい開催日の資料から取得します

「人口減少」を含むページを新しい順に並べる:

```sql
SELECT m.council, m.meeting_date, m.title, p.page, m.url || '#page=' || p.page AS page_url
FROM cas.councils.pages AS p
JOIN cas.councils.materials AS m USING (sha256)
WHERE p.text LIKE '%人口減少%'
ORDER BY m.meeting_date DESC NULLS LAST
LIMIT 20;
```

## 出典と利用条件

- 行政事業レビュー見える化サイト（https://rssystem.go.jp）のレビューシートの URL を使っています
- 各資料は内閣官房のウェブサイト（https://www.cas.go.jp/）のコンテンツで、ウェブサイトの利用規約（政府標準利用規約）に従います。使うときは出典と加工したことを書いてください
- 図表には内閣官房以外の著作物が含まれることがあります。計画・通知等は本文の文字だけを持ち、PDF の原本は保存していません

## ビルド

```bash
git clone https://github.com/queria-io/dataset-shared.git shared  # 初回のみ。更新は git -C shared pull
uv sync
bash scripts/build.sh
```

## ライセンス

このリポジトリのコードのライセンスは [MIT](LICENSE.md) です。データには適用されません。データの利用条件は、出典の説明を確認してください。
