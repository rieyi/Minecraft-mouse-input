kill @e[type=minecraft:marker,tag=mi.resin.eye,distance=..0.01]
execute store success score @s mi_cave if block ~ ~ ~ minecraft:cave_air
execute store success score @s mi_place run setblock ~ ~ ~ minecraft:resin_clump[north=false,south=false,east=false,west=false,up=false,down=false] replace
execute unless score @s mi_place matches 1 run return 0
execute if score @s mi_cave matches 1 run return run summon minecraft:marker ~ ~ ~ {Tags:["mi.resin.eye","mi.resin.cave"]}
summon minecraft:marker ~ ~ ~ {Tags:["mi.resin.eye"]}
