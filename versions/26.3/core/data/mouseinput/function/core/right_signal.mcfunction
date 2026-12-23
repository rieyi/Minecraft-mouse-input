scoreboard players set @s mi_active 1
execute if score @s mi_right matches 1.. run return run scoreboard players set @s mi_right 6
scoreboard players set @s mi_right 6
execute at @s anchored feet run function mouseinput:api/right_press
