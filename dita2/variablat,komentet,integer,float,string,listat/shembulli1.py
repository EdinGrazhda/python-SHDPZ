'''

1. Variable Name
2. Variable Surname
3. Print Variables
'''
'''
    Variablat:
    Çdo variabël ka një vlerë që përfaqëson informacionin e lidhur me atë variabël.
    Për të deklaruar një variabël, shënojmë me një emër dhe japim një vlerë.

    Këtu janë disa rregulla dhe konventa që duhet të ndjekim kur emërtojmë variabla:
    Variablat mund të përmbajnë shkronja, nënvizime, numra (_)
    Simbolet si -, /, #, ose @ nuk lejohen.
    Variablat nuk mund të fillojnë me një numër. Një variabël mund të quhet mesazh1 por jo 1mesazh
    Nuk lejohen hapësira.
    Shmangni fjalët kyçe që janë të rezervuara për shembullin e Python: “ print ”
    Emrat e variablave duhet të jenë të shkurtër, por shembuj përshkrues: variabli “ emri ” është më i mirë se ndryshorja “n” , ndryshorja “emri_mbiemri” është më i mirë se “n_sr” ose ndryshorja “gjatësia” është më e mirë se “gjatësia_personit”

    Python ka gjithsej 33 fjalë të rezervuara:
    and,del,from,None,True,as,elif,global,nonlocal,try,assert,else,if,not,while,break,except,import,or,with,class,False
    in,pass,yield,continue,finally,is,raise,def,from,lambda,return
    
'''
#komentim per rreshtin
'''komentim 
per 
shume 
rreshta
'''

emri = 'Kebir' #variable name
mbiemri = 'Cesko' #variable surname
mosha=27
print(emri, mbiemri) #print them
print(mbiemri)
print(mosha)

numri=5
x=2
a=numri+x
print(a)

#Tipet e te dhenave: Integer(numrat e plota) dhe Float(numrat me presje dhjetore) String(Tekst)
#Integer,Float,String
lunch_money=25 #deklarimi i variables
food=5
days=5
result_int=(lunch_money - food)
result_float=(lunch_money - food) / days
print(result_int)
print(result_float)

#Integer
x=int(1)    # rez 1
y=int(2.8)  #rez 2
z=int("3")  #rez 3
shtype_integer=(x,y,z)
print(shtype_integer)

#Float
x1=float(1) #rez 1.0
y2=float(2.8)   #rez 2.8
z3=float("3")   #rez 3.0
shtype_float=(x1,y2,z3)
print(shtype_float)

#String
emri="Shkolla "
mbiemri="Digjitale"
vendi=" Prizren"
kursi=emri+mbiemri+vendi
print(kursi)
length=len(kursi)#len-> numron sa karaktera ka ne variabel,i numron edhe hapsirat
print('Total jane ',length,'karaktere')

#Let’s have a different example with strings and custom variables :
score=100
message="Your score  is %s, try again!" # %s->per me thirr variablen p.sh score
print(message % score)

#Shembull: kombinimin e variablave me string
message='I love %s'
course1= 'code'
course2= 'scratch'
print(message % course1)
print(message % course2)
print(message % "Python")

#Listat
school_courses=['Code','Scratch','JavaScript','Wordpress','Html','Css','Python']
print(school_courses)
print(school_courses[6])#thirrja me pozicione[index],fillon numerimin prej 0 dmth 0,1,2,3..
message="I love %s"
print(message % school_courses[6])

