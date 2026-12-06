# n = len("hello world")
# x = "hello world"[4] + ' hello' ("string slicing")

# 1.





number = int(input("შეიყვანეთ რიცხვი: : "))

i = 0
sul= 0

while i < number:
    number = int(input(f"შეიყვანეთ რიცხვი{i + 1}: "))
    sul += number
    i += 1

sashualo = sul / number    
print("საშუალო:", sashualo)


# 2.
sul1 = int(input("Enter number: "))

sul = 0

while sul <= sul1:
    teqsti = input("Enter string: ")
    sul += len(teqsti)
    print(f"სულ  {sul}")

print("lasha mas lomebis mefe xart!")



# 3.

a = int(input("Enter number: "))
b = input("enter sityva: ")

if a < 1 or a > len(b):
    print("cudi ricxvi!")
else:
    print(b[a - 1])


# 4.
num1= int(input("shemoiyvanet ricxvi qurdulad : "))
num2= int(input("shemoiyvanet ricxvi qurdulad : "))

lomi=(num1 +num2)

print(f"lasha maswi lomia qurdulad:{lomi}")



ricxvi= int(input("sheiyvane ricxvi qurdulad: "))
sityva= "hello world"

if ricxvi < 0 or ricxvi >= len(sityva):
    print("ara metqi biwo!")
else:
    print(sityva[ricxvi])

