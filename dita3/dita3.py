"""
Contents:
●  Boolean expressions
●  Logical Operators
●  if / else / elif
●  User Input
"""
"""
Shprehjet Boolean: janë shprehje që janë ose të vërteta(true) ose të gabuara(false). 
Në shembujt e mëposhtëm, ne do të përdorim operatorin ==, i cili krahason dy produkte ose dy operandë 
për të parë nëse janë të barabartë (True) dhe nëse nuk janë të barabartë me False.

Operatori == është një nga operatorët krahasues:
 
x == y # x është e barabartë me y

x! = y # x nuk është e barabartë me y

x> y # x është më i madh se y

x <y # x është më i vogël se y

x> = y # x është më i madh ose i barabartë me y

x <= y # x është më i vogël ose i barabartë me y

x është y # x është e njëjtë me y

x nuk është y # x nuk është e njëjtë me y
"""
#Operatoret Boolean True and False
print(5==5) #True
print(5==6) #False
print("5"=="5")
print("B"=="B")

print("")
#kontrollo tipin me type
print (type(True)) #tregon cfare tipi eshte psh kete rast eshte True(dmth boolean)
print (type(int)) #tregon qe eshte tipi i te dhenave si p.sh int-integer
print(type(float))
print(type(1))
print(type(1.5))
print(type("Prizren"))

# Operatoret logjike And,Or,Not
#And: duhet te jene te dy kushtet te sakta dhe do te jete True
x=20
y=20
z1=11
z2=11

print(x == y and z1 == z2)

x=10
y=20
z1=11
z2=11

print(x == y and z1 == z2)

b=4
print(b > 3 and b < 10)
print(b <5 or b >5) #vetem njera te jete e sakte do te jete True
print(b != 4) #operatori not-> a nuk eshte e barabart

age=22
print(age >20 and age !=22) #si eshte rezultati ?

#Një shembull tjetër që tregon se si mund të përdorim operatorin not :
movies =("Batman","Spiderman","Ironman")
print("Batman" in movies)
print("Superman" not in movies)
numrat=(5,6,7)
print(numrat)
#IF,IF-ELSE,ELIF
#IF
mosha=14
if mosha <17:
    print("NUK MUNDENI TE LLOGOHENI KETU!.")
    print("MUNDENI TE LLOGOHENI.")
#IF-ELSE
mosha1=16
if mosha < 14:
    print("NUK MUNDENI TE LLOGOHENU KETU!")
if mosha==14:
    print("blla")
else:
    print("U lloguat me sukses")
#ELIF-Ndonjëherë do të na duhet të testojmë më shumë se dy situata, në këtë rast, ne kemi nevojë për elif

mosha2=10
if mosha2 <=7 :
    print("The ticket for zoo is free!")
elif mosha2 <15:
    print("You have 50% discount on zoo ticket!")
elif mosha2 <=60:
    print("You have 10% discount on zoo ticket!")
else:
    print ("Pay the full price to enter the zoo!")

#User Input-Hyrja e perdoruesve

is_cold=input("is it cold outside? po/jo")
if is_cold=="po":
    print("Wear something to stay warm")
elif is_cold=="jo":
    print("Error 404 :(")
else:
    print("Shtype ose po ose jo")

#Ndonjëherë duhet të merremi me më shumë raste:

filmat=input("What city has been destroyed the most ? (Batman/Spiderman/Ironman)")
if filmat =="Batman":
    print("Good")
elif filmat =="Spiderman":
    print("Great")
else:
    print("Bad")
