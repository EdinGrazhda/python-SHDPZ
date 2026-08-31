'''
Një funksion është një grup deklaratash të lidhura që kryejnë një detyrë specifike. 
Ndërsa programi ynë bëhet më i madh, funksionet e bëjnë kodin më të organizuar dhe më të menaxhueshëm. 
Për më tepër, funksionet shmangin përsëritjen dhe e bëjnë kodin të ripërdorshëm.
Funksionet janë njësi të vogla kodi që zakonisht kthejnë një vlerë. 
Ne mund të përcaktojmë funksionet në python duke përdorur fjalën kyçe def . 
Duhet të shkruajmë emrin e funksionit dhe më pas të përcaktojmë kodin që do të ekzekutohet kur të thirret funksioni.
'''
#deklarimi i funksioneve ne python
def my_function():
    print('Hello from my first function')

my_function() #thirrja e funksionit
print("")
'''Një parametër është ndryshorja e renditur brenda kllapave në përkufizimin e funksionit.
Një argument është një vlerë që i dërgohet funksionit kur thirret.
Në shembullin e mëposhtëm përcaktuam një funksion me variablin "name" brenda kllapave. 
Kjo variabël do të përdoret nga funksioni dhe paraqet parametrin e funksionit.'''
#parameters_arguments
def my_function(name):
    print(name + ' is a friend of Gent')

my_function('John') #vlera John vendoset te parametri name
my_function('Michael') #vlera Michael vendoset te parametri name
print("")
'''
This function says hi to a person
with the provided message
'''
def hi(name, msg):
    print('Hello', name + ', ' + msg)

hi('Drin', 'Morning there!') #vlera e pare shkon per parametrin e pare, e dyta shkon per te dyten
print("")
#Calling function with argument only
#hi('Gent')#Nëse përpiqemi të thërrasim funksionin me një numër të ndryshëm argumentesh, interpretuesi do të ankohet. Më poshtë është një thirrje për këtë funksion me një dhe pa argumente së bashku me mesazhet e tyre përkatëse të gabimit.
#Calling function with no arguments
#hi()
#sum numbers:
def sum_numbers(num1, num2):
    print(num1 + num2)

sum_numbers(5, 5)
print("")
#sum user input:
def add(a, b):
    sum = a + b
    return sum

a = int(input('Enter first number:'))
b = int(input('Enter second number:'))
result = add(a,b)
print('Result = ', result)
print("")
'''
Tani, le të bëjmë një funksion që do të shfaqë në konsolë emrin e përdoruesit sa herë që përdoruesi dëshiron:
Për ta bërë këtë, do të na duhet të pyesim përdoruesin për emrin e tij/saj dhe të ruajmë vlerën që përdoruesi shkruan në një variabël. 
Gjithashtu duhet të pyesim përdoruesin se sa herë ai/ajo dëshiron të tregojë emrin e tij/saj në tastierë dhe ta ruajë vlerën në një variabël tjetër.
Brenda funksionit do të përdorim një cikli for për të shfaqur në tastierë emrin që përdoruesi ka shkruar, sa herë të dojë. 
Vlera përfundimtare e ciklit for do të jetë vlera e numrit të herëve që përdoruesi ka dashur që emri i tij/saj të përsëritet.
'''
#repeat name :
def repeat_name(name, num):
    for i in range(0, num):
        print(name, ' ')
        
name = input('Please give your name:')
n = input('How many times do you want to see your name?')
n = int(n)
repeat_name(name, n)
print("")
#min,max i vlerave:

x=max(5,10,1,43,50)
print("Numri max eshte:",x)
print("")
z=min(3,2,1,0,5)
print("Numri min eshte:",z)







