execute if block ~ ~ ~ #mouseinput_light:anchor align xyz positioned ~0.5 ~0.5 ~0.5 run return run function mouseinput_light:eye/keep
execute unless block ~ ~ ~ #mouseinput_light:holdable run return 0
scoreboard players add @s mi_probe 1
execute if score @s mi_probe matches ..12 positioned ^ ^ ^0.2 run function mouseinput_light:eye/scan
