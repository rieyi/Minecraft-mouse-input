<div align="center">
  <img src="docs/assets/mouse-input.png" width="640" alt="Mouse Input">
  <p><strong>Press, hold and release either mouse button in vanilla Minecraft Java Edition</strong></p>
  <p>
    <a href="README.zh-CN.md"><strong>简体中文</strong></a>　·　<a href="#downloads">Downloads</a>　·　<a href="#quick-start">Quick start</a>　·　<a href="#use-your-own-items">Custom items</a>　·　<a href="#callbacks">Callbacks</a>　·　<a href="docs/how-it-works.md">How it works</a>
  </p>
  <p>
    <img alt="Minecraft Java Edition" src="https://img.shields.io/badge/Minecraft-Java%20Edition-316A51?style=flat-square">
    <img alt="Java versions 1.21.4, 1.21.11 and 26.3" src="https://img.shields.io/badge/Versions-1.21.4%20%7C%201.21.11%20%7C%2026.3-375D86?style=flat-square">
  </p>
</div>

Hold left click to charge a spell. Release to cast it. Right-click the same wand to switch spells. **Mouse Input** calls your functions at each step and tracks each player separately. Players can join with a vanilla client.

> [!TIP]
> **Try it in a minute.** Download **Core**, **Light** and **Example** from the same row. Put the three ZIPs in your world's `datapacks/` folder, run `/reload`, then `/function mouseinput_light:give`. The **Stick · Light** is ready to use. On 1.21.4, aim at short grass to start a left hold.

## Downloads

Pick your Java version. Each world needs **Core** and **one** of the two adapters. **Example** adds sounds, particles and action bar messages so you can see when events fire. Files labeled **Resources** go on the client.

| Java Edition | Required | Light | Resin | Demo |
| :--- | :---: | :---: | :---: | :---: |
| [26.3](versions/26.3/) | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Core-26.3.zip) | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Adapter-Light-26.3.zip) · [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Resources-Light-26.3.zip) | [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Adapter-Resin-26.3.zip) · [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Resources-Resin-26.3.zip) | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Example-26.3.zip) |
| [1.21.11](versions/1.21.11/) | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Core-1.21.11.zip) | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Adapter-Light-1.21.11.zip) · [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Resources-Light-1.21.11.zip) | [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Adapter-Resin-1.21.11.zip) · [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Resources-Resin-1.21.11.zip) | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Example-1.21.11.zip) |
| [1.21.4](versions/1.21.4/) | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Core-1.21.4.zip) | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Adapter-Light-1.21.4.zip) · [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Resources-Light-1.21.4.zip) | [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Adapter-Resin-1.21.4.zip) · [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Resources-Resin-1.21.4.zip) | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Example-1.21.4.zip) |

### Which adapter fits your map?

| What you want to build | Choose | Client resources |
| :--- | :--- | :--- |
| A new wand, scanner or tool that can use a custom model | **Light** | Optional **Light Resources** hides the outline around the camera. |
| A paper clue or an existing item that must keep its item ID for left holds | **Resin** | Enable **Resin Resources** to hide the resin clump. |
| A right-click menu, dialogue prompt or pass | **Light**, or the adapter you already use | None for right-click-only items. |

Both sample items look like sticks. The difference matters when you hold left click. The adapter places a temporary block in an empty space near your eyes and listens for repeated mining attempts. Your item has to be able to target that block.

- **Light** places a level-zero light block. A normal stick targets whatever is behind it. The Light sample uses `minecraft:light` with the `minecraft:stick` model, so it can target the block.
- **Resin** places a resin clump. A regular stick, paper or blaze rod can target it. The sample uses `minecraft:stick`.
- **Right-click-only** items skip the temporary block entirely. Use `arm_right` on a fresh item with your chosen adapter.

## Quick start

1. Leave the ZIPs intact. Put **Core**, your **adapter** and, for this walkthrough, **Example** in `<world>/datapacks/`. In singleplayer, select the world and choose **Edit → Open World Folder**.
2. Put any **Resources** ZIPs in the client's `resourcepacks/` folder. Enable them in **Options → Resource Packs**.
3. With command permission, run `/reload`. Use the **first row** below to get a sample. Hold it in your main hand in Adventure mode.

| What you want to do | Light | Resin |
| :--- | :--- | :--- |
| Get a ready-to-use sample | `/function mouseinput_light:give` | `/function mouseinput_resin:give` |
| Enable both buttons on one item | `/function mouseinput_light:arm` | `/function mouseinput_resin:arm` |
| Enable only right click on a fresh item | `/function mouseinput_light:arm_right` | `/function mouseinput_resin:arm_right` |

**Hold left click.** On 26.3 you can start in midair. On 1.21.11, start in midair with a full hunger bar. On 1.21.4, aim at short grass first. A note plays and the action bar reads **Left pressed**. The example emits particles as you hold. Release and wait a few ticks for **Left released**.

**Hold right click while looking into the air.** Expect the same sequence for the right button. A chest can open first, and in Survival a light item can place a block when you click a surface.

> [!NOTE]
> **Updating Light?** Replace the matching Adapter-Light ZIP, run `/reload` and get a new sample with `/function mouseinput_light:give`. Old sticks keep their original ID. Look for **Stick · Light** in your inventory.

## Use your own items

### Give a Light wand a different model

Light already accepts `minecraft:light`. Give yourself a light item that looks like a blaze rod.

```mcfunction
/give @s minecraft:light[minecraft:item_model="minecraft:blaze_rod"] 1
```

Select that item and run `/function mouseinput_light:arm`. The wand keeps its model through press, hold and release. To use your own item model, replace `minecraft:blaze_rod` with its namespaced ID. Only the sample from `give` gets the stick model automatically.

### Keep an existing item ID

Resin accepts sticks by default. Light accepts light items and sticks. For a paper clue with both buttons, choose **Resin**. For a paper ticket with just right click, use either adapter.

Add this file to **your own data pack** at `data/mouseinput/tags/item/input_items.json`.

```json
{"replace":false,"values":["minecraft:paper","minecraft:blaze_rod"]}
```

Run `/reload` and hold a single item in your main hand. Run `arm` or `arm_right` from the table above. Registering an ID makes it eligible. Only the individual item you configure starts firing events.

Use a dedicated item. `arm` changes components that control mining, attacks, use and durability. It keeps the item ID, name, model and your own custom data. Reserve `mi`, `mi_mode` and `mi_pulse` for Mouse Input.

## Callbacks

Each name below goes after `#mouseinput:events/`. Your function runs as the player using the item. Use `@s` for that player and `~ ~ ~` for their position.

| When it fires | <kbd>Left</kbd> | <kbd>Right</kbd> |
| :--- | :--- | :--- |
| Once on press | `left_press` | `right_press` |
| Every tick while active | `left_hold` | `right_hold` |
| Once on release or interruption | `left_release` | `right_release` |

For example, to cast a spell on release, create `data/mouseinput/tags/function/events/left_release.json` in your own pack.

```json
{"replace":false,"values":["my_map:cast"]}
```

Put the following in `data/my_map/function/cast.mcfunction`. This example checks the wand model so switching away from it won't cast the spell.

```mcfunction
execute unless items entity @s weapon.mainhand minecraft:light[minecraft:item_model="minecraft:blaze_rod",minecraft:custom_data~{mi:"mouseinput"}] run return 0
particle minecraft:flame ~ ~1 ~ 0.2 0.3 0.2 0.02 24
```

Run `/reload` and try the wand. A release can arrive a few ticks after you let go. For a complete example that gives different results for a tap and a hold, see [the puzzle map walkthrough](docs/how-it-works.md#build-a-puzzle-card).

<details>
<summary><strong>How Light Resources hides the outline</strong></summary>

The pack filters the default black selection outline around the first-person camera. It keeps the block targetable. Try a left hold with the Light sample, then look at a stone block in Survival with an ordinary item. The stone should still have its outline.

The line shader sees positions and colors, so a matching outline around the camera can also disappear. A block in the next cell, a third-person view or high-contrast outlines can still show a border. If another pack or shader changes `rendertype_lines.vsh`, test Light Resources on its own first.

</details>

<details>
<summary><strong>Build and test the packs</strong></summary>

From a checkout of this repository, use Python 3.9 or later. The scripts use only the standard library.

```sh
python3 build.py
python3 test.py
```

Each version has a `dist/` directory containing six ZIPs, `SHA256SUMS.txt` and `report.json`. To work on a single version, run the same commands from its directory inside the checkout.

</details>

## License

© 2026 [rieyi](https://github.com/rieyi) · [Mouse Input Noncommercial License 1.0](LICENSE)
