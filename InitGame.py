import curses
import random
import time
stdscr = curses.initscr()


curses.noecho()
curses.cbreak()
stdscr.keypad(True)
stdscr.nodelay(True)

maxL = curses.LINES - 1
maxC = curses.COLS - 1
world = []
player_l = player_c = 0
Food = []
score = 0
Enemy = []

def random_place():
    a = random.randint(0,maxL)
    b = random.randint(0,maxC)
    while world[a][b] != " ":
        a = random.randint(0,maxL)
        b = random.randint(0,maxC)
    return a,b


def in_range(num,min,max):
    if num > max:
        return max
    if num < min:
        return min
    return num

def init():
    global player_l,player_c
    for i in range(-1,maxL+1):
        world.append([])
        for j in range(-1,maxC+1):
            world[i].append (" " if random.random() > 0.11 else ("."))
    for i in range(10):
        enemyL,enemyC = random_place()
        Enemy.append((enemyL,enemyC))

    for i in range(10):
        foodL,foodC = random_place()
        foodA = random.randint(1,1000)
        Food.append((foodL,foodC,foodA))
    player_c,player_l = random_place()



def draw():
    for i in range(maxL):
        for j in range(maxC):

            stdscr.addch(i , j , world[i][j])
    stdscr.addstr(1,1,f"score:{score}")

    for food in Food:
        fl,fc,fa = food
        stdscr.addch(fl,fc,"🍩")

    for enemy in Enemy:
        global enemyL , enemyC
        enemyL , enemyC = enemy
        stdscr.addch(enemyL,enemyC,"👿")
    stdscr.addch(player_l,player_c,"👾")
    stdscr.refresh()


def EnemyMove():
    global playing
    for enemy in range(len(Enemy)):
        li,clo = Enemy[enemy]
        if random.random()>0.9:
            if li > player_l:
                li -= 1
            elif clo > player_c:
                clo -= 1
            elif li < player_l:
                li += 1
            elif clo < player_c:
                clo +=1
            li = in_range(li,0,maxL-1)
            clo = in_range(clo,0,maxC-1)
            Enemy[enemy] = (li,clo)
        if li == player_l and clo == player_c:
            stdscr.addstr(maxC//2,maxL//2,"HA HA YOU DIED!")
            stdscr.refresh()
            time.sleep(4)
            playing = False






def move(c):
    global player_c,player_l
    if c == "a"  and world[player_l][player_c-1] != ".":
        player_c -=1
    elif c == "d" and world[player_l][player_c+1] != ".":
        player_c +=1
    elif c == "s" and world[player_l+1][player_c] != ".":
        player_l += 1
    elif c == "w" and world[player_l-1][player_c] != ".":
        player_l -= 1
    player_l = in_range(player_l,0,maxL-1)
    player_c = in_range(player_c,0,maxC-1)

def check_food():
    global score
    for food in range(len( Food)):
        fl,fc,fa = Food[food]
        if  fl == player_l and fc == player_c:
            score += 2
            newFoodL ,newFoodC = random_place()
            newFoodA = random.randint(1000,10000)
            Food[food] = (newFoodL,newFoodC,newFoodA)



init()
playing = True
while playing:
    try:
        c = stdscr.getkey()
    except:
        c = ""
    if c in ["a","s","d","w"]:
        move(c)
    elif c == "q":
        playing = False
    global enemyL,enemyC
    EnemyMove()
    check_food()
    time.sleep(0.04)

    draw()



stdscr.getkey()
stdscr.clear()
stdscr.refresh()
