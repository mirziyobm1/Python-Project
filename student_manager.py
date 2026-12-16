a = []

def qosh():
    b = input("O'quvchi ismi: ")
    c = int(input("Baho: "))

    d = {
        "ism": b,
        "baho": c
    }

    a.append(d)
    print("O'quvchi qo'shildi!")

def kor():
    for i in a:
        print("Ism:", i["ism"])
        print("Baho:", i["baho"])

def qidir():
    b = input("Qidirilayotgan ism: ")

    for i in a:
        if i["ism"] == b:
            print("Topildi:", i)
            return

    print("Topilmadi!")

def ochir():
    b = input("O'chiriladigan ism: ")

    for i in a:
        if i["ism"] == b:
            a.remove(i)
            print("O'chirildi!")
            return

    print("Topilmadi!")

def ortacha():
    if len(a) == 0:
        print("Ro'yxat bo'sh!")
        return

    b = 0

    for i in a:
        b += i["baho"]

    print("O'rtacha baho:", b / len(a))

while True:
    print("\n===== STUDENT MANAGER =====")
    print("1. O'quvchi qo'shish")
    print("2. O'quvchilarni ko'rish")
    print("3. O'quvchini qidirish")
    print("4. O'quvchini o'chirish")
    print("5. O'rtacha baho")
    print("6. Chiqish")

    c = input("Tanlang: ")

    if c == "1":
        qosh()
    elif c == "2":
        kor()
    elif c == "3":
        qidir()
    elif c == "4":
        ochir()
    elif c == "5":
        ortacha()
    elif c == "6":
        break
    else:
        print("Noto'g'ri tanlov!")
