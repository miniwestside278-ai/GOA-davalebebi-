# while loop-ი იმეორებს კოდს მანამ, სანამ პირობა True არის
# როცა პირობა False გახდება, loop მთავრდება.


# 2.
i=0
name = input("Enter name: ")
num = int(input("Enter number: "))
while i < num:
    print(name)
    i = i + 1 
# 3.
i=1
num = int(input('enter number: '))
if num >= 0:
    while i <= num:
        print(i)
        i += 1
# 4.
i=1
number = int(input("Enter number: "))
while i <= 10:
    print(f"{number} x {i} = {number * i}")
    i += 1
# 5.
biletebi = 50

while biletebi > 0:
    print(f"darchenili biletebi: {biletebi}")
    raodeboba= int(input("tamdeni bileti ginda? "))

    if raodeboba < 1 or raodeboba > 5:
        print("maqsimumi 5 biletis yidva SHEGIZLIA!")
    elif raodeboba > biletebi:
        print(f"mxolod {biletebi} bileti darcha!")
    else:
        biletebi -= raodeboba
        print(f"gayiduli {raodeboba} biletebi!{biletebi}")

print("yvela bileti gaiyida!")