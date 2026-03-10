from database import *
from tkinter import *
from datetime import *

def add():
    line = task.get() + '-' + deadline.get() + '-' + status.get()
    write(line)
    show()

def show():
    cv = read()
    listbox.delete(0, END)
    for i in cv:
        listbox.insert(END, i)

def sap_xep():
    cv = sorted(read())
    listbox.delete(0, END)
    for i in cv:
        listbox.insert(END, i)

# xoá công việc
def xoa():
    cv = read()
    index = listbox.curselection()
    if index:
        del cv[index[0]]
        f = open("text.txt","w")
        for i in cv:
            f.write(i + "\n")
        f.close()
        show()
# lọc trạng thái
def loc():
    cv = read()
    listbox.delete(0, END)
    for i in cv:
        t = i.split('-')
        if len(t) >= 3 and t[2] == loc_status.get():
            listbox.insert(END, i)

# nhắc việc quá hạn
def nhac_viec():
    cv = read()
    today = date.today()
    listbox.delete(0, END)
    for i in cv:
        t = i.split('-')
        if len(t) >= 2:
            d = datetime.strptime(t[1],"%d/%m/%Y").date()
            if d < today:
                listbox.insert(END,"QUA HAN: "+i)
root = Tk()

task = StringVar()
deadline = StringVar()
status = StringVar()
loc_status = StringVar()

root.title('quan ly cong viec')
root.minsize(height=500,width=500)

Label(root,text='ung dung quan ly cong viec',fg='red',
font=('cambria',16),width=25).grid(row=0)

listbox = Listbox(root,width=80,height=20)
listbox.grid(row=1,columnspan=2)

Label(root,text='ten cong viec').grid(row=2,column=0)
Entry(root,width=30,textvariable=task).grid(row=2,column=1)

Label(root,text='deadline (dd/mm/yyyy)').grid(row=3,column=0)
Entry(root,width=30,textvariable=deadline).grid(row=3,column=1)

Label(root,text='trang thai').grid(row=4,column=0)
Entry(root,width=30,textvariable=status).grid(row=4,column=1)

Label(root,text='loc trang thai').grid(row=5,column=0)
Entry(root,width=30,textvariable=loc_status).grid(row=5,column=1)

button = Frame(root)

Button(button,text='them',command=add).pack(side=LEFT)
Button(button,text='xem',command=show).pack(side=LEFT)
Button(button,text='sap xep',command=sap_xep).pack(side=LEFT)
Button(button,text='xoa',command=xoa).pack(side=LEFT)
Button(button,text='loc',command=loc).pack(side=LEFT)
Button(button,text='nhac viec',command=nhac_viec).pack(side=LEFT)
Button(button,text='thoat',command=root.quit).pack(side=LEFT)

button.grid(row=6,column=1)

root.mainloop()