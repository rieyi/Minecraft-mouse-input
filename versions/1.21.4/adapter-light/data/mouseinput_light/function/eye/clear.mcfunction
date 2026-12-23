execute if entity @s[tag=mi.light.cave] if block ~ ~ ~ minecraft:light[level=0,waterlogged=false] run setblock ~ ~ ~ minecraft:cave_air replace
execute unless entity @s[tag=mi.light.cave] if block ~ ~ ~ minecraft:light[level=0,waterlogged=false] run setblock ~ ~ ~ minecraft:air replace
kill @s
