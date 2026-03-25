
from utils import randcell
import os
import datetime

class Helicopter:
    def __init__(self, w, h):
        rc = randcell(w, h)
        rx, ry = rc[0], rc[1]
        self.h = h
        self.w = w
        self.x = rx
        self.y = ry
        self.tank = 0
        self.mxtank = 1
        self.score = 0
        self.lives = 20

    def move(self, dx, dy):
        nx = self.x + dx  # рассчитываем новую координату X
        ny = self.y + dy  # рассчитываем новую координату Y

        # Исправленная проверка границ: nx по ширине (w), ny по высоте (h)
        if 0 <= nx < self.w and 0 <= ny < self.h:
            self.x, self.y = nx, ny
        else:
            # Логирование попытки выхода за границы
            self._log_boundary_attempt(nx, ny)

    def _log_boundary_attempt(self, nx, ny):
        """Вспомогательный метод для логирования попыток выхода за границы."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open('game_log.txt', 'a', encoding='utf-8') as log_file:
            log_file.write(f"[{timestamp}] Попытка перемещения в ({nx}, {ny}) — выход за пределы поля {self.w}x{self.h}\n")
        print(f"Нельзя переместиться в ({nx}, {ny}): выход за пределы поля {self.w}x{self.h}")

    def print_stats(self):
        print(f'🧰 {self.tank}/{self.mxtank} | 🕋 {self.score} | 🧲 {self.lives}')

    def game_over(self):
        self._clear_screen()
        print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
        print('_____________________________________')
        print(f'GAME OVER, your score is {self.score}')
        print('_____________________________________')
        print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')

    def _clear_screen(self):
        """Кросс‑платформенная очистка экрана."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def export_data(self):
        return {
            'score': self.score,
            'lives': self.lives,
            'x': self.x,
            'y': self.y,
            'tank': self.tank,
            'mxtank': self.mxtank
        }

    def import_data(self, data):
        """Импортирует состояние вертолёта из сохранённых данных."""
        self.score = data['score']
        self.lives = data['lives']
        self.x = data['x']
        self.y = data['y']
        self.tank = data['tank']
        self.mxtank = data['mxtank']



















#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# from utils import randcell
# import os
# class Helicopter:
#     def __init__(self, w, h):
#        rc = randcell(w, h)
#        rx, ry = rc[0], rc[1]
#        self.h = h
#        self.w = w
#        self.x = rx
#        self.y = ry
#        self.tank = 0
#        self.mxtank = 1
#        self.score = 0
#        self.lives = 20
       
#     def move(self, dx, dy):
#         #nx, ny = dx + self.x, dy + self.y
#         nx = self.x + dx                        # рассчитываем новую координату X
#         ny = self.y + dy                        # рассчитываем новую координату Y
    
#         if (nx >= 0 and ny >= 0 and nx < self.h and ny < self.w):
#             self.x, self.y = nx, ny
#         else:
#             print(f"Нельзя переместиться в ({nx}, {ny}): выход за пределы поля {self.w}x{self.h}")

        
#     def print_stats(self):   #f строки
#          print(f'🧰 {self.tank}/{self.mxtank} | 🕋 {self.score} | 🧲 {self.lives}')

    
#     def game_over(self):
#           os.system('clear')
#           print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
#           print('_____________________________________')
#           print('GAME OVER, yor score is', self.score)
#           print('_____________________________________')
#           print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
#           exit(0)


# def export_data(self):
#     return {'score': self.score, 'lives': self.lives, 'x': self.x, 'y': self.y, 'tank': self.tank, 'mxtank': self.mxtank}