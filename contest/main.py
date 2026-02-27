def create_phone_number(array: list) -> str:
    i = 0
    result_text = ''
    while i < len(array):
        if i == 0:
            result_text = result_text + '(' + str(array[i])
        elif i == 2:
            result_text = result_text + str(array[i]) + ') '
        elif i == 5:
            result_text = result_text + str(array[i]) + '-'
        else:
            result_text += str(array[i])
        i += 1
    return result_text

def duplicate_encode(str: str) -> str:
    text = ''
    for letter in str:
        count = 0
        for letter2 in str:
            if letter.capitalize() == letter2.capitalize():
                count += 1
        if count >= 2:
            text += ')'
        else:
            text += '('
    return text

def is_valid_walk(cord_array: list) -> bool:
    n_count = 0
    s_count = 0
    w_count = 0
    e_count = 0
    for i in cord_array:
        if i == 'n':
            n_count += 1
        elif i == 's':
            s_count += 1
        elif i == 'w':
            w_count += 1
        elif i == 'e':
            e_count += 1
    if n_count == s_count and w_count == e_count and n_count + s_count + w_count + e_count <= 10:
        return True
    else:
        return False

def move_zeros(array: list) -> list:
    res_arr = []
    count = 0
    for i in array:
        if i == 0:
            count +=1
        else:
            res_arr += [i]
    if count != 0: 
            for _ in range(0, count):
                res_arr += [0]
    return res_arr

def find_uniq(array: list) -> int:
    i = 2
    if array[0] == array[1]:
        n = array[0]
    elif array[0] != array[1]:
        if array[1] == array[2]:
            return array[0]
        else:
            return array[1]
    while i < len(array):
        if array[i] != n:
            return array[i]
        i += 1