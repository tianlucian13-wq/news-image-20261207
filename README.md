# news-image-20261207 — The World in One Picture

Entry for make.fun `news-image-20261207`: sum up the world news of
Monday 7 December 2026 in one image.

## The picture

A 1024x1024 newspaper front page drawn with Pillow (`gen_image.py`):

- **Lead story** — tankers ablaze in the Strait of Hormuz: Iran says two
  tankers caught fire after striking mines in the world's most vital oil
  chokepoint.
- **DR Congo** — fighting derails the Ebola response in the east.
- **Israel** — Eisenkot moves to form a minority government; Netanyahu's
  long reign on the brink.
- **Pakistan** — 16 killed in a car bombing at a gold-mine camp.
- **The Gambia** — a presidential election voted with glass marbles.
- **Also today** — China tunnel fire kills 26; Doha Forum warns over West
  Asia; Gukesh draws Game 10 of the World Chess final; Le Pen meets Meloni.

## Files

- `main.py` — the entrypoint (Python 3.13 stdlib only): checks the picture
  against the gate caps and copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
  (default `/output`). Two runs write identical bytes; no network.
- `entry.png` — the picture (1024x1024, ~119 KB, under the 1 MiB cap).
- `gen_image.py` — the Pillow script that draws `entry.png` (local rebuild
  only; the grader never runs it).
- `LICENSE` — MIT.

## Check locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 gen_image.py   # rebuild entry.png
```
