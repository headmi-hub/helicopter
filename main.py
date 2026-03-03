
#🟩 🟦 🧱 🧯🧲🧭🧰🧊


from map import Map
import time
import os

TICK_SLEEP = 0.05
TREE_UPDATE = 10



tmp = Map(20, 10)
#tmp.print_map()
tmp.generate_forest(3, 10)
tmp.generate_river(10)
tmp.generate_river(10)


tick = 1

while True:
    os.system("clear")
    print("TICK", tick)
    tmp.print_map()
    tick += 1
    time.sleep(TICK_SLEEP)
    if (tick % TREE_UPDATE == 0):
        tmp.generate_tree()

#tmp.cells [1] [1] = 1
#tmp.cells [2] [2] = 2
#tmp.cells [3] [3] = 3
#tmp.cells [4] [4] = 4

#if (tmp.check_bouds(2, 3)):
#    print("yes")
tmp.print_map()












#from map import Map
#import time
#import os

#TICK_SLEEP = 5

#tmp = Map(20, 10)
#tmp.generate_forest(3, 15)
#tmp.generate_river(10)
#tmp.generate_river(20)
#tmp.generate_river(8)

#tmp.cells [1] [1] = 1
#tmp.cells [2] [2] = 2
#tmp.cells [3] [3] = 3
#tmp.cells [4] [4] = 4

#if (tmp.check_bouds(2, 3)):
    #print("yes")
#tmp.print_map()


