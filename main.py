from tkinter import *

win = Tk()
win.geometry("400x400")
win.title("Password")
win.configure(bg="#b0a9a9")

label = Label(text="Enter your password",bg="#b0a9a9",font=("Arial"))
password_entry = Entry(font=("Arial",14))
PasswordStreanghtLable = Label(bg="#b0a9a9",font=("Arial"))
def PasswordSecurity():
    global PasswordStreanghtLable
    password = password_entry.get()
    
    if len(password) <= 5:
        PasswordStreanghtLable.configure(fg="#eb4034",text="Weak Password")
    
    elif len(password) >= 6 and len(password) <=8:
        PasswordStreanghtLable.configure(fg="#FFFF00",text="Medium Password")
    
    elif len(password) > 8 and len(password) <=12:
        PasswordStreanghtLable.configure(fg="#09FF00",text="Strong Password")
    
    elif len(password) >12:
        PasswordStreanghtLable.configure(fg="#0E8112",text="Very Strong Password")
    
    else:
        PasswordStreanghtLable.configure(text="")


button = Button(text="Check",command=PasswordSecurity,font=("Arial",12))


label.place(x=95,y=20)
password_entry.place(x=90,y=50)
PasswordStreanghtLable.place(x=95,y=80)
button.place(x=170,y=120)
win.mainloop()