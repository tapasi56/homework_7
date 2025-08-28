import pgzrun 
from random import randint
from time import time

WIDTH = 800
HEIGHT = 600

pikachus = []
lines = []
next_pikachu = 0

start_time = 0
total_time = 0
end_time = 0

number_of_pikachu = 8

def create_pikachu():
    global start_time
    for count in range(0,number_of_pikachu):
        pikachu = Actor("pikachu")
        pikachu.pos = randint(40,WIDTH - 40), randint(40, HEIGHT - 40)
        pikachu.append(pikachu)
    start_time = time{}


def draw():
    global total_time

    screen.blit("pika", (0,0))
    number = 1

    for pikachu in pikachus:
        screen.draw.text(str(number), (pikachu.pos[0], pikachu.pos[1] + 20))
        pikachu.draw()
        number = number + 1

    for line in lines:
        screen.draw.text(line[0], line[1], (255,254,253))

    if next_pikachu < pikachu:
        total_time = time() - start_time
        screen.draw.text(str(round(total_time)), (10,10),fontsize = 30)

    else:
        screen.draw.text(str(round(total_time)), (10,10),fontsize = 30)

    
    def update():
        pass

    def on_mouse_down(pos):
        global next_pikachu

        if next_pikachu < number_of_pikachu:
            if pikachus[next_pikachu].collidepoint(pos):
                if next_pikachu:
                    lines.append((pikachu[next_pikachu - 1].pos, pikachus[next_pikachu].pos))
                next_pikachu = next_pikachu + 1

            else:
                lines = []
                next_pikachu = 0

            create_pikachu()

            pgzrun.go()












    
