execute unless items entity @s weapon.mainhand #mouseinput:input_items[count=1,!minecraft:custom_data~{mi:"mouseinput"}] run return fail
item modify entity @s weapon.mainhand mouseinput_resin:arm_right
