def insertion_sorted(list):
    
    for index in range(1, len(list)):
        valor_actually = list[index]
        position_actually = index

        while position_actually > 0 and list[position_actually - 1] > valor_actually:
            list[position_actually] = list[position_actually - 1]
            position_actually -= 1

        list[position_actually] = valor_actually