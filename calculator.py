
from tkinter import *
import re

def get_digit(digit):

   current = result_label['text']
   new = current + str(digit)
   result_label.config(text=new)

def clear():
    result_label.config(text='')

def backspace():
   current= result_label['text']
   result_label.config(text=current[:-1])
   
def get_operator(op):
    current = result_label['text']
    
    if not current and op == '-':
        result_label.config(text='-')
        return

    if not current:
        return 

    if current[-1] in "+-*/" and op in "+-*/":
        result_label.config(text=current[:-1] + op)
        return

    if op == '%':
        if current[-1].isdigit() and not current.endswith('%'):
            result_label.config(text=current + '%')
            
        return

    result_label.config(text=current + op)
history = []
def show_history():
    if not history:
        history_window = Toplevel(root)
        history_window.title("History")
        history_window.geometry("300x200")
        history_window.configure(bg="black")

        Label(history_window, text="No History Yet", bg="black", fg="red",
              font=('verdana', 14, 'bold')).pack(pady=20)
        return
    
    history_window = Toplevel(root)
    history_window.title("History")
    history_window.geometry("300x400")
    history_window.configure(bg="black")

    Label(history_window, text="Calculation History", bg="black", fg="yellow",
          font=('verdana', 14, 'bold')).pack(pady=10)

    canvas = Canvas(history_window, bg="black")
    scrollbar = Scrollbar(history_window, orient="vertical", command=canvas.yview)
    scroll_frame = Frame(canvas, bg="black")

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for item in history[::-1]:
        Label(scroll_frame, text=item, bg="black", fg="white",
              font=('verdana', 12)).pack(anchor="w", padx=10, pady=2)

def get_result():
    expression = result_label['text']
    try:
        
        expression = re.sub(r'\b0+(\d)', r'\1', expression)

        expression = re.sub(r'(\d+)%(\d+)', r'(\1*(\2/100))', expression)

        expression = re.sub(r'(\d+)%', r'(\1/100)', expression)

        value = eval(expression)

        formatted_value = "{:.2f}".format(value)

        result_label.config(text=formatted_value)

        history.append(expression + " = " + formatted_value)

    except Exception as e:
        result_label.config(text='Error')
        
def get_decimaldigit():
    current = result_label['text']
    if not current:
        result_label.config(text="0.")
    else:
        import re
        parts = re.split(r'[+\-*/]', current)
        last_num = parts[-1] if parts else current
        if "." not in last_num:   
            result_label.config(text=current + ".")


            
root=Tk()
root.title("Calculator")
root.geometry('350x600')
root.resizable(True,True)
root.configure(background='black')


result_label=Label(root,text='',bg='black',fg='cyan',justify='right',anchor='e')
result_label.grid(row=0,column=0,pady=(50,25),columnspan=100,sticky='w')
result_label.config(font=('verdana',30,'bold'))

for i in range(6):
    root.rowconfigure(i, weight=1)
for j in range(4):
    root.columnconfigure(j, weight=1)


btn7 = Button(root,text='7',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(7))
btn7.grid(row=2,column=0,sticky='nsew')
btn7.config(font=('verdana',14,'bold'))

btn8 = Button(root,text='8',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(8))
btn8.grid(row=2,column=1,sticky='nsew')
btn8.config(font=('verdana',14,'bold'))

btn9 = Button(root,text='9',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(9))
btn9.grid(row=2,column=2,sticky='nsew')
btn9.config(font=('verdana',14,'bold'))

btn_add = Button(root,text='+',bg='Grey',fg = 'White',width='6',height='3',command=lambda:get_operator('+'))
btn_add.grid(row=1,column=3,sticky='nsew')
btn_add.config(font=('verdana',14,'bold'))

btn4 = Button(root,text='4',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(4))
btn4.grid(row=3,column=0,sticky='nsew')
btn4.config(font=('verdana',14,'bold'))

btn5 = Button(root,text='5',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(5))
btn5.grid(row=3,column=1,sticky='nsew')
btn5.config(font=('verdana',14,'bold'))

btn6 = Button(root,text='6',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(6))
btn6.grid(row=3,column=2,sticky='nsew')
btn6.config(font=('verdana',14,'bold'))

btn_subtract = Button(root,text='-',bg='Grey',fg = 'White',width='6',height='3',command=lambda:get_operator('-'))
btn_subtract.grid(row=2,column=3,sticky='nsew')
btn_subtract.config(font=('verdana',14,'bold'))

btn1 = Button(root,text='1',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(1))
btn1.grid(row=4,column=0,sticky='nsew')
btn1.config(font=('verdana',14,'bold'))

btn2 = Button(root,text='2',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(2))
btn2.grid(row=4,column=1,sticky='nsew')
btn2.config(font=('verdana',14,'bold'))

btn3 = Button(root,text='3',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(3))
btn3.grid(row=4,column=2,sticky='nsew')
btn3.config(font=('verdana',14,'bold'))

btn_multiply = Button(root,text='x',bg='Grey',fg = 'White',width='6',height='3',command=lambda:get_operator('*'))
btn_multiply.grid(row=3,column=3,sticky='nsew')
btn_multiply.config(font=('verdana',14,'bold'))

btn0 = Button(root,text='0',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit(0))
btn0.grid(row=5,column=0,sticky='nsew')
btn0.config(font=('verdana',14,'bold'))


btn00 = Button(root,text='00',bg='darkcyan',fg = 'White',width='6',height='3',command=lambda:get_digit('00'))
btn00.grid(row=5,column=1,sticky='nsew')
btn00.config(font=('verdana',14,'bold'))


btn_dot = Button(root,text='.',bg='darkcyan',fg = 'white',width='6',height='3',command=get_decimaldigit)
btn_dot.grid(row=5,column=2,sticky='nsew')
btn_dot.config(font=('verdana',14,'bold'))

btn_Equal = Button(root,text='=',bg='grey',fg = 'White',width='6',height='3',command = get_result)
btn_Equal.grid(row=1,column=1,sticky='nsew')
btn_Equal.config(font=('verdana',14,'bold'))

btn_AC = Button(root,text='AC',bg='grey',fg = 'White',width='6',height='3',command=lambda:clear())
btn_AC.grid(row=1,column=2,sticky='nsew')
btn_AC.config(font=('verdana',14,'bold'))

btn_Divide = Button(root,text='/',bg='Grey',fg = 'White',width='6',height='3',command=lambda:get_operator('/'))
btn_Divide.grid(row=4,column=3,sticky='nsew')
btn_Divide.config(font=('verdana',14,'bold'))

btn_backspace = Button(root,text='⌫',bg='darkblue',fg ='white',width='6',height='3',command=backspace)
btn_backspace.grid(row=1,column=0,sticky='nsew')
btn_backspace.config(font=('verdana',14,'bold'))

btn_percentage = Button(root,text='%',bg='dark grey',fg='blue',width=6,height=3,command=lambda:get_operator('%'))
btn_percentage.grid(row=5,column=3,sticky='nsew')       
btn_percentage.config(font=('verdana',14,'bold'))

btn_history = Button(root, text="🕘 History", bg="teal", fg="white",
width=8, height=1, command=show_history)
btn_history.place(relx=1.0, x=-5, y=5, anchor="ne")  
btn_history.config(font=('verdana', 10, 'bold'))


def on_key_press(event):
    char = event.char
    keysym = event.keysym

    if char.isdigit():
        get_digit(char)
    elif char in '+-*/.%':
        get_operator(char)
    elif char == '.':
        get_decimaldigit()
    elif keysym == 'Return':
        get_result()
    elif keysym == 'BackSpace':
        backspace()
    elif keysym == 'Escape':
        clear()
root.bind('<Key>', on_key_press)

root.mainloop()
