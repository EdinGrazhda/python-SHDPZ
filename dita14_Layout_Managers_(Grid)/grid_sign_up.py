from tkinter import Tk, Label, Entry, W, E, Button

# root window
root = Tk()
root.geometry("300x170")
root.title('Sign up')
root.resizable(0, 0)

# configure the grid
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=4)

#column,row(kolonat dhe rreshtat ne cilen pozite te vendosen ne kete rast label-in)
#padx & pady( Mbushje e jashtme):Këto opsione përdoren për të specifikuar mbushjet horizontale dhe vertikale të jashtme.
#ipadx dhe ipady( Mbushje e brendshme):Këto opsione përdoren për të përcaktuar mbushjet e brendshme horizontale dhe vertikale.
#sticky(Përdoret për të specifikuar se në cilin drejtim dëshirojmë që miniaplikacioni të ngecë kur qeliza është më e madhe se miniaplikacioni.)Values that we can use are: N,E,S,W,NE,NW,SE & SW.
'''
Nëse përdorim vlerën NE, widget-i do të pozicionohet në këndin e sipërm djathtas.

Nëse përdorim vlerën SE, widget-i do të pozicionohet në këndin e poshtëm djathtas.

Nëse përdorim vlerën NW, widget-i do të pozicionohet në këndin e sipërm majtas.

Nëse përdorim vlerën SW, widget-i do të pozicionohet në këndin e poshtëm majtas.
'''

# username
username_label = Label(root, text="Username:")
username_label.grid(column=0, row=0, sticky=W, padx=15, pady=10)

username_input = Entry(root, width=30)
username_input.grid(column=1, row=0, sticky=W, padx=15, pady=10)


#email
email_label = Label(root, text="Email:")
email_label.grid(column=0, row=1, sticky=W, padx=15, pady=10)

email_input = Entry(root, width=30)
email_input.grid(column=1, row=1, sticky=W, padx=15, pady=10)

# password
password_label = Label(root, text="Password:")
password_label.grid(column=0, row=2, sticky=W, padx=15, pady=10)

password_entry = Entry(root,  show="*", width=30)
password_entry.grid(column=1, row=2, sticky=W, padx=15, pady=10)

# sign up button
signup_button = Button(root, text="Sign up")
signup_button.grid(column=1, row=3, sticky=E, padx=15, pady=10)


root.mainloop()
