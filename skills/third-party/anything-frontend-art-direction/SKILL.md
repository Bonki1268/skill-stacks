---
name: "anything-frontend-art-direction"
description: "Choose colors, typefaces, spacing and composition for a frontend from its subject and purpose; for implementation or review, find specs, product docs and HCI research matching the symptom."
---

<!-- Source: https://github.com/RNA4219/anything-frontend-art-direction (MIT, commit 046e42c). 參考資料未打包，連結皆指向 GitHub 原檔，需要時以 WebFetch 讀取（或 clone 該 repo 後讀本地檔案）。 -->

> 本スキルの参考資料（references/・data/・templates/・checklists/）は同梱していない。必要な資料は下記の GitHub リンクを開いて読むか、`git clone https://github.com/RNA4219/anything-frontend-art-direction` して手元のファイルを読む。書体事例の SQLite を検索するときは clone して使う。

# フロントエンドのデザイン・実装・レビュー

機能・情報の優先順位・操作フローも決める依頼では、[Product Design の手順](https://github.com/RNA4219/anything-frontend-product-design/blob/main/SKILL.md)を併用する。手元に両方のスキルがあれば、それぞれのルートの `SKILL.md` を使う。利用課題・受入条件と、目立たせたい情報・主要操作・状態・表示幅を受け取り、下の手順で意匠を決める。

採用した案は、同じ利用課題ID・受入条件IDに、表現を選んだ理由、適用する部品や状態、狭い画面での配置を添えて返す。既存の意匠案から始める場合も、その案を引き継いで Product Design で必要な操作を詰め、実装後に同じ課題で確かめる。意匠だけの依頼では対象画面の情報と操作を使って進める。[予約変更を例にした受け渡し](https://github.com/RNA4219/anything-frontend-product-design/blob/main/references/handoff.md#art-direction)

新しく画面の意匠を決めるときは、まず題材の主役・利用者の動作・判断を決め、**近い役割と判断を扱う見本**を自分で探す。情報や操作の組み方の根拠と、文字・地・線などの表現を選んだ理由の根拠を区別する。同じ資料で両方を確かめられるなら兼用してよい。制作側の原文に加え、実物か同じ版の画面・制作図を少なくとも一つ実際に開き、主役・必要情報・操作の関係と、今回に使える条件を短く記録する。図が取得できなければ見たことにせず、別の一次資料や実物を探す。見つからなければ未確認として明示し、見本の実見が完了したとは扱わない。詳しくは[見本と制作理由を自分で探す手順](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-direction.md)。既存画面の小修正や不具合調査では、対象と症状に必要な範囲で調べる。

書体の選定が画面の判断に関わる場合は、用途に合う実名候補を調べ、必要なら同じ設計意図の二書体を実内容・同条件で比べる。[書体事例データ](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/data/typography/README.md)から作品と原典を探せる。版・用途・確認方法・限界を読み、CSS指定と実描画、描き文字と書体を分ける。指定名だけでなく実際に描画された書体と代替時の表示も確認する。手順は[和文と欧文を合わせる](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-craft.md#和文と欧文を合わせる)。

細部を選ぶときは、題材が求める感情や佇まいも判断に含める。小さな仕草や手触りから先に作り、それが生きる場面を後から考えてもよい。操作と可読性を保ったまま細部だけを外し、失われる印象を実画面で比べる。題材に合えば機能差がなくても残してよい。[細部の試し方](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-craft.md#細部に題材を宿す)。

案を提出する前に、[意匠の採用条件](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-direction.md#visual-acceptance)を実際の画面に当てる。まず決めたい差が色だけか、文字の骨格や強弱を含む表現かを定める。全体の美的方向が未定なら、同じ目的・内容の実画面二案で文字・地・線・画像と操作の関係を変え、それぞれで実情報の何が読め、題材に根差す形がどこに現れたかを示す。色や下線だけを変えた局所比較で方向の比較を代用しない。小修正は対象部分の比較でよい。広幅・狭幅の初期表示では、依頼の問いに対する具体的な答えが見つかるかを確かめ、全操作を一律に詰め込まない。好みが分かれるままなら、その箇所を明記する。

相談に近い行を下の表から選ぶ。分野別資料の各 ID には確認事項と公開出典がある。仕様の要件を答えるときはリンク先で対象と例外を読み、製品固有の挙動は製品名と API 名を添える。研究の数値を使うときは参加者や比較条件も確かめる。

| 相談内容 | 分野別資料 |
| --- | --- |
| 新しい画面の見た目を決めたい、配置はよいが文字・枠・地色・線が毎回似ている | [題材から画面を設計する](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-direction.md) |
| 写真・情報・操作の並べ方や広幅から狭幅の構成を決める | [内容から画面の構成を決める](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-composition.md) |
| 字形・色・素材の細部を題材に合わせて検討する | [文字と色の表現](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/visual-craft.md) |
| 横幅を変えると崩れる、フレームの途中で更新されない | [ブラウザーの描画とレイアウト](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/a-rendering.md) |
| 文字が薄い、配色が合わない、画像のサイズを選べない | [配色・文字・画像](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/b-visual.md) |
| 初めての利用者が迷う、評価者の意見が割れる | [使いやすさの評価](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/c-usability.md) |
| ドラッグが途切れる、操作直後の表示が戻ってしまう | [入力と操作への応答](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/d-interaction.md) |
| フォーカスが迷子になる、読み上げで操作できない | [アクセシビリティ](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/e-accessibility.md) |
| 初期表示が遅い、大きなリストが重い、SSR 配信が止まる | [性能と配信](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/f-performance.md) |
| フォームの検証や Enter 送信が働かない、履歴が合わない | [状態・フォーム・ナビゲーション](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/g-state-forms.md) |
| アニメーションが中断される、SVG や Canvas の表示が違う | [グラフィックスとアニメーション](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/h-graphics.md) |
| テーマや独自入力部品をライブラリに組み込む | [コンポーネント基盤](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/i-components.md) |
| 会話内の部品にデータが届かない、ホストで権限が異なる | [会話型アプリの UI](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/j-apps.md) |
| アイコン、操作時間、ジェスチャ、AI による評価の根拠を探す | [HCI 研究](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/k-studies.md) |
| 静的生成・サーバー描画・部分的なハイドレーションを選ぶ | [アーキテクチャとハイドレーション](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/references/l-architecture.md) |

## レビューでの使い方

1. 問題の再現条件を決める。たとえば「登録できない」なら、空欄時・入力後・スクリプトから送信したときのどれかを特定する。
2. 調査 ID と出典を開く。ブラウザーの規範手順を説明する資料、特定製品のガイド、論文の実験結果では、答えられる問いが違う。
3. [実装例](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/templates/README.md)または対象画面で操作を試す。該当する確認表を使い、観察できた結果と根拠を記録する。

[アクセシビリティ](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/checklists/accessibility.md)・[フォーム](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/checklists/forms.md)・[モーション](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/checklists/motion.md)・[性能](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/checklists/performance.md)・[公開出典の一覧](https://github.com/RNA4219/anything-frontend-art-direction/blob/main/sources.md)