
## 3. Stamens and pistil

Each stamen is a curve with `t` from 0 to 1:

    r = reach * t^1.5                  # drifts outward, slowly at first
    z = height * t - 0.15 * t^2        # rises, easing off at the top

A dark dot at the end is the anther. The pistil is one taller, thicker
curve in the middle.

## 4. Leaves

A leaf is a petal-shaped surface with a different `z`:

    z = 1.2 * u - 0.9 * u^2            # rises, peaks, then droops

The `u` term pushes the leaf up and the `-u^2` term pulls it back down,
so it arches over like a real lily leaf.

## 5. The bouquet

Each lily is built upright at the origin. To place it:

1. Find the direction from the tie point to the flower.
2. Rotate the lily so its up direction points along that line
   (Python: `rotation_to()`, three.js: `setFromUnitVectors()`).
3. Scale it down and move it to its position.

All stems end at the same tie point, so the flowers lean outward like a
real bouquet.

## 6. Colour

Each point on a petal is coloured by its distance from the centre,
blending from a pale base to a deeper pink tip.

## Try changing

| Change | Effect |
|--------|--------|
| petal tilt 30 -> 60 | closed bud |
| petal tilt 30 -> 15 | wide open flower |
| `0.8 * u^2` -> `1.5 * u^2` | strongly curled tips |
| `flowers` list | move or add lilies |
