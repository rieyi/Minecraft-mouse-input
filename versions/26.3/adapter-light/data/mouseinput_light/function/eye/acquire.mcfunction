kill @e[type=minecraft:marker,tag=mi.light.eye,distance=..0.01]
execute store success score @s mi_cave if block ~ ~ ~ minecraft:cave_air
execute store success score @s mi_place run setblock ~ ~ ~ minecraft:light[level=0,waterlogged=false] replace
execute unless score @s mi_place matches 1 run return 0
execute if score @s mi_cave matches 1 run return run summon minecraft:marker ~ ~ ~ {Tags:["mi.light.eye","mi.light.cave"]}
summon minecraft:marker ~ ~ ~ {Tags:["mi.light.eye"]}
