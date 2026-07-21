from turtle import *
pensize(3)
def sun():
    color('yellow')
    begin_fill()
    for i in range(18):
            forward(35)
            left(100)
    end_fill()
def move(x,y):
    penup()
    goto(x,y)
    pendown()
def ship():
    color('black','white')
    begin_fill()
    pensize(2)
    forward(50)
    left(180-45)
    forward(70)
    left(180-45)
    forward(50)
    end_fill()
    color('dark brown') 
    begin_fill()
    pensize(2)
    forward(30)
    right(90)
    forward(45)
    left(180-45)
    forward(50)
    left(180-135)
    forward(80)
    left(180-135)
    forward(50)
    left(180-45)
    forward(105)
    left(180)
    end_fill()

def znak():
    color('red')
    pensize(15)
    circle(70)
    color('black')
    penup()
    goto(-35,45)
    pendown()
    write("60", font = ('Arial', 50, 'normal'))

def pizza():
    color("black","orange")
    begin_fill()
    left(60)
    forward(80)
    right(108)
    forward(50)
    right(108)
    forward(80)
    end_fill()

def pepperoni():
    begin_fill()
    color("black","salmon")
    circle(5)
    end_fill()
# 

def okno(x,y):
    move(x,y)
    pensize(2)
    color('white','orange')
    begin_fill()
    for i in range(2):
        forward(10)
        left(90)
        forward(15)
        left(90)
    end_fill()
    pensize(1)
    forward(5)
    left(90)
    forward(15)
    penup()
    goto(x, 7.5 + y)
    right(90)
    pendown()
    forward(10)


def home():
    color('grey')
    move(-220,-50)
    begin_fill()
    for i in range(4):
        forward(85)
        if i % 2:
            forward(100)
        left(90)
    end_fill()
    for i in range(5):
        for j in range(3):
            okno(-210 + j * 25,-40 + i * 35)
def rect(x,y,col_fill,width):
    move(x,y)
    color(col_fill)
    begin_fill()
    for i in range(4):
        forward(width)
        right(90)
    end_fill()













    
