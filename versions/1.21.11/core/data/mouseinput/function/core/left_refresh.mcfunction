scoreboard players set @s mi_left 6
scoreboard players add @s mi_pulse 1
execute store result storage mouseinput:tmp pulse.n int 1 run scoreboard players get @s mi_pulse
function #mouseinput:adapter/left_refresh with storage mouseinput:tmp pulse
