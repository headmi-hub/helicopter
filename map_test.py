from utils import randbool
from utils import randcell
from utils import randcell2

CELL_TYPES = "🟩🌲🌊🧭🛒🔥⚙️"
UPGRADE_COST = 500  # to do: change to 5000
TREE_BONUS = 100
LIVE_COST = 300

class Map:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.cells = [[0 for i in range(w)] for j in range(h)]
        self.clouds = None  # будет установлено извне

    def check_bounds(self, x, y):
        """Проверка границ карты: x по ширине, y по высоте."""
        return 0 <= x < self.w and 0 <= y < self.h

    def print_map(self, helico):
        print("🧱" * (self.w + 2))
        for ri in range(self.h):
            print("🧱", end="")
            for ci in range(self.w):
                cell = self.cells[ri][ci]
                # Приоритет: вертолёт > облака > клетка
                if helico.x == ri and helico.y == ci:
                    print("🚁", end="")
                elif self.clouds and self.clouds.cells[ri][ci] == 1:
                    print("🌲", end="")  # облако типа 1
                elif self.clouds and self.clouds.cells[ri][ci] == 2:
                    print("🌠", end="")  # облако типа 2
                elif 0 <= cell < len(CELL_TYPES):
                    print(CELL_TYPES[cell], end="")
                else:
                    print(" ", end="")  # резервный вариант
            print("🧱")
        print("🧱" * (self.w + 2))

    def generate_river(self, l):
        rc = randcell(self.w, self.h)
        rx, ry = rc[0], rc[1]
        self.cells[rx][ry] = 2
        while l > 0:
            rc2 = randcell2(rx, ry)
            rx2, ry2 = rc2[0], rc2[1]
            if self.check_bounds(rx2, ry2):
                self.cells[rx2][ry2] = 2
                rx, ry = rx2, ry2
                l -= 1

    def generate_forest(self, r, mxr):
        for ri in range(self.h):
            for ci in range(self.w):
                if randbool(r, mxr):
                    self.cells[ri][ci] = 1

    def generate_tree(self):
        c = randcell(self.w, self.h)
        cx, cy = c[0], c[1]
        if self.check_bounds(cx, cy) and self.cells[cx][cy] == 0:
            self.cells[cx][cy] = 1

    def generate_upgrade_shop(self):
        c = randcell(self.w, self.h)
        cx, cy = c[0], c[1]
        if self.check_bounds(cx, cy):
            self.cells[cx][cy] = 4

    def generate_hospital(self):
        max_attempts = 100
        attempts = 0
        while attempts < max_attempts:
            c = randcell(self.w, self.h)
            cx, cy = c[0], c[1]
            if self.check_bounds(cx, cy) and self.cells[cx][cy] != 4:
                self.cells[cx][cy] = 3
                return
            attempts += 1
        print("Не удалось разместить госпиталь после 100 попыток")

    def add_fire(self):
        c = randcell(self.w, self.h)
        cx, cy = c[0], c[1]
        if self.check_bounds(cx, cy) and self.cells[cx][cy] == 1:
            self.cells[cx][cy] = 5

    def update_fires(self):
        # Тушим все текущие пожары
        for ri in range(self.h):
            for ci in range(self.w):
                if self.cells[ri][ci] == 5:
                    self.cells[ri][ci] = 0
        # Создаём новые пожары
        for i in range(8):
            self.add_fire()

    def process_helicopter(self, helico, clouds, game_over=False):
        if not self.check_bounds(helico.x, helico.y):
            return
        c = self.cells[helico.x][helico.y]
        d = clouds.cells[helico.x][helico.y] if clouds else 0

        if c == 2:  # река — заполняем бак
            helico.tank = helico.mxtank
        elif c == 5 and helico.tank > 0:  # пожар — тушим
            helico.tank -= 1
            helico.score += TREE_BONUS
            self.cells[helico.x][helico.y] = 1  # заменяем пожар на дерево
        elif c == 4 and helico.score >= UPGRADE_COST:  # апгрейд-шоп
            helico.mxtank += 1
            helico.score -= UPGRADE_COST
        elif c == 3 and helico.score >= LIVE_COST:  # госпиталь
            helico.lives += 1000
            helico.score -= LIVE_COST
        elif d == 2:  # опасное облако
            helico.lives -= 1
            if helico.lives <= 0:
                helico.game_over()

    def export_data(self):
        return {'cells': self.cells}

    def import_data(self, data):
        """Импортирует состояние карты из сохранённых данных."""
        self.cells = data['cells']
        # Проверяем размеры после импорта
        if len(self.cells) != self.h or len(self.cells[0]) != self.w:
            print(f"Предупреждение: размеры карты после загрузки ({len(self.cells)}x{len(self.cells[0])}) не соответствуют ожидаемым ({self.h}x{self.w})")


























#______________________________________________________________________________________________________________________________
# from utils import randbool
# from utils import randcell
# from utils import randcell2

# # 0 - поле
# # 1 - дерево
# # 2 - река
# # 3 - госпиталь
# # 4 - авгрейд-шоп
# # 5 - fire
# # 6 - 
# # def generate_forest(self):
# # def generate_river(self):

# CELL_TYPES = "🟩🌲🌊🧭🛒🔥⚙️"

# UPGRADE_COST = 500 #to do change to 5000

# TREE_BONUS = 100

# LIVE_COST = 300

# class Map:
#     def __init__(self, w, h):
#         self.w = w
#         self.h = h
#         self.cells = [[0 for i in range(w)] for j in range(h)]
#         #self = Map(MAP_W, MAP_H)
#         # self.generate_forest(3, 10)
#         # self.generate_river(10)
#         # self.generate_river(10)
#         # self.generate_upgrade_shop()
#         # self.generate_hospital()
    
#     def check_bounds(self, x, y):
#         if (x < 0 or y < 0 or x >= self.h or y >= self.w):
#             return False
#         return True

#     def print_map(self, helico,):
#         print("🧱" * (self.w + 2))
#         for ri in range(self.h):
#             print("🧱", end="")
#             for ci in range(self.w):
#                 cell = self.cells[ri][ci]
#                 if (self.clouds.cells[ri][ci] == 1):
#                     print("🌲", end="")
#                 elif (self.clouds.cells[ri][ci] == 2):
#                     print("🌠", end="")
#                 elif (helico.x == ri and helico.y == ci):
#                     print("🚁", end="")
#                 elif (cell >= 0 and cell < len(CELL_TYPES)):
#                     print(CELL_TYPES[cell], end="")
#             print("🧱")
#         print("🧱" * (self.w + 2))

#     def generate_river(self, l):
#         rc = randcell(self.w, self.h)
#         rx, ry = rc[0], rc[1]
#         self.cells[rx][ry] = 2
#         while l > 0:
#             rc2 = randcell2(rx, ry)
#             rx2, ry2 = rc2[0], rc2[1]
#             if (self.check_bounds(rx2, ry2)):
#                 self.cells[rx2][ry2] = 2
#                 rx, ry = rx2, ry2
#                 l -= 1
#     def generate_forest(self, r, mxr):
#         for ri in range(self.h):
#             for ci in range(self.w):
#                 if randbool(r, mxr):
#                     self.cells[ri][ci] = 1
#     def generate_tree(self):
#         c = randcell(self.w, self.h)
#         cx, cy = c[0], c[1]
#         if (self.cells[cx][cy] == 0):
#             self.cells[cx][cy] = 1
    
#     def generate_upgrade_shop(self):
#         c = randcell(self.w, self.h)
#         cx, cy = c[0], c[1]
#         self.cells[cx][cy] = 4
    
#     def generate_hospital(self):
#             c = randcell(self.w, self.h)
#             cx, cy = c[0], c[1]
#             if self.cells[cx][cy] != 4:
#                 self.cells[cx][cy] = 3            
#             else:
#                 self.generate_hospital()
   
#     def add_fire(self):
#         c = randcell(self.w, self.h)
#         cx, cy = c[0], c[1]
#         if self.cells[cx][cy] == 1:
#             self.cells[cx][cy] = 5
    
#     def update_fires(self):
#         for ri in range(self.h):
#             for ci in range(self.w):
#                 cell = self.cells[ri][ci]
#                 if cell == 5:
#                     self.cells[ri][ci] = 0
#         for i in range(8):
#             self.add_fire()
            

#     def process_helicopter(self, helico, clouds, game_over):
#         c = self.cells[helico.x][helico.y]
#         d = clouds.cells[helico.x][helico.y]
#         if (c == 2):
#             helico.tank = helico.mxtank
#         if  (c == 5 and helico.tank > 0):
#             helico.tank -= 1
#             helico.score += TREE_BONUS
#             self.cells[helico.x][helico.y] = 1
#         if (c == 4 and helico.score >= UPGRADE_COST):
#             helico.mxtank += 1
#             helico.score -= UPGRADE_COST
#         if (c == 3 and helico.score >= LIVE_COST):
#             helico.lives += 1000
#             helico.score -= LIVE_COST
#         if (d == 2):
#             helico.lives -= 1
#             if (helico.lives == 0):
#                  helico.game_over()
    
#     def export_data(self):
#         return {'cells': self.cells}

