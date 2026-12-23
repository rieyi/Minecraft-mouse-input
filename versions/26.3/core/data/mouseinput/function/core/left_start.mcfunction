execute if score @s mi_left matches 1.. run return 0
scoreboard players set @s mi_active 1
scoreboard players set @s mi_left 6
function #mouseinput:adapter/left_start
execute at @s anchored feet run function mouseinput:api/left_press
