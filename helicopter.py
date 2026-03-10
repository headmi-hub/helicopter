from utils import randcell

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
       self.lives = 2
       
    def move(self, dx, dy):
        #nx, ny = dx + self.x, dy + self.y
        nx = self.x + dx                        # рассчитываем новую координату X
        ny = self.y + dy                        # рассчитываем новую координату Y
    
        if (nx >= 0 and ny >= 0 and nx < self.h and ny < self.w):
            self.x, self.y = nx, ny
        else:
            print(f"Нельзя переместиться в ({nx}, {ny}): выход за пределы поля {self.w}x{self.h}")

    # def print_stats(self):
    #     print('🧰 ', self.tank, '/', self.mxtank, sep='', and=' | ')
    #     print('🕋', self.score)
    
    # def print_stats(self):
    #     print('🧰', self.tank, '/', self.mxtank, '|', '🕋', self.score, sep='')
        
    def print_stats(self):   #f строки
         print(f'🧰 {self.tank}/{self.mxtank} | 🕋 {self.score} | 🧲 {self.lives}')
         
        

    #def print_stats(self):
    #    print('🧰 ' + str(self.tank) + '/' + str(self.mxtank) + ' | 🕋 ' + str(self.score))
        
        #print('TANK', self.tank, '/', )

# class Helicopter:
#     def __init__(self, x, y, width, height):
#         self.x = x
#         self.y = y
#         self.w = width                    # ширина поля
#         self.h = height                   # высота поля

#     def move(self, dx, dy):
#         nx = self.x + dx                  # рассчитываем новую координату X
#         ny = self.y + dy                  # рассчитываем новую координату Y

#                                           # проверяем, что новые координаты в пределах поля
#         if nx >= 0 and ny >= 0 and nx < self.w and ny < self.h:
#             self.x, self.y = nx, ny       # обновляем позицию
#         else:
#             print("Движение за пределы поля запрещено!")