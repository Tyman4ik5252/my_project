from tkinter import *
from tkinter import Canvas
import random
from tkinter import messagebox



window = Tk()
window.title('Змейка')

WIDTH = 800
HEIGHT = 600
SEG_SIZE = 20
IN_GAME = True


c = Canvas(window, width = WIDTH, height = HEIGHT, bg = "#003300")
c.grid()

c.focus_set()



class Segment:
    def __init__(self,x,y):
        self.instance = c.create_rectangle(x,y,x+SEG_SIZE,y+SEG_SIZE, fill='white')

class Snake:
    def __init__(self,segments):
        self.segments = segments
        self.mapping = {"Down": (0,1), "Up": (0,-1), "Left": (-1,0),"Right": (1,0)}
        self.vector = self.mapping["Right"]
    def move(self):
        for index in range(len(self.segments)-1):
            segment = self.segments[index].instance
            x1,y1,x2,y2 = c.coords(self.segments[index+1].instance)
            c.coords(segment,x1,y1,x2,y2)
        x1,y1,x2,y2 = c.coords(self.segments[-2].instance)
        c.coords(self.segments[-1].instance,x1 + self.vector[0]*SEG_SIZE,
                 y1 + self.vector[1]*SEG_SIZE,x2 + self.vector[0]*SEG_SIZE,
                 y2 + self.vector[1]*SEG_SIZE)
    def add_segment(self):
         last_seg = c.coords(self.segments[0].instance)
         x = last_seg[2] - SEG_SIZE
         y = last_seg[3] - SEG_SIZE
         self.segments.insert(0, Segment(x, y))
         
    def change_direction(self, event):
        if event.keysym in self.mapping:
            self.vector = self.mapping[event.keysym]

    

def create_block():
    global BLOCK
    posx = SEG_SIZE * random.randint(1,(WIDTH-SEG_SIZE) // SEG_SIZE)
    posy = SEG_SIZE * random.randint(1,(HEIGHT-SEG_SIZE) // SEG_SIZE)
    BLOCK = c.create_oval(posx,posy,posx+SEG_SIZE,posy+SEG_SIZE,fill='red')
def main():
    global IN_GAME
    if IN_GAME:
        snake.move()
        head_coords = c.coords(snake.segments[-1].instance)
        x1,y1,x2,y2 = head_coords
        if x1 < 0 or x2 > WIDTH or y1 < 0 or y2 > HEIGHT:
            IN_GAME = False
        elif head_coords == c.coords(BLOCK):
            print('f')
            snake.add_segment()
            c.delete(BLOCK)
            create_block()
        else:
            for i in range(len(segments)-1):
                if c.coords(snake.segments[i].instance) == head_coords:
                            IN_GAME = False
        window.after(100,main)
    elif IN_GAME == False:
        end = messagebox.showinfo('Конец','Вы проиграли!')
    


segments = [Segment(SEG_SIZE, SEG_SIZE),
        Segment(SEG_SIZE * 2, SEG_SIZE),
        Segment(SEG_SIZE * 3, SEG_SIZE)]
snake = Snake(segments)
c.bind("<KeyPress>", snake.change_direction)





create_block()
main()



window.mainloop()

