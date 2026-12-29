def sum_numbers(n):
    if n < 0:
        print("arxar lomi,lasha maswia marto lomi")
    else:
        total = 0
        i = 1
        while i <= n:
            total += i
            i += 1
        print(total)


n = int(input("enter number: "))
sum_numbers(n)
