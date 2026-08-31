"""
Loop-et në python përdoren kur duam të përsërisim të njëjtin 
kod disa herë (njësoj si me gjuhët e tjera të programimit).

For loop do të përsëritet përmes secilit element në një listë ose çdo vlerë në objektin që i është transmetuar. 
Emri i ndryshores i futur pas "for" në ciklin for do të jetë emri i elementit që tërhiqet nga lista e përcaktuar pas pjesës "in" të ciklit.
"""
programming_languages=["Python","Java","PHP"]
for x in programming_languages:
    print(x)
"""
The range() Function:
Për të kaluar nëpër një grup kodesh një numër të caktuar herë, ne mund të përdorim funksionin range().

Funksioni range() kthen një sekuencë numrash, duke filluar nga 0 si parazgjedhje, 
dhe rritet per 1 (sipas parazgjedhjes) dhe përfundon në një numër të caktuar.
"""
print("")
for count in range(6):
    print (count)

print("")
for count in range(1,5): #ketu del prej 1->Starti dhe 4->Finish sepse behet -1
    print (count)
"""
Counter in range(x,y):
Nëse funksioni range() ndiqet nga dy numra brenda kllapave, 
kjo do të thotë se numri i parë do të jetë vlera fillestare dhe numri i dytë do të jetë vlera përfundimtare. 
Pra, lop do të ekzekutohet për "të gjithë numrat nga numri i parë në një më pak se numri i dytë". 
Pra, vargu (1, 4) nënkupton numrat 1, 2 dhe 3 - por jo 4.

Këtu është një shembull se si mund të printojmë "Shkolla Dixhitale - është më e mira!!!" fjali 10 herë
"""
for counter in range (1,11): 
    print("Digital school - is the best!!!")

print("")
for x in range (2,8):
    print(x)
    
#numri 2->start,numri 20->perfundimi,numri 3->rrite per 3
print("")#kjo eshte per new line kur behet run kodi
for x in range(2,20,2):
    print(x)

print("")
a=["Prizren","Prishtine","Lipjan",6]
for x in a:
    print(x)

print("")
for x in "Prizren":#Ne mund të printojmë çdo shkronjë të një vargu duke përdorur një cikli for, si kjo:
    print (x)

print("")
b=['Prizren','Prishtine','Lipjan','Gjakove','Peje']
for x in b:
    print(x)
    if x == 'Lipjan':
        break #kur plotesohet kushti e nderpren loop-en

"""
While Loop:Perserite derisa:
Cikli while në Python përdoret për të përsëritur mbi një bllok kodi për sa kohë që shprehja e testit është e vërtetë.
"""
print("")
i = 1 #deklarimi i variables
while i < 5: #while-loop-(derisa)
    print(i)
    i = i + 1 #vleren rrite per nje 

print("")
i = 1 
while i < 5 :
    print(i)
    if i == 3 : 
        break
    i+=1

print("qekjo")
i = 0 
while i < 6 :
    i += 1 
    if i == 3 :
        continue
    print(i)

print("")
i = 1 
while i < 6 :
    print (i)
    i +=1
else:
    print("i is no longer less than 6 ") #pse ?

print("")
count = 0
while counter < 3 :
    print("Inside the loop")
    counter = counter +  1
else:
    print("Inside ELSE")#pse ?