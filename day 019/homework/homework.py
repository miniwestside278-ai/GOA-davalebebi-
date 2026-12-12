# # davaleba 1.
# # def funqcia qmnis tviton funqcias da miutitebs rom funqciaa

# # davaleba 2.

def check_number(num):
    if num%2==0:
        print("luwia")
    else:
        print("kentia")

check_number(int(input("enter your number :")))


# davaleba 3.
def sum_of_digits():
    num=58392
    sum=0
    while num>0:
        digit=num%10
        sum+=digit
        num//=10

    print("sum of digits is:",sum)


# davaleba 4.



def divisible_numbers():
    amwams = 1
    datvla = 0

    while amwams <= 200:
        if amwams % 3 == 0 and amwams % 5 == 0:
            datvla += 1
        amwams += 1

    print("raodenoba:", datvla)

divisible_numbers()


# davaleba 5.

def even_digit_char():
    name="hello,my name is Ben,and my last name is Dover"
    index=0

while index<len(name):
    if index%2==0:
        print(name[index])
    index+=1

even_digit_char()

