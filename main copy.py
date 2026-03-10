
#🟩 🟦 🧱 🧲🧯🧭🧰🧊 🌧🔥🌊 🛢⚡🏥🚁🌲💧❌⚕️

import time
import os
from map import Map
from helicopter import Helicopter as Helico
from pynput import keyboard

TICK_SLEEP = 0.05
TREE_UPDATE = 50
FIRE_UPDATE = 100
MAP_W, MAP_H = 20, 10

field = Map(MAP_W, MAP_H)
helico = Helico(MAP_W, MAP_H)
MOVES = {'w': (-1, 0), 'd': (0, 1), 's': (1, 0), 'a': (0, -1)}

# Флаг для выхода из игры
running = True

def on_press(key):
    global running, helico

    try:
        c = key.char.lower()
        if c in MOVES:
            dx, dy = MOVES[c]
            helico.move(dx, dy)
        elif c == 'q':  # Выход по нажатию 'q'
            running = False
    except AttributeError:
        # Обрабатываем специальные клавиши (стрелки и т. д.)
        if key == keyboard.Key.esc:
            running = False

# Создаём и запускаем слушатель клавиатуры
listener = keyboard.Listener(on_press=on_press)
listener.start()

tick = 1

print("Управление: W/A/S/D — движение, Q или ESC — выход")
time.sleep(2)  # Даём время на чтение инструкции

while running:
    os.system("clear")  # Для Windows используйте "cls"

    print("TICK", tick)
    field.process_helicopter(helico)
    print(f"Координаты: {helico.x}, {helico.y}")
    helico.print_stats()
    field.print_map(helico)

    tick += 1
    time.sleep(TICK_SLEEP)

    if tick % TREE_UPDATE == 0:
        field.generate_tree()

    if tick % FIRE_UPDATE == 0:
        field.update_fires()

# Завершаем работу слушателя
listener.stop()
listener.join()
print("Игра завершена!")


























# import time
# import os
# from map import Map
# from helicopter import Helicopter as Helico
# from pynput import keyboard
# #from pynput import keyboard

# TICK_SLEEP = 0.05
# TREE_UPDATE = 50
# FIRE_UPDATE = 100
# MAP_W, MAP_H = 20, 10

# field = Map(MAP_W, MAP_H)
# # field.generate_forest(3, 10)
# # field.generate_river(10)
# # field.generate_river(10)
# # field.generate_upgrade_shop()
# #field.print_map()

# helico = Helico(MAP_W, MAP_H)
# MOVES = {'w': (-1, 0), 'd': (0, 1), 's': (1, 0), 'a': (0, -1)}
# # def on_press(key, injected):
# #     try:
# #         print('alphanumeric key {} pressed; it was {}'.format(
# #             key.char, 'faked' if injected else 'not faked'))
# #     except AttributeError:
# #         print('special key {} pressed'.format(
# #             key))

# def process_key(key):
#     global helico
#     c = key.char.lower()
#     if c in MOVES.keys():
#         dx, dy = MOVES[c][0], MOVES[c][1]
#         helico.move(dx, dy)
#     #    print('ookkk')
#     #print(key)
#     #if key.char == 'a' or key.char =='A':
#     #    print('cool')
#     # print('{} released; it was {}'.format(
#     #     key, 'faked' if injected else 'not faked'))
#     # if key == keyboard.Key.esc:
#     #     # Stop listener
#     #     return False

# # # Collect events until released (это пока не нужно!!!)
# # with keyboard.Listener(
# #         on_press=on_press,
# #         on_release=on_release) as listener:
# #     listener.join()

# # ...or, in a non-blocking fashion:
# listener = keyboard.Listener(
#     on_press=None,
#     on_release=process_key,)
# listener.start()

# tick = 1

# while True:
#     os.system("clear")
#     print("TICK", tick)
#     field.process_helicopter(helico)
#     print(helico.x, helico.y)
#     helico.print_stats()
#     field.print_map(helico)
#     tick += 1
#     time.sleep(TICK_SLEEP)
#     if (tick % TREE_UPDATE == 0):
#         field.generate_tree()
#     if (tick % FIRE_UPDATE == 0):
#         field.update_fires()

# #tmp.cells [1] [1] = 1
# #tmp.cells [2] [2] = 2
# #tmp.cells [3] [3] = 3
# #tmp.cells [4] [4] = 4














# from utils import randbool
# from utils import randcell
# from utils import randcell2

# # 0 - поле
# # 1 - дерево
# # 2 - река
# # 3 - госпиталь
# # 4 - апгрейд-шоп
# # 5 - огонь

# CELL_TYPES = "🟩🌲🌊🏥🛒🔥"

# UPGRADE_COST = 500
# TREE_BONUS = 100
# LIVE_COST = 1000

# class Map:
#     def __init__(self, w, h):
#         self.w = w
#         self.h = h
#         self.cells = [[0 for i in range(w)] for j in range(h)]
#         self.generate_forest(3, 10)
#         self.generate_river(10)
#         self.generate_river(10)
#         self.generate_upgrade_shop()
#         self.generate_hospital()

#     def check_bounds(self, x, y):
#         if (x < 0 or y < 0 or x >= self.h or y >= self.w):
#             return False
#         return True

#     def print_map(self, helico):
#         print("🧱" * (self.w + 2))
#         for ri in range(self.h):
#             print("🧱", end="")
#             for ci in range(self.w):
#                 cell = self.cells[ri][ci]
#                 if (helico.x == ri and helico.y == ci):
#                     print("🚁", end="")
#                 elif (cell >= 0 and cell < len(CELL_TYPES)):
#                     print(CELL_TYPES[cell], end="")
#             print("🧱")
#         print("🧱" * (self.w + 2))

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

#     def generate_upgrade_shop(self):
#         c = randcell(self.w, self.h)
#         cx, cy = c[0], c[1]
#         self.cells[cx][cy] = 4

#     def generate_hospital(self):
#         while True:
#             c = randcell(self.w, self.h)
#             cx, cy = c[0], c[1]
#             if self.cells[cx][cy] == 0:  # нашли пустую клетку
#                 self.cells[cx][cy] = 3
#                 break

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

#     def process_helicopter(self, helico):
#         x, y = helico.x, helico.y
#         if not self.check_bounds(x, y):
#             return

#         cell_type = self.cells[x][y]

#         if cell_type == 2:  # Река (🌊)
#             helico.tank = helico.mxtank
#             print("💧 Бак пополнен у реки!")

#         elif cell_type == 5 and helico.tank > 0:  # Огонь (🔥)
#             helico.tank -= 1
#             helico.score += TREE_BONUS
#             self.cells[x][y] = 0  # заменяем огонь на пустое поле
#             print(f"🔥 Огонь потушен! +{TREE_BONUS} очков")

#         elif cell_type == 4 and helico.score >= UPGRADE_COST:  # Upgrade-shop (🛒)
#             helico.mxtank += 1
#             helico.score -= UPGRADE_COST
#             print(f"⚙️ Апгрейд бака! Новый объём: {helico.mxtank}")

#         elif cell_type == 3 and helico.score >= LIVE_COST:  # Госпиталь (🏥)
#             helico.lives += 1
#             helico.score -= LIVE_COST
#             print(f"⚕️ Жизнь восстановлена! Всего жизней: {helico.lives}")