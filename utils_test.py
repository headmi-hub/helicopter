

from random import randint as rand

def randbool(probability, max_value):
    """
    Возвращает True с вероятностью probability/max_value.
    
    Args:
        probability (int): числитель вероятности (например, 1 для 1/20)
        max_value (int): знаменатель вероятности (например, 20 для 1/20)
    
    Returns:
        bool: True если rand(0, max_value) <= probability, иначе False
    """
    t = rand(0, max_value)
    return t <= probability

def randcell(width, height):
    """
    Возвращает координаты случайной клетки на карте.
    
    Args:
        width (int): ширина карты
        height (int): высота карты
    
    Returns:
        tuple: (y, x) — координаты случайной клетки (строка, столбец)
    """
    y = rand(0, height - 1)
    x = rand(0, width - 1)
    return (y, x)

def randcell2(x, y, width, height):
    """
    Возвращает координаты соседней клетки с проверкой границ.
    
    Args:
        x (int): текущая координата X
        y (int): текущая координата Y
        width (int): ширина карты
        height (int): высота карты
    
    Returns:
        tuple: (new_y, new_x) — координаты соседней клетки
    """
    moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # вверх, вправо, вниз, влево
    attempts = 0
    max_attempts = 10  # защита от бесконечного цикла
    
    while attempts < max_attempts:
        dx, dy = moves[rand(0, len(moves) - 1)]
        new_x = x + dx
        new_y = y + dy
        # Проверка границ
        if 0 <= new_x < width and 0 <= new_y < height:
            return (new_y, new_x)
        attempts += 1
    # Если не удалось найти допустимую клетку, возвращаем исходную
    return (y, x)












#______________________________________________________________________________________________________________________


#     # для набора рандомного вычисления загрузим (импортируем метод ранденд из библ рандом)

# from random import randint as rand

# def randbool(r, mxr):
#     t = rand(0, mxr)
#     return (t <= r)

# def randcell(w, h):
#     tw = rand(0, w - 1)
#     th = rand(0, h - 1)
#     return (th, tw)

# # 0 - наверх, 1 - направо, 2 - вниз, 3 - налево
# def randcell2(x, y):
#     moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
#     t = rand(0, 3)
#     dx, dy = moves[t][0], moves[t][1]
#     return (x + dx, y + dy)