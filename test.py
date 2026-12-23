"""Run the offline test suite for every versioned Mouse Input package."""
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
VERSIONS = ("1.21.4", "1.21.11", "26.3")
ITEM_TAG = "#mouseinput:input_items"


def check_item_profiles(folder, adapter):
    version = folder.name
    namespace = f"mouseinput_{adapter.lower()}"
    data = f"data/{namespace}"
    modern_loot = version == "26.3"
    loot_type = "type" if modern_loot else "function"

    with ZipFile(folder / "dist" / f"MouseInput-Adapter-{adapter}-{version}.zip") as archive:
        tag = json.loads(archive.read("data/mouseinput/tags/item/input_items.json"))
        light = adapter == "Light"
        carriers = ["minecraft:stick", "minecraft:light"] if light else ["minecraft:stick"]
        assert tag == {"replace": False, "values": carriers}
        give = archive.read(f"{data}/function/give.mcfunction").decode().strip()
        assert give == f"loot give @s loot {namespace}:trigger"

        loot = json.loads(archive.read(f"{data}/loot_table/trigger.json"))
        [pool] = loot["pools"]
        [entry] = pool["entries"]
        assert pool["rolls"] == 1 and entry["type"] == "minecraft:item"
        assert entry["name"] == ("minecraft:light" if light else "minecraft:stick")
        if light:
            if modern_loot:
                assert "functions" not in entry and entry["modifier"]["type"] == "minecraft:sequence"
                arm, appearance = entry["modifier"]["functions"]
                assert arm == {"type": "minecraft:sequence", "functions": f"{namespace}:arm"}
            else:
                arm, appearance = entry["functions"]
                assert arm == {"function": "minecraft:reference", "name": f"{namespace}:arm"}
            assert appearance[loot_type] == "minecraft:set_components"
            skin = appearance["components"]
            assert set(skin) == {"minecraft:item_model", "minecraft:item_name"}
            assert skin["minecraft:item_model"] == "minecraft:stick"
            label = skin["minecraft:item_name"]
            if version == "1.21.4":
                label = json.loads(label)
            assert label["translate"] == "item.minecraft.stick" and "Light" in label["extra"][0]
        elif modern_loot:
            assert entry["modifier"] == f"{namespace}:arm" and "functions" not in entry
        else:
            assert entry["functions"] == [{"function": "minecraft:reference", "name": f"{namespace}:arm"}]

        for modifier in ("arm", "arm_right", "hold", "release"):
            body = json.loads(archive.read(f"{data}/item_modifier/{modifier}.json"))
            functions = body["functions"] if modern_loot else body
            assert all(function[loot_type] != "minecraft:set_item" for function in functions)
            components = functions[0]["components"]
            assert "minecraft:custom_data" not in components
            assert "minecraft:enchantments" not in components
            assert "minecraft:item_model" not in components and "minecraft:item_name" not in components
            if modifier == "arm":
                assert "minecraft:consumable" in components
                release = functions[1]
                if modern_loot:
                    assert release["functions"] == f"{namespace}:release"
                else:
                    assert release["name"] == f"{namespace}:release"
                continue

            mode = {"arm_right": "right", "hold": "hold", "release": "idle"}[modifier]
            assert functions[1][loot_type] == "minecraft:set_custom_data"
            assert functions[1]["tag"]["mi_mode"] == mode
            if modifier == "arm_right":
                assert "minecraft:consumable" in components and len(functions) == 2
                assert "minecraft:can_break" not in components and "minecraft:piercing_weapon" not in components
            else:
                assert functions[2][loot_type] == "minecraft:set_enchantments"
                assert functions[2]["enchantments"] == {
                    f"{namespace}:left_press": int(mode == "idle"),
                    f"{namespace}:left_hold": int(mode == "hold"),
                }
                if version == "1.21.4":
                    assert components["minecraft:can_break"]["predicates"][0]["blocks"] == f"#{namespace}:holdable"

        for resource in ("advancement/right_use", "advancement/right_block",
                         "enchantment/left_press", "enchantment/left_hold"):
            assert ITEM_TAG.encode() in archive.read(f"{data}/{resource}.json")

        pulse = archive.read(f"{data}/function/left_refresh.mcfunction").decode()
        assert f'{loot_type}:"minecraft:set_custom_data"' in pulse
        release = archive.read(f"{data}/function/left_release.mcfunction").decode()
        assert "eye/" not in release
        keep = archive.read(f"{data}/function/eye/keep.mcfunction").decode()
        sweep = archive.read(f"{data}/function/world_sweep.mcfunction").decode()
        kind = adapter.lower()
        assert f"remove mi.{kind}.old" in keep and f"tag=mi.{kind}.old" in sweep
        if adapter == "Light":
            clear = archive.read(f"{data}/function/eye/clear.mcfunction").decode()
            assert "minecraft:light[level=0,waterlogged=false]" in clear
    print(f"OK {version} {adapter}: carrier, item modes, loot references and shared sensor cleanup", flush=True)


def main():
    for version in VERSIONS:
        folder = ROOT / "versions" / version
        subprocess.run([sys.executable, "test.py"], cwd=folder, check=True)
        for adapter in ("Light", "Resin"):
            check_item_profiles(folder, adapter)


if __name__ == "__main__":
    main()
