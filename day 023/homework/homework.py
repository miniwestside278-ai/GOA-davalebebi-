# 1. პარამეტრები და არგუმენტები
# პარამეტრი არის ცვლადი, რომელსაც ფუნქციის შექმნისას ფრჩხილებში ვწერთ.
# არგუმენტი არის კონკრეტული მნიშვნელობა, რომელსაც ფუნქციის გამოძახებისას ვაწვდით.
# მაგ: def hello(name) -> name პარამეტრია, hello("Ana") -> "Ana" არგუმენტია.
# input-ს ხშირად ფუნქციისთვის მიწოდებულ მონაცემს ეძახიან.
# (ეს არ არის იგივე, რაც input() ფუნქცია, რომელიც მომხმარებელს ტექსტს აკრეფინებს.)

# 2. Default მნიშვნელობა
# ეს არის პარამეტრის წინასწარ მითითებული მნიშვნელობა: def hello(name="World").
# თუ გამოძახებისას არგუმენტს არ გადავცემთ, გამოიყენება default მნიშვნელობა,
# თუ გადავცემთ, ჩვენი არგუმენტი ჩაანაცვლებს მას.
# default-იანი პარამეტრები უნდა ეწეროს უ-default-ო პარამეტრების შემდეგ.

# 3. Global და local ცვლადები
# Global ცვლადი იქმნება ფუნქციის გარეთ და მისი წაკითხვა ყველგან შეიძლება.
# Local ცვლადი იქმნება ფუნქციის შიგნით და მხოლოდ იქ არსებობს.
# თუ ფუნქციის შიგნიდან global ცვლადისთვის ახალი მნიშვნელობის მინიჭება გვინდა,
# უნდა გამოვიყენოთ სიტყვა global.



def greet(name="World"):
    print(f"Hello, {name}!")


def count(number):
    i = 0
    while i <= number:
        if i < number:
            print(i, end=", ")
        else:
            print(i)
        i += 1



def rectangle_info(width, height):
    area = width * height
    perimeter = 2 * (width + height)
    print(f"ფართობი: {area}")
    print(f"პერიმეტრი: {perimeter}")


def check_number(number, min_value, max_value):
    if min_value <= number <= max_value:
        print(f"{number} არის {min_value}-სა და {max_value}-ს შორის")
    else:
        print(f"{number} არ არის {min_value}-სა და {max_value}-ს შორის")

    if number % 2 == 0:
        print(f"{number} ლუწია")
    else:
        print(f"{number} კენტია")



def countdown(start, step):
    if step <= 0:
        print("step unda iyos 0-ze meti")
        return

    while start >= 0:
        if start - step >= 0:
            print(start, end=", ")
        else:
            print(start)
        start -= step



greet()
greet("Luka")
count(5)
rectangle_info(4, 3)
check_number(7, 1, 10)
countdown(10, 2)