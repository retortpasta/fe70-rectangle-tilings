# Signed rectangle tilings by the decaomino fe70

**Yusuke Saito** · 11 December 2026 · AI-assisted with OpenAI Codex · Unrefereed

[Paper (PDF)](paper/main.pdf) · [Proof and sources](research.md) · [LaTeX](paper/main.tex) · [Verification runs](https://github.com/retortpasta/fe70-rectangle-tilings/actions) · [Research index](https://github.com/retortpasta/integer-sequence-proofs/blob/main/SEVEN.md)

## 10マスのタイルで長方形を埋める

符号付き個数を許す敷き詰めを全サイズで分類しました。通常のタイルでは第一象限の構成と、2種類のペアのみを使った有限長方形の不可能性を示しました。

![Illustration](figure.png)

## Reproduction

Run from the repository root with Python 3.11 or later. The full computations and compiler requirements are described in [the research note](research.md).

```sh
python3 -I -B verify.py
```

Rebuild the paper from the repository root with XeLaTeX and the Latin Modern fonts.

```sh
xelatex -output-directory=paper paper/main.tex
xelatex -output-directory=paper paper/main.tex
```
