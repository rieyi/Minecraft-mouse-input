advancement revoke @s only mouseinput_resin:right_block
execute unless entity @s[type=minecraft:player,gamemode=!creative,gamemode=!spectator] run return 0
execute unless items entity @s weapon.mainhand #mouseinput:input_items[minecraft:custom_data~{mi:"mouseinput"}] run return 0
function mouseinput:core/right_signal
