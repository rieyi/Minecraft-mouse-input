execute if block ~ ~ ~ minecraft:air run function mouseinput_light:eye/acquire
execute if block ~ ~ ~ minecraft:cave_air run function mouseinput_light:eye/acquire
execute if block ~ ~ ~ minecraft:light[level=0,waterlogged=false] run tag @e[type=minecraft:marker,tag=mi.light.eye,distance=..0.01] remove mi.light.old
