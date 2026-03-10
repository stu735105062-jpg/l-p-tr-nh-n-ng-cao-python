from database import *
from tkinter import *
from tkinter.ttk import Combobox
from datetime import *

connect()

selected_index = None


def add():
    line = task.get() + '-' + deadline.get() + '-' + status.get()
    write(line)
    show()

    task.set("")
    deadline.set("")
    status.set("")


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


def xoa():
    global selected_index

    if selected_index != None:
        delete(selected_index)
        show()


def sua():
    global selected_index

    if selected_index != None:
        line = task.get() + '-' + deadline.get() + '-' + status.get()
        update(selected_index, line)
        show()


def loc():
    cv = read()
    listbox.delete(0, END)

    for i in cv:
        t = i.split('-')

        if len(t) >= 3 and t[2] == loc_status.get():
            listbox.insert(END, i)


def nhac_viec():
    cv = read()
    today = date.today()

    listbox.delete(0, END)

    for i in cv:
        t = i.split('-')

        if len(t) >= 2:
            d = datetime.strptime(t[1], "%d/%m/%Y").date()

            if d < today:
                listbox.insert(END, "QUÁ HẠN: " + i)


def chon(event):
    global selected_index

    index = listbox.curselection()

    if index:
        selected_index = index[0]

        data = listbox.get(selected_index)

        if data.startswith("QUÁ HẠN"):
            data = data.replace("QUÁ HẠN: ", "")

        t = data.split('-')

        if len(t) >= 3:
            task.set(t[0])
            deadline.set(t[1])
            status.set(t[2])


root = Tk()

task = StringVar()
deadline = StringVar()
status = StringVar()
loc_status = StringVar()

root.title('Quản lý công việc')
root.minsize(height=500, width=500)


Label(root,
      text='Ứng dụng quản lý công việc',
      fg='red',
      font=('cambria', 16),
      width=25).grid(row=0)


listbox = Listbox(root, width=80, height=20)
listbox.grid(row=1, columnspan=2)

listbox.bind('<<ListboxSelect>>', chon)


Label(root, text='Tên công việc').grid(row=2, column=0)
Entry(root, width=30, textvariable=task).grid(row=2, column=1)


Label(root, text='Deadline (dd/mm/yyyy)').grid(row=3, column=0)
Entry(root, width=30, textvariable=deadline).grid(row=3, column=1)


Label(root, text='Trạng thái').grid(row=4, column=0)

status_box = Combobox(root, width=27, textvariable=status, state="readonly")
status_box['values'] = ('Chưa hoàn thành', 'Đang làm', 'Hoàn thành')
status_box.grid(row=4, column=1)


# -------- khu lọc trạng thái --------

Label(root, text='Lọc trạng thái').grid(row=5, column=0)

loc_frame = Frame(root)
loc_frame.grid(row=5, column=1)

loc_box = Combobox(loc_frame, width=22, textvariable=loc_status, state="readonly")
loc_box['values'] = ('Chưa hoàn thành', 'Đang làm', 'Hoàn thành')
loc_box.pack(side=LEFT, padx=5)

Button(loc_frame,
       text='Lọc',
       bg="#4CAF50",
       fg="white",
       command=loc).pack(side=LEFT)


# -------- khu nút chức năng --------

button = Frame(root)

Button(button, text='Thêm', bg="#2196F3", fg="white", command=add).pack(side=LEFT, padx=3)
Button(button, text='Xem', bg="#607D8B", fg="white", command=show).pack(side=LEFT, padx=3)
Button(button, text='Sắp xếp', bg="#795548", fg="white", command=sap_xep).pack(side=LEFT, padx=3)
Button(button, text='Sửa', bg="#FFC107", command=sua).pack(side=LEFT, padx=3)
Button(button, text='Xóa', bg="#F44336", fg="white", command=xoa).pack(side=LEFT, padx=3)
Button(button, text='Nhắc việc', bg="#9C27B0", fg="white", command=nhac_viec).pack(side=LEFT, padx=3)
Button(button, text='Thoát', command=root.quit).pack(side=LEFT, padx=3)

button.grid(row=6, column=1)

show()

root.mainloop()