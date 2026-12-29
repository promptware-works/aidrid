# Diagram generator

`svg3d.py` draws the 3D view of the two-layer model in [docs/concept/figures/](../../docs/concept/figures/). Python 3.11
or newer, standard library only. Run from the repository root:

```sh
python3 tools/diagrams/svg3d.py docs/concept/figures/vision-3d.svg
rsvg-convert -z 2 docs/concept/figures/vision-3d.svg -o docs/concept/figures/vision-3d.png
```
