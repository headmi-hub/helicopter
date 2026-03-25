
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
field.generate_forest(3, 10)
field.generate_river(10)
field.generate_river(10)
field.generate_upgrade_shop()
#field.print_map()

helico = Helico(MAP_W, MAP_H)
MOVES = {'w': (-1, 0), 'd': (0, 1), 's': (1, 0), 'a': (0, -1)}
# def on_press(key, injected):
#     try:
#         print('alphanumeric key {} pressed; it was {}'.format(
#             key.char, 'faked' if injected else 'not faked'))
#     except AttributeError:
#         print('special key {} pressed'.format(
#             key))

def process_key(key):
    global helico
    c = key.char.lower()
    if c in MOVES.keys():
        dx, dy = MOVES[c][0], MOVES[c][1]
        helico.move(dx, dy)
    #    print('ookkk')
    #print(key)
    #if key.char == 'a' or key.char =='A':
    #    print('cool')
    # print('{} released; it was {}'.format(
    #     key, 'faked' if injected else 'not faked'))
    # if key == keyboard.Key.esc:
    #     # Stop listener
    #     return False

# # Collect events until released (это пока не нужно!!!)
# with keyboard.Listener(
#         on_press=on_press,
#         on_release=on_release) as listener:
#     listener.join()

# ...or, in a non-blocking fashion:
listener = keyboard.Listener(
    on_press=None,
    on_release=process_key,)
listener.start()

tick = 1

while True:
    os.system("clear")
    print("TICK", tick)
    field.process_helicopter(helico)
    helico.print_stats()
    field.print_map(helico)
    tick += 1
    # print(helico.x, helico.y)
    time.sleep(TICK_SLEEP)
    if (tick % TREE_UPDATE == 0):
        field.generate_tree()
    if (tick % FIRE_UPDATE == 0):
        field.update_fires()

#tmp.cells [1] [1] = 1
#tmp.cells [2] [2] = 2
#tmp.cells [3] [3] = 3
#tmp.cells [4] [4] = 4