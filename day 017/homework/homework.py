# davaleba 1.
t = input("enter text: ")
i= 0

while i < len(t):
    print(t)
    i += 1

# davaleba 2.

num = int(input("enter number: "))

while num != 0:
    print(num)
    if num > 0:
        num -= 1
    else:
        num += 1

print(0)

# davaleba 3.
text = input("enter text: ")
index = 0

while index < len(text):
    print(text[index])
    index += 1

# davaleba 4.


sul1 = 0

for i in range(10):
    num = int(input(f"enter number {i + 1}: "))
    sul1 += num

    if num > 0:
        sign = "dadebiti"
    elif num < 0:
        sign = "uaryofit"
    else:
        sign = "ara"

    parity = "miuxedavad" if num % 2 == 0 else "miuxedavad aris"

    print(f"es ricxvi : {num} aris {sign} da {parity}")

print('sum of ricxvebi:', sul1)


# davaleba 5.

saidumlo = 42

while True:
    gamoicani = int(input("gamoicani ricxvi: "))

    if gamoicani > saidumlo:
        print("Too high")
    elif gamoicani < saidumlo:
        print("Too low")
    else:
        print("sagol lasha mas lomi xart.")