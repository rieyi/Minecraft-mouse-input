execute unless score @s mi_active matches 1 unless score @s mi_left matches 1.. unless score @s mi_right matches 1.. run return 0
scoreboard players set @s mi_active 0
execute if score @s mi_left matches 1.. run function mouseinput:core/left_release
execute if score @s mi_right matches 1.. run function mouseinput:core/right_release
function #mouseinput:adapter/stop
