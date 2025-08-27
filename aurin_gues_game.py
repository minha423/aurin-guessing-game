import tkinter
import math
import tkinter.messagebox
import random

root = tkinter.Tk()
root.minsize(350, 260)
root.title('Guess the number game')

number = random.randint(1, 20)
def check_number():
    guess = text_guess.get()
    guess = int(guess)
    if guess == number:
        tkinter.messagebox.showinfo('good', 'Good job!')
    elif guess > 20:
        tkinter.messagebox.showinfo('too high', 'The number is from 1 to 20')
    elif guess <= 0:
        tkinter.messagebox.showinfo('too low', 'The number is from 1 to 20')
    elif guess < number:
        tkinter.messagebox.showinfo('low', 'Your guess is too low. Try higher.')
    else:
        tkinter.messagebox.showinfo('high', 'Your guess is too high. Try lower.')

def button_confirm():
    a = text_name.get()
    tkinter.messagebox.showinfo('name', 'Well ' + a + ', I am thinking of a number from 1 to 20.')

# name
label = tkinter.Label(root, text="Welcome to our game!")
label.pack()
label_name = tkinter.Label(root, text="What's your name?")
label_name.place(x=10, y=60)
text_name = tkinter.Entry(root, width=20)
text_name.place(x=10, y=90)

btnOK = tkinter.Button(root, text="OK", command = button_confirm)
btnOK.place(x=200, y=90, height=28)

# input
label_guess = tkinter.Label(root, text='Take a guess:')
label_guess.place(x=10, y=150)
text_guess = tkinter.Entry(root, width=10)
text_guess.place(x=90, y=150)
btnCheck = tkinter.Button(root, text='Guess', command = check_number)
btnCheck.place(x=200, y=150, width=45, height=28)

root.mainloop()
