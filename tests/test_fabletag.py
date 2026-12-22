import base64
import re
import xml.etree.ElementTree as ET

import pytest

from fabletag import generate
from fabletag.adjectives import ADJECTIVES
from fabletag.bodies import BODIES
from fabletag.cli import main
from fabletag.palettes import PALETTES


def test_catalog_sizes():
    assert len(BODIES) >= 6 and len(ADJECTIVES) >= 6 and len(PALETTES) >= 6
    assert all({"light", "dark"} <= set(p) for p in PALETTES.values())


@pytest.mark.parametrize("seed", ["my-app", 42, "", "ünï"])
def test_deterministic(seed):
    a, b = generate(seed), generate(seed)
    assert a == b and a.svg == b.svg


def test_random_seed_none_is_valid():
    assert generate(None).name


def test_name_words_and_semantics():
    for i in range(200):
        adj, color, noun = generate(i).name.split("-")
        assert adj in ADJECTIVES and color in PALETTES and noun in BODIES
        assert generate(i, words=2).name == f"{adj}-{noun}"
        assert generate(i, words=1).name == noun
    assert len(set(generate(i).name for i in range(200))) > 50


def test_adjective_controls_accessory():
    seen = {}
    for i in range(300):
        t = generate(i)
        seen[t.name.split("-")[0]] = 'data-layer="accessory"' in t.svg
    assert seen["royal"] and seen["cosmic"] and not seen["happy"]


@pytest.mark.parametrize("theme", ["light", "dark", "auto"])
def test_valid_svg(theme):
    for i in range(60):
        root = ET.fromstring(generate(i, theme=theme).svg)
        assert root.tag == "{http://www.w3.org/2000/svg}svg"
        assert root.get("viewBox") == "0 0 128 128"
        layers = [g.get("data-layer") for g in root.iter("{http://www.w3.org/2000/svg}g") if g.get("data-layer")]
        assert layers[:3] == ["bg", "body", "face"]


def test_themes():
    light, dark, auto = (generate("x", theme=t).svg for t in ("light", "dark", "auto"))
    assert "prefers-color-scheme" not in light and "prefers-color-scheme" not in dark
    assert "prefers-color-scheme: dark" in auto
    assert light != dark
    assert generate("x", theme="light").svg == light


def test_invalid_args():
    with pytest.raises(ValueError):
        generate("x", theme="neon")
    with pytest.raises(ValueError):
        generate("x", words=4)


def test_data_uri_roundtrip():
    tag = generate("uri")
    uri = tag.to_data_uri()
    prefix = "data:image/svg+xml;base64,"
    assert uri.startswith(prefix)
    assert base64.b64decode(uri[len(prefix):]).decode() == tag.to_svg()


def test_save(tmp_path):
    tag = generate("save")
    out = tag.save(tmp_path / "a.svg")
    assert out == tmp_path / "a.svg" and out.read_text(encoding="utf-8") == tag.svg


def test_unique_ids_for_inline_use():
    ids = {re.search(r'<svg[^>]* id="([^"]+)"', generate(i).svg).group(1) for i in range(20)}
    assert len(ids) > 10


def test_cli(tmp_path, capsys):
    out = tmp_path / "avatar.svg"
    assert main(["--seed", "my-app", "--theme", "dark", "-o", str(out)]) == 0
    assert out.read_text(encoding="utf-8") == generate("my-app", theme="dark").svg
    assert main(["--seed", "my-app", "--name"]) == 0
    assert capsys.readouterr().out.strip().endswith(generate("my-app").name)
