execute if entity @s[tag=mi.resin.cave] if block ~ ~ ~ minecraft:resin_clump[north=false,south=false,east=false,west=false,up=false,down=false] run setblock ~ ~ ~ minecraft:cave_air replace
execute unless entity @s[tag=mi.resin.cave] if block ~ ~ ~ minecraft:resin_clump[north=false,south=false,east=false,west=false,up=false,down=false] run setblock ~ ~ ~ minecraft:air replace
kill @s
