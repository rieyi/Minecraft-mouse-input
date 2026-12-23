execute if block ~ ~ ~ minecraft:air run function mouseinput_resin:eye/acquire
execute if block ~ ~ ~ minecraft:cave_air run function mouseinput_resin:eye/acquire
execute if block ~ ~ ~ minecraft:resin_clump[north=false,south=false,east=false,west=false,up=false,down=false] run tag @e[type=minecraft:marker,tag=mi.resin.eye,distance=..0.01] remove mi.resin.old
