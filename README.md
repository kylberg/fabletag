# fabletag

Initial draft of repo using github copilot. 

More to come... 

Deterministic, memorable petnames paired with matching, cute fictional SVG avatars. Zero dependencies, Python 3.10+.

<img src="examples/cozy-honey-blob.svg" width="128" alt="cozy-honey-blob" title="cozy-honey-blob">
<img src="examples/cozy-peach-mushroom-dark.svg" width="128" alt="cozy-peach-mushroom-dark" title="cozy-peach-mushroom-dark">
<img src="examples/cozy-peach-sprout-dark.svg" width="128" alt="cozy-peach-sprout-dark" title="cozy-peach-sprout-dark">
<img src="examples/curious-berry-ghost.svg" width="128" alt="curious-berry-ghost" title="curious-berry-ghost">
<img src="examples/grumpy-coral-cloud.svg" width="128" alt="grumpy-coral-cloud" title="grumpy-coral-cloud">
<img src="examples/grumpy-moss-sprout.svg" width="128" alt="grumpy-moss-sprout" title="grumpy-moss-sprout">
<img src="examples/sleepy-peach-jelly.svg" width="128" alt="sleepy-peach-jelly" title="sleepy-peach-jelly">
<img src="examples/wizard-mint-cloud.svg" width="128" alt="wizard-mint-cloud" title="wizard-mint-cloud">

Unlike hash-based avatar generators, the avatar is *derived from the name*:

| Word | Controls | Example |
| --- | --- | --- |
| adjective | expression and accessory | `sleepy` → closed eyes + nightcap, `royal` → crown, `cosmic` → star eyes + sparkles |
| color | palette (light and dark variants) | `moss`, `peach`, `berry`, `sky`, `honey`, `lilac`, `mint`, `coral` |
| noun | creature body | `blob`, `sprout`, `cloud`, `ghost`, `jelly`, `mushroom` |

## Install

```sh
pip install fabletag
```

## Python

```python
from fabletag import generate

tag = generate("my-app", theme="dark")   # same seed -> same name and SVG
tag.name          # e.g. "sleepy-moss-sprout"
tag.to_svg()      # raw SVG string
tag.to_data_uri() # data:image/svg+xml;base64,... for <img src="...">
tag.save("avatar.svg")
```

`generate(seed=None, theme="auto", words=3)`

- `seed`: `str`, `int` or `None` (random).
- `theme`: `light` (light background, dark outlines), `dark` (dark background, pastel fills and outlines), or `auto`
  (embeds a `prefers-color-scheme` media query so the SVG adapts by itself in browsers).
- `words`: `1` = noun, `2` = adjective-noun, `3` = adjective-color-noun. The palette is always seed-derived.

## CLI

```sh
fabletag --seed my-app --theme dark -o avatar.svg
fabletag --seed my-app --name        # print only the name
fabletag --seed my-app --data-uri    # print a data: URI
fabletag                             # random SVG to stdout
```

## SVG structure

A `viewBox="0 0 128 128"` with layered groups: `bg` → `body` → `face` → `accessory` (optional), marked with `data-layer`.
Colors are applied through scoped CSS classes, so several avatars can be inlined on one page.

## Extending

Everything is plain data in `src/fabletag/`:

- `bodies.py`: add a noun (body markup, face anchor, accessory anchor)
- `faces.py`: add an expression, drawn around the origin
- `accessories.py`: add a hat or sparkle
- `adjectives.py`: map an adjective to a face and accessory
- `palettes.py`: add a color with `light` and `dark` variants

## Development

```sh
pip install -e ".[test]"
pytest
```

## License

MIT
