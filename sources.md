# 望月新一の日本語資料と本稿のモデル

望月新一の説明については、本人が日本語で執筆した[『宇宙際タイヒミューラー理論への誘（いざな）い《レクチャーノート版》』](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%28lecture%20note%20ban%29.pdf)（2015年4月、京都大学数理解析研究所）を参照した。以下は該当箇所の要約と、本稿で導入する仮定の区別である。記号 $z$ は講義録の二重下線付きの $q$ を表す。

| 頁 | 講義録での説明 | このリポジトリでの扱い |
| --- | --- | --- |
| [4–5](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%28lecture%20note%20ban%29.pdf#page=4) | 悪い還元をもつ有限素点で $z^{2\ell}=q$ と置き、テータ関数に由来する $z^{j^2}$ を考える。5頁の仮想的な数体の自己同型は存在しない。 | 正の添字 $1\le j\le h=(\ell-1)/2$ を使う。ここでの算術平均は4頁の次数計算とは規格化が異なる。 |
| [6–7](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%28lecture%20note%20ban%29.pdf#page=6) | 6頁では歪みの目安を $j(\log\mathrm{-diff}_F+\log\mathrm{-cond}_E)$ としている。7頁では左右で異なる量の間の等式と、一つの量についての誤差付き不等式を区別する。 | 等式の書き換えだけで高さの上界を得たとは考えない。 |
| [9](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%28lecture%20note%20ban%29.pdf#page=9) | 値群の変形と単数群の保存を区別する。Witt 環との類似では、縦の log-link を正標数の Frobenius 射と、横の Θ-link を隣接する $p$ 進次数の間の対応と対比する。 | 本稿の $F_{j^2}$ はべきの計算に用いる補助演算である。この類似だけから両リンクのどちらかが Witt 環の Frobenius に等しいとはいえない。 |
| [11–12](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%28lecture%20note%20ban%29.pdf#page=11) | 単数群の対応と、平方べきの組が生成するモノイドから一つの元が生成するモノイドへの対応を示す。両側の環構造、ガロア作用、積公式にも言及する。 | 共通の単数群を選んだ局所モデルで、まず逆方向の写像を構成し、その像の上で元の向きに戻す。 |
| [16–17](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%28lecture%20note%20ban%29.pdf#page=16) | 遠アーベル幾何による記述、Kummer 理論、log-shell、体積の評価が果たす役割を説明する。 | 本稿の直積格子は試験用のモデルであり、この再構成や体積計算を実現したものではない。 |

## 読み方

講義録の動機付けに沿って、二つの高さの関係 $N H_L=H_R$ を仮定する。ここから単一の高さの不等式を得るには、例えば $H_R\le H_L+C$ を別途示す必要がある。そうすれば $N>1$ のとき $H_L\le C/(N-1)$ となる。$C$ に $(N-1)H_L$ をそのまま含めると、この議論から新たな上界は得られない。

以下の各ノートにおける射影子、単数を保つ持ち上げ、直積格子の包、せん断写像、付値の障害は、本稿で定義または検討する数学的対象である。これらを望月の主張として引用していない。とりわけ、この日本語講義録を IUT III 系 3.12 の逐語的な日本語版として扱っていない。

## Scope of the sources

The linked pages are Japanese prose by the author. No English version of his statements is used as evidence. The exact Japanese text of IUT III, Corollary 3.12 was not verified. We use its number to identify the intended research problem only. We did not establish a German primary source for the technical objection, so the argument below is independent of that objection. All local claims are proved with their own hypotheses. References on Witt arithmetic concern that subject only.
