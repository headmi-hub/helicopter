
from utils import randbool

class Clouds:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.cells = [[0 for i in range(w)] for j in range(h)]

def update(self, spawn_chance=1, spawn_max=20, storm_chance=1, storm_max=10):
    """
    Обновляет состояние облаков с учётом движения и генерации новых.
    Параметры:
    - spawn_chance, spawn_max: вероятность появления обычного облака
    - storm_chance, storm_max: вероятность превращения в грозовое облако
    """
    new_cells = [[0 for _ in range(self.w)] for _ in range(self.h)]

    # Шаг 1: движение существующих облаков (с вероятностью 50 % остаются на месте)
    for i in range(self.h):
        for j in range(self.w):
            if self.cells[i][j] in (1, 2) and randbool(1, 2):
                new_cells[i][j] = self.cells[i][j]

    # Шаг 2: генерация новых облаков
    for i in range(self.h):
        for j in range(self.w):
            # Если в клетке уже есть облако (от движения), пропускаем
            if new_cells[i][j] != 0:
                continue

            # Проверяем вероятность появления облака
            if randbool(spawn_chance, spawn_max):
                # Определяем тип облака: грозовое или обычное
                if randbool(storm_chance, storm_max):
                    new_cells[i][j] = 2  # грозовое облако
                else:
                    new_cells[i][j] = 1  # обычное облако

    self.cells = new_cells


    # def update(self, spawn_chance=1, spawn_max=20, storm_chance=1, storm_max=10):
    #     """
    #     Обновляет состояние облаков с учётом движения и генерации новых.
    #     Параметры:
    #     - spawn_chance, spawn_max: вероятность появления обычного облака
    #     - storm_chance, storm_max: вероятность превращения в грозовое облако
    #     """
    #     new_cells = [[0 for _ in range(self.w)] for _ in range(self.h)]

    #     for i in range(self.h):
    #         for j in range(self.w):
    #             # Сохраняем существующие облака с вероятностью (движение)
    #             if self.cells[i][j] in (1, 2):
    #                 # С вероятностью 50 % облако остаётся на месте
    #         if randbool(1, 2) and self.check_bounds(i, j):
    #             new_cells[i][j] = self.cells[i][j]

    #     # Генерируем новые облака
    #     for i in range(self.h):
    #         for j in range(self.w):
    #             if randbool(spawn_chance, spawn_max):
    #                 if new_cells[i][j] == 0:  # только если ещё нет облака
    #             if randbool(storm_chance, storm_max):
    #                 new_cells[i][j] = 2  # грозовое облако
    #             else:
    #         new_cells[i][j] = 1  # обычное облако

    #     self.cells = new_cells

    def check_bounds(self, x, y):
        """Проверка границ карты."""
        return 0 <= x < self.h and 0 <= y < self.w

    def export_data(self):
        return {'cells': self.cells}

    def import_data(self, data):
        """Импортирует состояние облаков из сохранённых данных."""
        self.cells = data['cells']
        # Проверяем размеры после импорта
        if len(self.cells) != self.h or len(self.cells[0]) != self.w:
            print(f"Предупреждение: размеры облаков после загрузки ({len(self.cells)}x{len(self.cells[0])}) не соответствуют ожидаемым ({self.h}x{self.w})")









#_________________________________________________________________________________________________________________

# from utils import randbool

# class Clouds:
#     def __init__(self, w, h):
#         self.w = w
#         self.h = h
#         self.cells = [[0 for i in range(w)] for j in range(h)]

#     def update(self, r = 1, mxr = 20, g = 1, mxg = 10):
#         for i in range(self.h):
#             for j in range(self.w):
#                 if randbool(r, mxr):
#                     self.cells[i][j] = 1
#                     if randbool(g, mxg):
#                         self.cells[i][j] = 2
#                 else:
#                     self.cells[i][j] = 0
#     def export_data(self):
#         return {'cells': self.cells}