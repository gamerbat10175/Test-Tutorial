from tkinter import *


#widgets = GUI elements: buttons,textboxes,labels,images
#wubdiws = serves as a container to hold or contain these widgets

#window = Tk() #instnatiate an instance of a window
#window.geometry("420x420")
#window.title("My stomach hurts")

#icon = PhotoImage(file='21855289.jpg')
#window.iconphoto(True, icon)
#window.config(background="red")



#window.mainloop() #place window on computer screen, listen for events

#--------------------------------------------------------------------
#label
# window = Tk()

# photo = PhotoImage(file='madara.png')
# label = Label(window,
#               text="hello world",
#               font=('Arial',40,'bold'), 
#               fg='#00FF00',
#               bg='black',
#               relief=RAISED,
#               bd=10,
#               padx=20,
#               pady=20,
#               image=photo,
#               compound='bottom')
# label.pack()
# #label.place(x=100,y=100) #does something at pack but w/ coordinates


# window.mainloop()

#---------------------------------------------------------------

#BUTTONS
# count = 0
# def click():
#     global count
#     count+=1
#     print(count)

# window = Tk()
# photo = PhotoImage(file="madara.png")

# button = Button(window,
#                 text="click me!",
#                 command=click,
#                 font =("Comic Sans",30),
#                 fg="#00FF00",
#                 bg="black",
#                 activeforeground="#00FF00",
#                 activebackground="black",
#                 state=ACTIVE,
#                 image=photo,
#                 compound='top')
# button.pack()

# window.mainloop()


#-----------------------------------------------------------------

#entry widget = textbox that accepts a single line of user inoput

# def submit():
#     username = entry.get()
#     print("Hello " + username)
#     #entry.config(state=DISABLED)

# def delete():
#     entry.delete(0,END)

# def backspace():
#     entry.delete(len(entry.get())-1, END)

# window = Tk()

# entry = Entry(window,
#               font=("Arial",50),
#               fg="#00FF00",
#               bg="black",
#               show="*")
# #entry.insert(0,'Spongebob')
# entry.pack(side=LEFT)

# submit_button = Button(window,text="submit",command=submit )
# submit_button.pack(side=RIGHT)

# delete_button = Button(window, text="delete", command=delete)
# delete_button.pack(side=RIGHT)

# backspace_button = Button(window, text="backspace", command=backspace)
# backspace_button.pack(side=RIGHT)

# window.mainloop()


#--------------------------------------------------------------------
#CHECKBUTTONS

# def display():
#     if(x.get()==1):
#         print("You agree!")
#     else:
#         print("You don't agree :(")

# window = Tk()

# x = IntVar()
# photo=PhotoImage(file='madara.png',height=100,width=100)

# check_button = Checkbutton(window,
#                            text="I agree to something",
#                            variable=x,
#                            onvalue=1,
#                            offvalue=0,
#                            command=display,
#                            font=('Arial',20),
#                            fg='#00FF00',
#                            bg='black',
#                            activeforeground='#00FF00',
#                            activebackground='black',
#                            padx=25,
#                            pady=10,
#                            image=photo,
#                            compound='left')
# check_button.pack()

# window.mainloop()

#-----------------------------------------------------------------------

food = ["pizza","hamburger","hotdog"]

window = Tk()
pizzaImage= PhotoImage(file='madara.png',)
x= IntVar()
foodImages = [pizzaImage]

for index in range(len(food)):
    radiobutton = Radiobutton(window,
                              text=food[index],#adds text to radio buttons
                              variable=x,#groups radiobutton with variable
                              value=index,
                              padx=25,
                              font = ("Impact",25),
                              image= pizzaImage,#adds image to radiobutton
                              compound = 'left',
                              indicatoron=0,
                              width=375
                              )#assigns each radiobutton a different value
    radiobutton.pack(anchor=W)

window.mainloop()