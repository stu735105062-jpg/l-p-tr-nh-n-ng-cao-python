from database import *
from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from datetime import *

connect()

selected_index = None

# --- BẢNG CHỌN NGÀY THÁNG NĂM TỰ CHẾ ---
def mo_lich():
    top = Toplevel(root)
    top.title("Chọn Deadline")
    top.geometry("300x280")
    top.resizable(False, False)
    
    header_frame = Frame(top)
    header_frame.pack(pady=10)
    
    Label(header_frame, text="Tháng:").pack(side=LEFT)
    month_cb = Combobox(header_frame, width=5, state="readonly")
    month_cb['values'] = [str(m) for m in range(1, 13)]
    month_cb.set(date.today().month)
    month_cb.pack(side=LEFT, padx=5)
    
    Label(header_frame, text="Năm:").pack(side=LEFT)
    year_cb = Combobox(header_frame, width=7, state="readonly")
    year_cb['values'] = [str(y) for y in range(2023, 2035)]
    year_cb.set(date.today().year)
    year_cb.pack(side=LEFT, padx=5)

    def stop_lich(ngay):
        m = int(month_cb.get())
        y = int(year_cb.get())
        selected_date = f"{ngay:02d}/{m:02d}/{y}"
        deadline.set(selected_date)
        top.destroy()

    grid_frame = Frame(top)
    grid_frame.pack(padx=10, pady=5)

    for i in range(1, 32):
        r = (i-1) // 7
        c = (i-1) % 7
        Button(grid_frame, text=str(i), width=4, 
               command=lambda x=i: stop_lich(x)).grid(row=r, column=c, padx=2, pady=2)

# --- LOGIC ---
def add():
    if not task.get() or not deadline.get():
        messagebox.showwarning("Lỗi", "Vui lòng nhập tên việc và chọn ngày!")
        return
    line = task.get() + '-' + deadline.get() + '-' + status.get()
    write(line)
    show()
    task.set("")
    deadline.set("")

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
        if len(t) >= 3:
            if t[2] == "Hoàn thành": continue 
            try:
                d = datetime.strptime(t[1], "%d/%m/%Y").date()
                if d < today:
                    listbox.insert(END, "QUÁ HẠN: " + i)
            except: pass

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

# --- GIAO DIỆN CHÍNH ---
root = Tk()
root.title('Quản lý công việc Pro')
root.geometry("650x700")
root.configure(bg="#f0f0f0")

task = StringVar()
deadline = StringVar()
status = StringVar(value="Chưa hoàn thành")
loc_status = StringVar()

header = Label(root, text='QUẢN LÝ CÔNG VIỆC', font=('Segoe UI', 18, 'bold'))
header.pack(pady=20)

# Khung danh sách
list_frame = Frame(root)
list_frame.pack(padx=20, fill=BOTH, expand=True)
listbox = Listbox(list_frame, font=("Segoe UI", 11), height=10)
listbox.pack(side=LEFT, fill=BOTH, expand=True)
listbox.bind('<<ListboxSelect>>', chon)

# Khung nhập liệu
input_frame = LabelFrame(root, text=" Chi tiết công việc ", padding=10)
input_frame.pack(padx=20, pady=10, fill=X)

Label(input_frame, text='Tên việc:').grid(row=0, column=0, sticky=W)
Entry(input_frame, width=45, textvariable=task).grid(row=0, column=1, pady=5)

Label(input_frame, text='Hạn chót:').grid(row=1, column=0, sticky=W)
deadline_frame = Frame(input_frame)
deadline_frame.grid(row=1, column=1, sticky=W)
Entry(deadline_frame, width=35, textvariable=deadline, state="readonly").pack(side=LEFT, pady=5)
Button(deadline_frame, text="📅", width=4, command=mo_lich).pack(side=LEFT, padx=5)

Label(input_frame, text='Trạng thái:').grid(row=2, column=0, sticky=W)
status_box = Combobox(input_frame, width=43, textvariable=status, state="readonly")
status_box['values'] = ('Chưa hoàn thành', 'Đang làm', 'Hoàn thành')
status_box.grid(row=2, column=1, pady=5)

# --- KHUNG LỌC (ĐÃ THÊM LẠI) ---
filter_frame = Frame(root)
filter_frame.pack(padx=20, pady=10, fill=X)

Label(filter_frame, text='Lọc theo trạng thái:').pack(side=LEFT)
loc_box = Combobox(filter_frame, width=25, textvariable=loc_status, state="readonly")
loc_box['values'] = ('Chưa hoàn thành', 'Đang làm', 'Hoàn thành')
loc_box.pack(side=LEFT, padx=10)
Button(filter_frame, text='Lọc ngay', command=loc).pack(side=LEFT)

# Khung nút chức năng
btn_container = Frame(root)
btn_container.pack(pady=15)
funcs = [('Thêm', add), ('Xem', show), ('Sắp xếp', sap_xep), ('Sửa', sua), ('Xóa', xoa), ('Nhắc việc', nhac_viec)]
for txt, cmd in funcs:
    Button(btn_container, text=txt, command=cmd).pack(side=LEFT, padx=5)

show()
root.mainloop()