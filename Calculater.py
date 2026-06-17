import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title(" Calculator ")
window.geometry("800x600")

def buttonclick(value):
    x = displayVar.get()
    displayVar.set(x+value)

def calculate():
    try:
         y = eval(displayVar.get())
         displayVar.set(y)
    except Exception as e:
        displayVar.set(e)
        displayVar.get()






displayVar = tk.StringVar()
display = ttk.Entry(window,textvariable=displayVar,font=("Arial",20),justify="right")
display.grid(row=0,column=0,columnspan=4,sticky="ewns",padx=5,pady=5)

#7
b7 = ttk.Button(window,text="7",command= lambda : buttonclick('7'))
b7.grid(row=1,column=0,padx=5,pady=5,stick="ewns")
#8
b8 = ttk.Button(window,text="8",command= lambda : buttonclick('8'))
b8.grid(row=1,column=1,padx=5,pady=5,stick="ewns")
#9
b9 = ttk.Button(window,text="9",command= lambda : buttonclick('9'))
b9.grid(row=1,column=2,padx=5,pady=5,stick="ewns")

# plus
b_plus = ttk.Button(window,text="+",command= lambda: buttonclick('+'))
b_plus.grid(row=1,column=3,padx=5,pady=5,stick="ewns")

#4
b4 = ttk.Button(window,text="4",command= lambda : buttonclick('4'))
b4.grid(row=2,column=0,padx=5,pady=5,stick="ewns")
#5
b5 = ttk.Button(window,text="5",command= lambda : buttonclick('5'))
b5.grid(row=2,column=1,padx=5,pady=5,stick="ewns")
#6
b6 = ttk.Button(window,text="6",command= lambda : buttonclick('6'))
b6.grid(row=2,column=2,padx=5,pady=5,stick="ewns")

# minus
b_minus = ttk.Button(window,text="-",command= lambda: buttonclick('-'))
b_minus.grid(row=2,column=3,padx=5,pady=5,stick="ewns")

#1
b1 = ttk.Button(window,text="1",command= lambda : buttonclick('1'))
b1.grid(row=3,column=0,padx=5,pady=5,stick="ewns")
#2
b2 = ttk.Button(window,text="2",command= lambda : buttonclick('2'))
b2.grid(row=3,column=1,padx=5,pady=5,stick="ewns")
#3
b3 = ttk.Button(window,text="3",command= lambda : buttonclick('3'))
b3.grid(row=3,column=2,padx=5,pady=5,stick="ewns")

# multiply
b_multi = ttk.Button(window,text="*",command= lambda: buttonclick('*'))
b_multi.grid(row=3,column=3,padx=5,pady=5,stick="ewns")

#0
b0 = ttk.Button(window,text="0",command= lambda : buttonclick('0'))
b0.grid(row=4,column=0,padx=5,pady=5,stick="ewns")

# equal t0
b_equal = ttk.Button(window,text="=",command= calculate)
b_equal.grid(row=4,column=1,padx=5,pady=5,stick="ewns")

# divide
b_divide = ttk.Button(window,text="/",command= lambda: buttonclick('/'))
b_divide.grid(row=4,column=2,padx=5,pady=5,stick="ewns")

# clear
b_clear = ttk.Button(window,text="C",command= lambda: displayVar.set(""))
b_clear.grid(row=4,column=3,padx=5,pady=5,stick="ewns")



for i in range(6):
    window.rowconfigure(i,weight=1)

for i in range(4):
    window.columnconfigure(i,weight=1)


window.mainloop()