from utils import randcell
import os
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
        #nx, ny = dx + self.x, dy + self.y
        nx = self.x + dx                        # рассчитываем новую координату X
        ny = self.y + dy                        # рассчитываем новую координату Y
    
        if (nx >= 0 and ny >= 0 and nx < self.h and ny < self.w):
            self.x, self.y = nx, ny
        else:
            print(f"Нельзя переместиться в ({nx}, {ny}): выход за пределы поля {self.w}x{self.h}")

        
    def print_stats(self):   #f строки
         print(f'🧰 {self.tank}/{self.mxtank} | 🕋 {self.score} | 🧲 {self.lives}')

    
    def game_over(self):
          os.system('clear')
          print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
          print('_____________________________________')
          print('GAME OVER, yor score is', self.score)
          print('_____________________________________')
          print('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX')
          exit(0)


def export_data(self):
    return {'score': self.score, 'lives': self.lives, 'x': self.x, 'y': self.y, 'tank': self.tank, 'mxtank': self.mxtank}