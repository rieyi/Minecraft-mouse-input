function #mouseinput:adapter/player_tick
execute if score @s mi_active matches 1 run function mouseinput:api/tick
execute if score @s mi_active matches 1 run function mouseinput:core/heartbeat
