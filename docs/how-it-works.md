# How Mouse Input works

[Downloads](../README.md#downloads) · [Build a puzzle card](#build-a-puzzle-card) · [Callback reference](../README.md#callbacks)

I wanted a wand that charges while you hold the left mouse button. A quick tap should cast a small spell. Hold a little longer and you get the big one. The tricky part is knowing when to stop charging.

A vanilla data pack can see a player start digging or use an item. It has to work out when the player let go. Let's start with the easier button.

## Right click and the edible stick

Try holding right click with an ordinary stick while looking at the sky. Now try an apple when you're hungry. For as long as you take to finish the apple, the game knows you're using it. A stick can borrow the same behavior.

The commands and file formats in this guide target **Minecraft Java Edition 26.3**. Use a test world with commands enabled. In chat, run the following command.

```mcfunction
/give @s minecraft:stick[minecraft:consumable={consume_seconds:60,animation:"none"},minecraft:custom_data={lesson:"mouse_input"}]
```

That stick takes a minute to use. Let go early and you can use it again. The `lesson` field lets us tell it apart from other sticks.

Create a folder called `demo` inside the world's `datapacks/` folder. Put the following in `demo/pack.mcmeta`. Every `data/` path below starts inside `demo/`.

```json
{"pack":{"description":"Mouse Input practice","min_format":[121,0],"max_format":[121,0]}}
```

Create `data/demo/advancement/hear_use.json`.

```json
{
  "criteria": {
    "using": {
      "trigger": "minecraft:using_item",
      "conditions": {
        "item": {
          "items": "minecraft:stick",
          "predicates": {"minecraft:custom_data": {"lesson": "mouse_input"}}
        }
      }
    }
  },
  "rewards": {"function": "demo:heard_use"}
}
```

Give that advancement a reward in `data/demo/function/heard_use.mcfunction`.

```mcfunction
advancement revoke @s only demo:hear_use
title @s actionbar {"text":"Using the stick"}
```

Run `/reload` and hold right click with the marked stick. You'll see **Using the stick** above the hotbar. The advancement checks every tick, but a player can only earn a given advancement once until someone revokes it. That's why the first line hands it straight back.

The message lingers even after you let go. To see each tick, briefly replace the second line with `tellraw @s "Another bite"`. Reload and hold for half a second. At 20 ticks per second you'll get about ten lines in chat.

Now aim at a chest. The chest can take the interaction first. Mouse Input also watches `item_used_on_block` to catch successful uses of the item on a block. Simply opening a chest is a different interaction. When testing right click, start by aiming into the air.

## From a swing to a left hold

On 1.21.11 and 26.3, a configured item can perform a piercing attack. The `post_piercing_attack` enchantment effect gives the data pack a starting signal, even when the player swings at empty air. On 1.21.11, keep your hunger bar full when testing. On 1.21.4, start by targeting something like short grass.

A swing tells us when the player pressed the button. For the next part, try mining obsidian with a wooden pickaxe and switching tools halfway through. Watch what happens to the cracks.

The client starts digging again when the tool changes. A custom enchantment can pick up the start of that dig with `hit_block`. If you just keep holding the same tool against the same block, the cracks progress and the start event doesn't repeat. The [Vanilla Library article on custom item interactions](https://cr-019.github.io/datapack-index/feature/archive/202506/2/content.html) covers this technique in Chinese.

Mouse Input takes advantage of the fact that the client also compares the tool's components. Each time the server sees a valid new dig, it increments a player score and writes the new number to the item's `custom_data.mi_pulse`. The client receives an updated item. If the button is still down, the client starts digging again. That gives the server another signal. When you let go, the next update comes back to a player who has stopped digging.

You can watch the count yourself. Install [Core and one adapter](../README.md#quick-start), get a sample and check `/scoreboard players get @s mi_pulse` before and after a long hold. An unset score before the first dig is normal.

### Giving the crosshair a target

The player might be looking at the sky. Once the first press arrives, the adapter looks for an empty space near the player's eyes and puts a temporary block there. It also switches the held item into its mining state.

| Adapter | Temporary target | Why the sample works |
| --- | --- | --- |
| Light | A light block at level zero | The item is a light block with a stick model. The crosshair can target the light. |
| Resin | A resin clump | Ordinary item types such as sticks and paper can target it. |

Each temporary block has a marker. At the start of a tick the adapter marks the existing markers for cleanup. As it checks each player's position, it keeps the markers still needed. After all players have been checked, it removes the unused targets. This order matters when two players share a target. Before clearing a block the adapter checks its state, so a stone block that replaced the target stays put.

### When the player lets go

An item update has to travel from the server to the client and the next dig has to travel back. Tying the speed of a spell directly to the number of digs would give players with different connections different charge times.

Core keeps a countdown for each button on each player. The first signal fires `press` and sets `mi_left` or `mi_right` to 6. Another valid signal refreshes it to 6. Here is a single tap with no later signals.

| Score at the start of the check | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Callback | hold | hold | hold | hold | hold | release | — |

The short delay covers gaps between signals. It also means two very fast taps can merge, and even a tap produces a few hold callbacks. Switching away from the configured item can interrupt the hold. Check the player's hand in a release function if the action should only finish with the item still equipped.

## Build a puzzle card

Imagine a room with four doors. Right-click the card to read the clue, tap left click for a hint, or hold left click until a bell rings and release for the answer.

Use **Core**, **Resin** and **Resin Resources** from the [26.3 downloads](../README.md#downloads). The card needs to keep its paper ID. The Example pack is optional. Use Adventure mode. You can keep working in `demo` from the first exercise.

### Prepare the paper

Create `data/mouseinput/tags/item/input_items.json`.

```json
{"replace":false,"values":["minecraft:paper"]}
```

In chat, run these commands. Create the scoreboard objective only once per world.

```mcfunction
/reload
/give @s minecraft:paper[minecraft:custom_data={quiz:"door"}]
/scoreboard objectives add quiz_time dummy
```

Hold exactly one marked sheet in your main hand and run `/function mouseinput_resin:arm`. Other pieces of paper stay ordinary.

### Connect four functions

Create four files in `data/mouseinput/tags/function/events/`. Each row below is one complete file. Keeping `replace` set to `false` lets other packs listen to the same event.

| File | Contents |
| --- | --- |
| `right_press.json` | `{"replace":false,"values":["quiz:question"]}` |
| `left_press.json` | `{"replace":false,"values":["quiz:begin"]}` |
| `left_hold.json` | `{"replace":false,"values":["quiz:count"]}` |
| `left_release.json` | `{"replace":false,"values":["quiz:finish"]}` |

The tag files live in `mouseinput` because that's where Core looks for callbacks. Your functions live in the `quiz` namespace. For example, `quiz:question` means `data/quiz/function/question.mcfunction`.

**Read the clue** in `data/quiz/function/question.mcfunction`.

```mcfunction
execute unless items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{quiz:"door"}] run return 0
tellraw @s {"text":"Face the sunrise. Which door is on your right?","color":"gold"}
```

The `~` in the item check lets the paper keep the other data Mouse Input added. `@s` is the player holding the card, so a teammate can solve it separately.

**Start counting** in `data/quiz/function/begin.mcfunction`.

```mcfunction
scoreboard players reset @s quiz_time
execute if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{quiz:"door"}] run scoreboard players set @s quiz_time 0
```

**Ring the bell** in `data/quiz/function/count.mcfunction`.

```mcfunction
execute unless score @s quiz_time matches 0.. run return 0
execute unless score @s mi_left matches 6 run return 0
scoreboard players add @s quiz_time 1
execute if score @s quiz_time matches 20 run playsound minecraft:block.note_block.pling player @s ~ ~ ~ 0.6 1.5
```

Suppose you let go at 18. Counting every remaining hold callback would carry you past 20 after your finger was already off the button. Checking for `mi_left` at 6 limits the count to ticks with a fresh signal. The exact time depends on the connection. Tell the player to listen for the bell.

**Show the result** in `data/quiz/function/finish.mcfunction`.

```mcfunction
execute unless items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{quiz:"door"}] run scoreboard players reset @s quiz_time
execute if score @s quiz_time matches 0..19 run tellraw @s {"text":"Which way are you facing at sunrise?","color":"aqua"}
execute if score @s quiz_time matches 20.. run tellraw @s {"text":"You face east. The south door is on your right.","color":"green"}
scoreboard players reset @s quiz_time
```

Run `/reload`. Try the hint, then hold until the bell. Keep holding for another second. The answer should wait until you let go. Finally, switch to an empty slot halfway through a hold. You should get neither message.

[Back to Mouse Input](../README.md)
