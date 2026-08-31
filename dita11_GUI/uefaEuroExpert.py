"""
    1.Manipulimi i skedarëve
    2.Leximi i të dhënave nga një skedar
    3.Shkrimi i të dhënave në një skedar
    4.Logjika e aplikacionit
"""
from tkinter import Tk, simpledialog, messagebox  #Python Tkinter-GUI (Graphical User Interface) që na lejon të krijojmë aplikacione GUI

def get_events():
    list_events = [] #do të ruhen të dhënat.
    with open('uefa_euro_results.txt') as file:                                 
         for line in file:
             line = line.rstrip('\n')#Për të ruajtur të dhënat e një rreshti brenda variablit të linjës,heq karakterin e linjës së re.
             current_event = line.split('/')
             list_events.append(current_event)
    return list_events
             
def write_to_file(year, countries, score):
     with open('uefa_euro_results.txt', 'a') as file:
         file.write('\n' + year + '/' + countries + '/' + score)

root = Tk()
root.withdraw()

events = get_events()

query_year = simpledialog.askstring('Year', 'Type the year:')
knowAnswer = False

for event in events:
    event_year = event[0]  
    if query_year == event_year:
        knowAnswer = True
        countries = event[1]
        score = event[2]        
        messagebox.showinfo('Answer', 'The score of euro ' + event_year + ' was ' + countries + ': '  + score)
        break

if knowAnswer == False:
    new_countries = simpledialog.askstring('Teach me','I don\'t know! Who were the finalist in euro ' + query_year + '?')                
    new_score = simpledialog.askstring('Score','What was the score ?')
    write_to_file(query_year, new_countries, new_score)



