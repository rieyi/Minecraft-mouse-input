"""Offline checks for one versioned Mouse Input package."""
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile

import build

VERSION = build.VERSION
FULL_AIR_LEFT = VERSION != "1.21.4"
EXPECTED_DATA_FORMAT = {
    "1.21.4": 61,
    "1.21.11": [94, 1],
    "26.3": [121, 0],
}[VERSION]
EXPECTED_RESOURCE_FORMAT = {
    "1.21.4": 46,
    "1.21.11": [75, 0],
    "26.3": [97, 1],
}[VERSION]


def validate_archive(path: Path):
    with ZipFile(path) as archive:
        names = archive.namelist()
        assert names and len(names) == len(set(names))
        assert archive.testzip() is None
        assert archive.read("LICENSE") == build.LICENSE.read_bytes()
        for name in names:
            assert not name.startswith("/") and ".." not in Path(name).parts
            if name.endswith(".json"):
                json.loads(archive.read(name))
        return {name: archive.read(name) for name in names}


def check_refs(files, allowed_namespaces):
    for name, data in files.items():
        if not name.endswith(".mcfunction"):
            continue
        for namespace, function in re.findall(r"function (?!#)([a-z0-9_]+):([a-z0-9_/]+)", data.decode()):
            if namespace not in allowed_namespaces:
                continue
            target = f"data/{namespace}/function/{function}.mcfunction"
            assert target in files, (name, target)


def read_pack_format(files):
    return json.loads(files["pack.mcmeta"])['pack']


def test_pack():
    build.main()
    report = json.loads((build.OUT / "report.json").read_text())
    archives = {key: validate_archive(build.OUT / value["file"]) for key, value in report.items()}
    for key, info in report.items():
        path = build.OUT / info["file"]
        assert sha256(path.read_bytes()).hexdigest() == info["sha256"]

    core = archives["core"]
    meta = read_pack_format(core)
    assert meta.get("pack_format", meta.get("min_format")) == EXPECTED_DATA_FORMAT
    assert b"minecraft:resin_clump" not in b"\n".join(core.values())
    assert b"minecraft:light" not in b"\n".join(core.values())
    assert b"minecraft:stick" not in b"\n".join(core.values())
    for event in ("left_press", "left_hold", "left_release", "right_press", "right_hold", "right_release", "tick"):
        tag = json.loads(core[f"data/mouseinput/tags/function/events/{event}.json"])
        assert tag == {"replace": False, "values": []}
    for hook in ("player_tick", "world_mark", "world_sweep", "left_start", "left_refresh", "left_release", "stop"):
        tag = json.loads(core[f"data/mouseinput/tags/function/adapter/{hook}.json"])
        assert tag == {"replace": False, "values": []}
    check_refs(core, {"mouseinput"})
    print(f"OK {VERSION} core contains timers and callbacks only")

    resin = archives["adapter_resin"]
    light = archives["adapter_light"]
    assert b"minecraft:resin_clump" in b"\n".join(resin.values())
    assert b"minecraft:light" not in b"\n".join(resin.values())
    assert b"minecraft:light" in b"\n".join(light.values())
    assert b"minecraft:resin_clump" not in b"\n".join(light.values())
    for adapter, namespace in ((resin, "mouseinput_resin"), (light, "mouseinput_light")):
        assert f"data/{namespace}/function/input/press.mcfunction" in adapter
        assert f"data/{namespace}/function/input/hold.mcfunction" in adapter
        assert f"data/{namespace}/advancement/right_use.json" in adapter
        assert f"data/{namespace}/item_modifier/hold.json" in adapter
        check_refs(adapter, {namespace})
        contents = b"\n".join(adapter.values())
        # Only the supplied Light sample gets a model. User items keep theirs.
        trigger = f"data/{namespace}/loot_table/trigger.json"
        overrides = {path for path, raw in adapter.items() if b"minecraft:item_model" in raw}
        assert overrides == ({trigger} if namespace == "mouseinput_light" else set())
        sample = json.loads(adapter[trigger])["pools"][0]["entries"][0]
        default_items = json.loads(adapter["data/mouseinput/tags/item/input_items.json"])["values"]
        assert sample["name"] in default_items and "minecraft:stick" in default_items
        if namespace == "mouseinput_light":
            assert sample["name"] == "minecraft:light"
            steps = sample["modifier"]["functions"] if VERSION == "26.3" else sample["functions"]
            assert steps[-1]["components"]["minecraft:item_model"] == "minecraft:stick"
        else:
            assert sample["name"] == "minecraft:stick"
        assert b"minecraft:custom_model_data" not in contents
        if VERSION == "1.21.4":
            assert b"minecraft:post_piercing_attack" not in contents
            assert b"minecraft:piercing_weapon" not in contents
            assert b"minecraft:use_effects" not in contents
            assert b"minecraft:attack_range" not in contents
            assert b"can_destroy_blocks_in_creative" not in contents
            assert b"minecraft:block_transformer" not in contents
            press = json.loads(adapter[f"data/{namespace}/enchantment/left_press.json"])
            assert "minecraft:hit_block" in press["effects"]
            assert "minecraft:post_piercing_attack" not in press["effects"]
            block = json.loads(adapter[f"data/{namespace}/advancement/right_block.json"])
            assert isinstance(block["criteria"]["use"]["conditions"]["location"], list)
        elif VERSION == "1.21.11":
            assert b"minecraft:post_piercing_attack" in contents
            assert b"minecraft:piercing_weapon" in contents
            assert b"minecraft:use_effects" in contents
            assert b"minecraft:attack_range" in contents
            assert b"minecraft:attack_animation" not in contents
            assert b"minecraft:interact_animation" not in contents
            assert b"minecraft:block_transformer" not in contents
            block = json.loads(adapter[f"data/{namespace}/advancement/right_block.json"])
            assert isinstance(block["criteria"]["use"]["conditions"]["location"], list)
        else:
            assert b"minecraft:post_piercing_attack" in contents
            assert b"minecraft:piercing_weapon" in contents
            assert b"minecraft:attack_animation" in contents
            assert b"minecraft:interact_animation" in contents
    print(f"OK {VERSION} Light gives a stick-model light; other item models stay untouched")

    resources = archives["resources_resin"]
    resource_meta = read_pack_format(resources)
    if VERSION == "1.21.4":
        assert resource_meta["pack_format"] == EXPECTED_RESOURCE_FORMAT
    else:
        assert resource_meta["min_format"] == resource_meta["max_format"] == EXPECTED_RESOURCE_FORMAT
    assert "assets/minecraft/blockstates/resin_clump.json" in resources
    assert "assets/mouseinput/models/block/blank.json" in resources
    assert b"mouseinput:block/blank" in resources["assets/mouseinput/models/block/blank.json"]
    assert resources["assets/mouseinput/textures/block/blank.png"][:8] == bytes.fromhex("89504E470D0A1A0A")
    print(f"OK {VERSION} resin resource pack is transparent and self-contained")

    light_resources = archives["resources_light"]
    line_shader = "assets/minecraft/shaders/core/rendertype_lines.vsh"
    assert set(light_resources) == {"LICENSE", "pack.mcmeta", line_shader}
    fmt = read_pack_format(light_resources)
    if VERSION == "1.21.4":
        assert fmt["pack_format"] == 46
    else:
        assert fmt["min_format"] == fmt["max_format"] == EXPECTED_RESOURCE_FORMAT
    shader = light_resources[line_shader].decode("utf-8")
    assert "isEyeCellEdge" in shader and "Color.a" in shader
    assert ("CameraOffset" in shader) == (VERSION != "1.21.4")
    assert ("gl_VertexIndex" in shader) == (VERSION == "26.3")
    assert shader.startswith("#version 150" if VERSION == "1.21.4" else "#version 330")
    print(f"OK {VERSION} light resource pack has the matching line vertex shader")

    example = archives["example"]
    for event in ("left_press", "left_hold", "left_release", "right_press", "right_hold", "right_release"):
        tag = json.loads(example[f"data/mouseinput/tags/function/events/{event}.json"])
        assert tag["values"] == [f"mouseinput_example:{event}"]
    print(f"OK {VERSION} example subscribes to the core callback tags")

    print(f"CAPABILITY {VERSION} full_air_left={FULL_AIR_LEFT}")


if __name__ == "__main__":
    test_pack()
