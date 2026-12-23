function #mouseinput:adapter/world_mark
execute as @a[gamemode=!creative,gamemode=!spectator] at @s run function mouseinput:core/player_tick
execute as @a[gamemode=creative,scores={mi_active=1}] at @s run function mouseinput:core/stop
execute as @a[gamemode=spectator,scores={mi_active=1}] at @s run function mouseinput:core/stop
function #mouseinput:adapter/world_sweep
