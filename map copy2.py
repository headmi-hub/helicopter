from utils import randbool
from utils import randcell
from utils import randcell2


# 0 - поле
# 1 - дерево
# 2 - река
# 3 - госпиталь
# 4 - авгрейд-шоп
# 5 - fire
# 6 - 
# def generate_forest(self):
# def generate_river(self):

CELL_TYPES = "🟩🌲🌊🏥🛒🔥⚙️"

UPGRADE_COST = 500 #to do change to 5000

TREE_BONUS = 100

LIVE_COST = 1000

class Map:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.cells = [[0 for i in range(w)] for j in range(h)]
        # self = Map(MAP_W, MAP_H)
        # self.generate_forest(3, 10)
        # self.generate_river(10)
        # self.generate_river(10)
        # self.generate_upgrade_shop()
        # self.generate_hospital()
    
    def check_bounds(self, x, y):
        if (x < 0 or y < 0 or x >= self.h or y >= self.w):
            return False
        return True

    def print_map(self, helico):
        print("🧱" * (self.w + 2))
        for ri in range(self.h):
            print("🧱", end="")
            for ci in range(self.w):
                cell = self.cells[ri][ci]
                if (helico.x == ri and helico.y == ci):
                    print("🚁", end="")
                elif (cell >= 0 and cell < len(CELL_TYPES)):
                    print(CELL_TYPES[cell], end="")
            print("🧱")
        print("🧱" * (self.w + 2))

    # def print_map(self):
    #     print("🧱" * (self.w + 2))
    #     for row in self.cells:
    #         print("🧱", end="")
    #         for cell in row:
    #             if (cell >= 0 and cell < len(CELL_TYPES)):
    #                 print(CELL_TYPES[cell], end="")
    #         print("🧱")
    #     print("🧱" * (self.w + 2))
    
    
    def generate_river(self, l):
        rc = randcell(self.w, self.h)
        rx, ry = rc[0], rc[1]
        self.cells[rx][ry] = 2
        while l > 0:
            rc2 = randcell2(rx, ry)
            rx2, ry2 = rc2[0], rc2[1]
            if (self.check_bounds(rx2, ry2)):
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
        if (self.cells[cx][cy] == 0):
            self.cells[cx][cy] = 1
    
    def generate_upgrade_shop(self):
        c = randcell(self.w, self.h)
        cx, cy = c[0], c[1]
        self.cells[cx][cy] = 4
        
    
    def generate_hospital(self):
        while True:
            c = randcell(self.w, self.h)
            cx, cy = c[0], c[1]

        if self.cells[cx][cy] == 4:  # только пустая клетка
            self.cells[cx][cy] = 3
#    break

    # def generate_hospital(self):
    # while True:
    #     c = randcell(self.w, self.h)
    #     cx, cy = c[0], c[1]
    #     if self.cells[cx][cy] == 0:
    #         self.cells[cx][cy] = 3
    #         break
    
    
    
    
    
    
    
#     def generate_hospital(self):
#         while True:
#             c = randcell(self.w, self.h)
#             cx, cy = c[0], c[1]
#         if self.cells[cx][cy] == 0:
#             self.cells[cx][cy] = 3
# #break  # выходим из цикла
    
    # def generate_hospital(self):
    #     c = randcell(self.w, self.h)
    #     cx, cy = c[0], c[1]
    #     if self.cells[cx][cy] != 4
    #     self.cells[cx][cy] = 3
    #     else:
    #         generate_hospital
    
    def add_fire(self):
        c = randcell(self.w, self.h)
        cx, cy = c[0], c[1]
        if self.cells[cx][cy] == 1:
            self.cells[cx][cy] = 5
    
    def update_fires(self):
        for ri in range(self.h):
            for ci in range(self.w):
                cell = self.cells[ri][ci]
                if cell == 5:
                    self.cells[ri][ci] = 0
        for i in range(8):
            self.add_fire()
            

    def process_helicopter(self, helico):
        c = self.cells[helico.x][helico.y]
        if (c == 2):
            helico.tank = helico.mxtank
        if  (c == 5 and helico.tank > 0):
            helico.tank -= 1
            helico.score += TREE_BONUS
            self.cells[helico.x][helico.y] = 1
        if (c == 4 and helico.score >= UPGRADE_COST):
            helico.mxtank += 1
            helico.score -= UPGRADE_COST

        # #if (c == 3 and helico.hospital >= LIVE_COST):
        #     helico.lives += 1
        #     helico.score -= LIVE_COST

 
    # def process_helicopter(self, helico):
    #     x, y = helico.x, helico.y               # Получаем координаты вертолёта

    #     if not self.check_bounds(x, y):         # Проверяем, что координаты в пределах карты
    # #     return
        
    # # cell_type = self.cells[x][y]

    # if cell_type == 2:  # Река (🌊)
    #     
    #         helico.tank = helico.mxtank           # Пополняем бак до максимума
    #         print("💧 Бак пополнен у реки!")

    # elif cell_type == 5:  # Огонь (🔥)
    #     
    #     if helico.tank > 0:                       # Тушим огонь, если в баке есть вода
    #         self.cells[x][y] = 0                  # Заменяем огонь на пустое поле (🟩)
    #         helico.tank -= 1                      # Уменьшаем запас воды
    #         print("🔥 Огонь потушен!")
    #     else:
    #         print("❌ Недостаточно воды для тушения!")

    # elif cell_type == 4:                          # Upgrade-shop (🧊)
    #     
    #     print("🛒 Вы в магазине апгрейдов!")      # Здесь можно добавить логику апгрейдов

    # elif cell_type == 3:                          # Госпиталь (🧭)
    #     
    #     print("⚕️ Вы в госпитале!")               # Логика лечения/восстановления