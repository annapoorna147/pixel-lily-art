# pixel-lily-art

A 3D lily bouquet built step by step, from a single petal to a full bouquet.

## What's in here

| Folder | What |
|--------|------|
| `python/` | matplotlib 3D version, one file per step in `python/steps/` |
| `web/` | single-file browser version, open `index.html` |
| `docs/` | notes on the petal maths |

## Run the Python version

    pip3 install -r requirements.txt
    python3 python/steps/step3_lily.py

## Steps

1. Single petal
2. Six petals make one lily
3. Stamens and pistil
4. Stem and leaves (next)
5. Three lilies tied into a bouquet
6. Colours, lighting and rotating animation

## Preview

![bouquet](docs/bouquet.gif)

See [docs/petal-maths.md](docs/petal-maths.md) for the full maths.

**Point-cloud version:** https://web-three-theta-88.vercel.app/lilies.html
