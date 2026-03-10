import sqlite3

# tạo database và bảng
def connect():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS congviec(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT,
        deadline TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


# thêm công việc
def write(line):
    t = line.split('-')

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute(
        "INSERT INTO congviec(task,deadline,status) VALUES(?,?,?)",
        (t[0], t[1], t[2])
    )

    conn.commit()
    conn.close()


# đọc tất cả công việc
def read():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT task,deadline,status FROM congviec")
    data = c.fetchall()

    conn.close()

    cv = []
    for i in data:
        cv.append(i[0] + "-" + i[1] + "-" + i[2])

    return cv


# xoá công việc theo index
def delete(index):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT id FROM congviec")
    data = c.fetchall()

    if index < len(data):
        id = data[index][0]
        c.execute("DELETE FROM congviec WHERE id=?", (id,))

    conn.commit()
    conn.close()


# sửa công việc
def update(index, line):
    t = line.split('-')

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT id FROM congviec")
    data = c.fetchall()

    if index < len(data):
        id = data[index][0]

        c.execute("""
        UPDATE congviec
        SET task=?, deadline=?, status=?
        WHERE id=?
        """, (t[0], t[1], t[2], id))

    conn.commit()
    conn.close()