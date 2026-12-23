execute unless entity @s[type=minecraft:player,gamemode=!creative,gamemode=!spectator] run return 0
execute unless items entity @s weapon.mainhand #mouseinput:input_items[minecraft:custom_data~{mi:"mouseinput",mi_mode:"hold"}] run return 0
execute unless block ~ ~ ~ #mouseinput_light:holdable run return 0
function mouseinput:core/left_refresh
