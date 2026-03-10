def write(line):
    with open('text.txt','a',encoding='utf-8') as file:
        file.writelines(line)
        file.writelines("\n")
def read():
    cv=[]
    with open('text.txt','r',encoding='utf-8') as file:
        read=file.readlines()
        for i in read:
            cv.append(i.strip())
    return cv

