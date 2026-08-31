import random #librari te gatshem per random
import string #librari te gatshem per string

colors = ['yellow', 'blue', 'green','purple', 'black', 'grey','pink', 'red', 'white']
shapes = ['Ellipse', 'Diamond', 'Triangle','square', 'hexagon', 'rectangle','oval']

print('Welcome to Password Generator!')

while True:
    color = random.choice(colors) #bone random variablen color me ato vlerat qe e kemi ne variabel
    shape = random.choice(shapes) #bone random prej variables shapes krejt vlerat dhe perzije
    number = random.randrange(0, 100) #perzije prej 0 deri 100 vlerat color dhe shapes  
    special_char = random.choice(string.punctuation) #perdore karaktera te gatshem (!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~.)

    password = color + shape + str(number) + special_char #kombino dhe bashko variablat
    print('Your new password is: %s' % password)

    response = input('Would you like another password? Type y or n: ')

    if response == 'n':
       break
 

#Testo te programi Python (IDLE-SHELL)
import turtle
t=turtle.Turtle()
t.forward(200)
"""""
#ushtrimi2_two lines
import turtle
t = turtle.Turtle()
t.right(90)
t.forward(100)
t.left(90)
t.backward(100)

#ushtrimi3_goto_function
import turtle
t = turtle.Turtle()
t.goto(100,100)

#ushtrimi4_polygons
import turtle
t = turtle.Turtle()
t.fd(100)   #perpara
t.rt(90)    #djathtas
t.fd(100)   #perpara
t.rt(90)    #djathtas
t.fd(100)   #perpara
t.rt(90)    #djathtas
t.fd(100)   #perpara

#ushtrimi5_circle
import turtle
t = turtle.Turtle()
t.circle(60)

#ushtrimi6_dot(rreth te mbushur)
import turtle
t = turtle.Turtle()
t.dot(20)

#ushtrimi7_bgcolor
import turtle
t = turtle.Turtle()
turtle.bgcolor('blue')

#ushtrimi8_triangle
import turtle
t = turtle.Turtle()
t.begin_fill()
t.fd(100)
t.lt(120)
t.fd(100)
t.lt(120)
t.fd(100)
t.end_fill()

#ushtrimi9_orange_circle
import turtle
t = turtle.Turtle()
t.pencolor("purple")
t.fillcolor("orange")
t.pensize(10)
t.speed(9)
t.begin_fill()
t.circle(90)
t.end_fill()

#ushtrimi10_inline_orange_circle
import turtle
t = turtle.Turtle()
t.pen(pencolor="purple", fillcolor="orange", pensize=10, speed=9)
t.begin_fill()
t.circle(90)
t.end_fill()

#ushtrimi11_penUp_penDown
import turtle
t = turtle.Turtle()
t.fd(100)
t.rt(90)
t.penup()
t.fd(100)
t.rt(90)
t.pendown()
t.fd(100)
t.rt(90)
t.penup()
t.fd(100)
t.pendown()

#ushtrimi12_octagon
import turtle
t = turtle.Turtle()
t.pensize(5)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)
t.forward(100)
t.left(45)

#ushtrimi13_star
import turtle
t = turtle.Turtle()
t.pensize(5)
t.forward(200)
t.left(144)
t.forward(200)
t.left(144)
t.forward(200)
t.left(144)
t.forward(200)
t.left(144)
t.forward(200)

"""
