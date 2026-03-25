
#🟩 🟦 🧱 🧲🧯🧭🧰🧊 🌧🔥🌊 🛢⚡🏥🚁🌲❌💧⚕️☁️❄️⚡️  🌠❌

import time
import os
import json
from map import Map
from helicopter import Helicopter as Helico
from pynput import keyboard
from clouds import Clouds

TICK_SLEEP = 0.1
TREE_UPDATE = 50
FIRE_UPDATE = 60
CLOUDS_UPDATE = 100
MAP_W, MAP_H = 20, 10
w, h = MAP_W, MAP_H

field = Map(MAP_W, MAP_H)
field.generate_forest(3, 10)
field.generate_river(10)
field.generate_river(10)
field.generate_upgrade_shop()
field.generate_hospital()
field.clouds = Clouds(w, h)

helico = Helico(MAP_W, MAP_H)
MOVES = {'w': (-1, 0), 'd': (0, 1), 's': (1, 0), 'a': (0, -1)}

def clear_screen():
    """Кросс‑платформенная очистка экрана."""
    os.system('cls' if os.name == 'nt' else 'clear')

def process_key(key):
    global helico, field
    try:
        c = key.char.lower()
        if c in MOVES:
            dx, dy = MOVES[c]
            helico.move(dx, dy)
        elif c == 'v':
            # Сохранение
            data = {
                'helicopter': helico.export_data(),
                'clouds': field.clouds.export_data(),
                'field': field.export_data()
            }
            with open('level.json', 'w', encoding='utf-8') as lvl:
                json.dump(data, lvl, indent=4)
            print("Игра сохранена!")
        elif c == 'g':
            # Загрузка
            try:
                with open('level.json', 'r', encoding='utf-8') as lvl:
                    data = json.load(lvl)
                helico.import_data(data['helicopter'])
                field.clouds.import_data(data['clouds'])
                field.import_data(data['field'])
                print("Игра загружена!")
            except FileNotFoundError:
                print("Файл сохранения не найден!")
            except Exception as e:
                print(f"Ошибка загрузки: {e}")
        elif c == 'q':
            print("Выход из игры...")
            exit(0)
    except AttributeError:
        # Игнорируем специальные клавиши (Ctrl, Alt и т. д.)
        pass

listener = keyboard.Listener(on_release=process_key)
listener.start()

tick = 1

try:
    while True:
        clear_screen()
        field.process_helicopter(helico, field.clouds, game_over=False)
        helico.print_stats()
        field.print_map(helico)
        print("TICK", tick)
        tick += 1
        time.sleep(TICK_SLEEP)

        if tick % TREE_UPDATE == 0:
            field.generate_tree()
        if tick % FIRE_UPDATE == 0:
            field.update_fires()
        if tick % CLOUDS_UPDATE == 0:
            field.clouds.update()
except KeyboardInterrupt:
    print("\nИгра прервана пользователем.")
finally:
    listener.stop()
















#_______________________________________________________________________________________________________________________________
# import time
# import os
# import json
# from map import Map
# from helicopter import Helicopter as Helico
# from pynput import keyboard
# from clouds import Clouds
# import json

# TICK_SLEEP = 0.1
# TREE_UPDATE = 50
# FIRE_UPDATE = 60
# CLOUDS_UPDATE = 100
# MAP_W, MAP_H = 20, 10
# w = MAP_W
# h = MAP_H

# field = Map(MAP_W, MAP_H)
# field.generate_forest(3, 10)
# field.generate_river(10)
# field.generate_river(10)
# field.generate_upgrade_shop()
# field.generate_hospital()
# field.clouds = Clouds(w, h)

# helico = Helico(MAP_W, MAP_H)
# MOVES = {'w': (-1, 0), 'd': (0, 1), 's': (1, 0), 'a': (0, -1)}
# # v - save g - load
# def process_key(key):
#     global helico
#     c = key.char.lower()
#     if c in MOVES.keys():
#         dx, dy = MOVES[c]#[0], MOVES[c][1]
#         helico.move(dx, dy)
#     if c == 'v':
#         data = {'helicopter': helico.export_data(), 'clouds': clouds.export_data(), 'field': field.export_data()}
#         with open('level.json', 'w', encoding='utf-8') as lvl:
#             json.dump(data, lvl, indent=4)
# listener = keyboard.Listener(
#     on_press=None,
#     on_release=process_key,)
# listener.start()

# tick = 1

# while True:
#     os.system("clear")
#     #print("TICK", tick)
#     field.process_helicopter(helico, field.clouds, game_over= False)
#     helico.print_stats()
#     field.print_map(helico)
#     print("TICK", tick)
#     tick += 1
#     # print(helico.x, helico.y)
#     time.sleep(TICK_SLEEP)
#     if (tick % TREE_UPDATE == 0):
#         field.generate_tree()
#     if (tick % FIRE_UPDATE == 0):
#         field.update_fires()
#     if (tick % CLOUDS_UPDATE == 0):
#         field.clouds.update()
