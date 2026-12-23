execute if score @s mi_left matches 2.. run function mouseinput:api/left_hold
execute if score @s mi_left matches 1 run function mouseinput:core/left_release
execute if score @s mi_left matches 1.. run scoreboard players remove @s mi_left 1
execute if score @s mi_right matches 2.. run function mouseinput:api/right_hold
execute if score @s mi_right matches 1 run function mouseinput:core/right_release
execute if score @s mi_right matches 1.. run scoreboard players remove @s mi_right 1
