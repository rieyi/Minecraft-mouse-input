<div align="center">
  <img src="docs/assets/mouse-input.png" width="640" alt="Mouse Input">
  <p><strong>Minecraft Java 版 · 原版左右键长短按检测</strong></p>
  <p>
    <img alt="Minecraft Java Edition" src="https://img.shields.io/badge/Minecraft-Java%20Edition-316A51?style=flat-square">
    <img alt="1.21.4 · 1.21.11 · 26.3" src="https://img.shields.io/badge/版本-1.21.4%20%7C%201.21.11%20%7C%2026.3-375D86?style=flat-square">
  </p>
  <p>
    <a href="README.md"><strong>English</strong></a>　·　<a href="#选择检测方案">选包</a>　·　<a href="#下载">下载</a>　·　<a href="#安装与试用">安装</a>　·　<a href="#函数标签">接入函数</a>　·　<a href="docs/how-it-works.md">原理教程（英文）</a>　·　<a href="docs/how-it-works.md#build-a-puzzle-card">地图示例（英文）</a>
  </p>
</div>

**Mouse Input** 让你在玩家**按下、按住、松开**左键或右键时执行函数。拿一根烈焰棒做按住蓄力、松手施法的法杖，或给解谜地图做一张右键读题、左键看提示的纸，玩家用原版客户端就能玩。

> [!TIP]
> **快速试用**　从[下载表](#下载)的同一行取 **Core、Light、Example**，放进存档的 `datapacks/`。进游戏执行 `/reload`，再执行 `/function mouseinput_light:give`。主手拿好「木棍 · Light」就能试左右键长按。**1.21.4** 请对准短草开始长按左键。

## 选择检测方案

每个世界装 **Core + 一个检测包**。Core 负责给每个玩家计时、调用你的函数。检测包从 **Light** 和 **Resin** 中选一个。想看按键反馈就再装 **Example**，试完可以移走。

| 你要做什么 | 存档里装哪些数据包 | 玩家需要的资源包 |
| :--- | :--- | :--- |
| 领一根木棍，马上试左右键 | Core + **Light** + Example | 可选 **Light Resources** 去黑框 |
| 做一把需要长按左键蓄力的法杖，物品 ID 可以用光源 | Core + **Light** | 可选 **Light Resources** 去黑框 |
| 给现有的纸、烈焰棒等增加左键长按，保留它们的物品 ID | Core + **Resin** | **Resin Resources** 隐藏树脂团 |
| 只用右键打开菜单、对话或出示通行证 | Core + **Light** | 无需资源包 |

如果地图已经用了 Resin，要加右键菜单，给菜单道具用 `mouseinput_resin:arm_right` 就行。两种方案都能单独检测右键，这时都不会放临时方块。

### 两根木棍的区别

按住左键时，数据包会在玩家眼前的空位临时放一个方块，借用挖掘动作判断玩家有没有松手。关键在于**手里的道具能不能选中这个方块**。

- **Light** 放的是亮度为 0 的[光源方块](https://minecraft.wiki/w/Light_%28block%29)。拿着普通木棍时，准星会穿过去。主手换成光源物品就能选中它。所以「木棍 · Light」用的是 `minecraft:light`，外观用 `minecraft:stick`。你也可以[给它换个模型](#给光源道具换模型)。
- **Resin** 放的是树脂团。木棍、纸、烈焰棒都能选中它，所以领到的测试木棍就是 `minecraft:stick`。

## 下载

在同一行下载所需的文件，带 **Resources** 的是客户端资源包。

| Java 版 | 核心包 | 光源方案 | 树脂团方案 | 试用 |
| :--- | :---: | :---: | :---: | :---: |
| [26.3](versions/26.3/) | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Core-26.3.zip) | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Adapter-Light-26.3.zip) · [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Resources-Light-26.3.zip) | [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Adapter-Resin-26.3.zip) · [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Resources-Resin-26.3.zip) | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Example-26.3.zip) |
| [1.21.11](versions/1.21.11/) | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Core-1.21.11.zip) | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Adapter-Light-1.21.11.zip) · [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Resources-Light-1.21.11.zip) | [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Adapter-Resin-1.21.11.zip) · [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Resources-Resin-1.21.11.zip) | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.11/dist/MouseInput-Example-1.21.11.zip) |
| [1.21.4](versions/1.21.4/) | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Core-1.21.4.zip) | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Adapter-Light-1.21.4.zip) · [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Resources-Light-1.21.4.zip) | [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Adapter-Resin-1.21.4.zip) · [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Resources-Resin-1.21.4.zip) | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Example-1.21.4.zip) |

## 安装与试用

ZIP 都不用解压。数据包放进存档的 `datapacks/`，资源包放进客户端的 `resourcepacks/` 并在「选项 → 资源包」里启用。用有命令权限的账号执行 `/reload`，然后按安装的检测包选下表中的一列。

| 用途 | Resin | Light |
| --- | --- | --- |
| 领取已配好左右键的测试木棍 | `/function mouseinput_resin:give` | `/function mouseinput_light:give` |
| 给主手物品启用左右键 | `/function mouseinput_resin:arm` | `/function mouseinput_light:arm` |
| 给主手物品只启用右键 | `/function mouseinput_resin:arm_right` | `/function mouseinput_light:arm_right` |

### 测试左右键长按

建议在**冒险模式**下测试。主手拿好用 `give` 领到的木棍，直接试就行，不用再执行 `arm`。装了 **Example** 就能看到以下效果。

1. **按住左键**。26.3 和 1.21.11 可以对着天空试，1.21.11 记得先吃饱。1.21.4 先对准短草按下，保持左键。音符盒响一声，动作栏显示「Left pressed」，按住期间持续出现粒子。
2. **松开左键**。等几刻，动作栏显示「Left released」。
3. **对着空气按住右键**，观察「Right pressed」和粒子。松手后等到「Right released」。

用 Light 在生存模式下对着方块按右键，可能会把手里的光源放出去。测试右键时请对着空气。对准箱子时，原版会优先开箱。

> [!NOTE]
> 从旧版 Light 升级时，替换同版本的 `MouseInput-Adapter-Light` ZIP，执行 `/reload` 后重新领取。旧木棍仍是 `minecraft:stick`，新道具的名称带有 `· Light`。两种外观相同，背包里可以看名字区分。

### 给自己的物品启用按键

Resin 默认支持木棍。Light 默认支持光源和木棍，普通木棍可以用来做右键菜单。要增加纸或烈焰棒等物品，在**自己的数据包**里创建 `data/mouseinput/tags/item/input_items.json`。

```json
{"replace":false,"values":["minecraft:paper","minecraft:blaze_rod"]}
```

执行 `/reload`，主手只拿一件要配置的道具。根据上表选 `arm` 启用左右键，或用 `arm_right` 只启用右键。后者需要一件还没配置过的物品。配置只作用于手里的这一件，地图里的其他同类物品照常使用。

`arm` 会修改主手道具的挖掘、攻击、使用和耐久等组件，建议用专门为地图制作的物品。类型、名称、模型和自己的 `custom_data` 标记可以保留。给标记取名时避开 `mi`、`mi_mode`、`mi_pulse`。

### 给光源道具换模型

`mouseinput_light:give` 只给测试道具套木棍模型。制作自己的道具时，直接给光源指定模型即可。比如用烈焰棒的外观做一根法杖。

```mcfunction
/give @s minecraft:light[minecraft:item_model="minecraft:blaze_rod"] 1
```

主手拿好刚领的这一件，再执行 `/function mouseinput_light:arm`。长按和松手时会保留烈焰棒的外观。换成地图里的自定义模型时，改上面那条命令里的 `minecraft:blaze_rod` 即可。

<details>
<summary><strong>去黑边效果与兼容性</strong></summary>

启用 **Light Resources**，在第一人称下拿着「木棍 · Light」长按左键。装有 Example 时，按住应持续出现粒子。松手后换成普通物品，看向旁边的石头，石头应该还有正常的黑色选框。

这个资源包只改变画面，光源方块依然能被选中。线条着色器按颜色和位置判断，读不到方块 ID。其他恰好包住镜头的同形选框也可能被隐藏。若检测方块在前方另一格、使用第三人称或开启高对比度方块轮廓，仍可能看到选框。其他资源包或光影也修改了 `rendertype_lines.vsh` 时，建议先单独启用本包检查效果。

</details>

## 函数标签

下表里的标签名都带有 `#mouseinput:events/` 前缀。函数中的 `@s` 是使用道具的玩家，`~ ~ ~` 是这名玩家的位置。

| 调用时机 | <kbd>左键</kbd> | <kbd>右键</kbd> |
| :--- | :--- | :--- |
| 按下时一次 | `left_press` | `right_press` |
| 保持期间每刻一次 | `left_hold` | `right_hold` |
| 判定松开或中断时一次 | `left_release` | `right_release` |

例如，给上面那根法杖加一个松手施法的技能。在自己的数据包里新建 `data/mouseinput/tags/function/events/left_release.json`。

```json
{"replace":false,"values":["my_map:cast"]}
```

把下面两行写进 `data/my_map/function/cast.mcfunction`。第一行检查玩家手上是不是还拿着刚才的法杖，这样中途切到空手就不会施法。

```mcfunction
execute unless items entity @s weapon.mainhand minecraft:light[minecraft:item_model="minecraft:blaze_rod",minecraft:custom_data~{mi:"mouseinput"}] run return 0
particle minecraft:flame ~ ~1 ~ 0.2 0.3 0.2 0.02 24
```

执行 `/reload`，拿法杖按住左键，松手后等几刻就会出现火焰粒子。

<details>
<summary><strong>从源码构建</strong></summary>

在仓库根目录使用 Python 3.9 或更高版本，无需安装第三方库。

```sh
python3 build.py
python3 test.py
```

每个版本的 `dist/` 目录里有六个 ZIP、`SHA256SUMS.txt` 和 `report.json`。只构建一个版本时，可以在仓库内对应的版本目录下执行相同的命令。

</details>

## 许可协议

© 2026 [rieyi](https://github.com/rieyi) · [Mouse Input 非商业使用许可协议 1.0](LICENSE)
