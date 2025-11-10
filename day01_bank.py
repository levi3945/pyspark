money = 152.3
name = input("What is your name? ")
def yue():
    print("----------------查询余额----------------")
    print(f"hi {name}Your balance is:", money)

def put(add):
    print("-----------------存款------------------")
    global money
    money += add
    print("Your balance is:", money)

def get(less):
    print("-----------------取款------------------")
    global money
    money -= less
    print("Your balance is:", money)

def esc():
    print("-----------------主菜单------------------")
    global i
    i = input("what you want do ?\n输入1：查询余额\n输入2：存款\n输入3：取款\n输入4：退出\n")

while True:
    esc()
    if i == "1":
        yue()
        continue
    elif i == "2":
        global  add
        add = int(input("How much do you want to put? "))
        put(add)
        continue
    elif i == "3":
        global less
        less = int(input("How much do you want to get? "))
        get(less)
        continue
    else:
        print("Bye")
        break
