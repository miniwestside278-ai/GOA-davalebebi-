def nums():
    start = int(input("Enter enter: "))
    stop = int(input("Enter enter: "))
    step = int(input("Enter : "))

    while start > stop or step < 0:
        print("bad numbers!")
        start = int(input("Enter : "))
        stop = int(input("Enter : "))
        step = int(input("Enter : "))

    while start <= stop:
        print(start)
        start += step

nums()