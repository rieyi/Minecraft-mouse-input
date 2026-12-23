execute unless items entity @s weapon.mainhand #mouseinput:input_items[minecraft:custom_data~{mi:"mouseinput"}] run return run function mouseinput:core/stop
execute unless score @s mi_left matches 1.. if items entity @s weapon.mainhand #mouseinput:input_items[minecraft:custom_data~{mi:"mouseinput",mi_mode:"hold"}] run item modify entity @s weapon.mainhand mouseinput_resin:release
execute if score @s mi_left matches 1.. unless items entity @s weapon.mainhand #mouseinput:input_items[minecraft:custom_data~{mi:"mouseinput",mi_mode:"hold"}] run function mouseinput:core/left_release
scoreboard players set @s mi_active 1
execute if score @s mi_left matches 2.. anchored eyes positioned ^ ^ ^ anchored feet run function mouseinput_resin:eye/track
