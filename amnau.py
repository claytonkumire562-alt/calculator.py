from tkinter import *
import math
import tkinter.messagebox

# ===== MAIN WINDOW =====
root = Tk()
root.title("Scientific Calculator")
root.configure(bg="black")
root.geometry("350x520")
root.resizable(False, False)

calc = Frame(root, bg="black")
calc.pack()

# ===== CALCULATOR LOGIC =====
class Calc:
    def __init__(self):
        self.total = 0
        self.current = ""
        self.input_value = True
        self.check_sum = False
        self.op = ""

    def display(self, value):
        txtDisplay.delete(0, END)
        txtDisplay.insert(0, value)

    def numberEnter(self, num):
        if self.input_value:
            self.current = str(num)
            self.input_value = False
        else:
            self.current += str(num)
        self.display(self.current)

    def operation(self, op):
        self.current = float(self.current)
        self.total = self.current
        self.input_value = True
        self.op = op

    def sum_of_total(self):
        self.current = float(self.current)
        if self.op == "add":
            self.total += self.current
        elif self.op == "sub":
            self.total -= self.current
        elif self.op == "multi":
            self.total *= self.current
        elif self.op == "divide":
            self.total /= self.current

        self.display(self.total)
        self.input_value = True

    def Clear_Entry(self):
        self.current = "0"
        self.display(0)
        self.input_value = True

    def mathPM(self):
        self.current = str(-float(txtDisplay.get()))
        self.display(self.current)

    # ===== SCIENTIFIC =====
    def pi(self): self.display(math.pi)
    def sin(self): self.display(math.sin(math.radians(float(txtDisplay.get()))))
    def cos(self): self.display(math.cos(math.radians(float(txtDisplay.get()))))
    def tan(self): self.display(math.tan(math.radians(float(txtDisplay.get()))))
    def sinh(self): self.display(math.sinh(float(txtDisplay.get())))
    def cosh(self): self.display(math.cosh(float(txtDisplay.get())))
    def tanh(self): self.display(math.tanh(float(txtDisplay.get())))

added_value = Calc()

# ===== DISPLAY =====
txtDisplay = Entry(calc,
                  font=('Helvetica', 24, 'bold'),
                  bg='black',
                  fg='white',
                  bd=0,
                  insertbackground='white',
                  justify=RIGHT)
txtDisplay.grid(row=0, column=0, columnspan=4, pady=20, ipady=10)
txtDisplay.insert(0, "0")

# ===== BUTTON STYLE =====
def btn(text, row, col, cmd=None, bg="#333", fg="white"):
    Button(calc,
           text=text,
           command=cmd,
           font=('Helvetica', 14, 'bold'),
           bg=bg,
           fg=fg,
           bd=0,
           width=5,
           height=2)\
        .grid(row=row, column=col, padx=5, pady=5)

# ===== TOP ROW =====
btn("Rand", 1, 0)
btn("sinh", 1, 1, added_value.sinh)
btn("cosh", 1, 2, added_value.cosh)
btn("tanh", 1, 3, added_value.tanh)

# ===== SECOND ROW =====
btn("π", 2, 0, added_value.pi)
btn("Rad", 2, 1)
btn("C", 2, 2, added_value.Clear_Entry)
btn("÷", 2, 3, lambda: added_value.operation("divide"), bg="orange")

# ===== NUMBERS =====
numbers = [
    ('7',3,0),('8',3,1),('9',3,2),
    ('4',4,0),('5',4,1),('6',4,2),
    ('1',5,0),('2',5,1),('3',5,2),
    ('0',6,1)
]

for (text, r, c) in numbers:
    btn(text, r, c, lambda x=text: added_value.numberEnter(x))

# ===== OPERATORS =====
btn("×", 3, 3, lambda: added_value.operation("multi"), bg="orange")
btn("-", 4, 3, lambda: added_value.operation("sub"), bg="orange")
btn("+", 5, 3, lambda: added_value.operation("add"), bg="orange")
btn("=", 6, 3, added_value.sum_of_total, bg="orange")

# ===== EXTRA =====
btn("+/-", 6, 0, added_value.mathPM)
btn(".", 6, 2, lambda: added_value.numberEnter("."))

# ===== MENU =====
def iExit():
    if tkinter.messagebox.askyesno("Calculator", "Exit?"):
        root.destroy()

menubar = Menu(root)
filemenu = Menu(menubar, tearoff=0)
filemenu.add_command(label="Exit", command=iExit)
menubar.add_cascade(label="File", menu=filemenu)

root.config(menu=menubar)

root.mainloop()