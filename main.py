a = int(input("Enter the number: "))

def rec(n, num):
    if n > num:
        return 0
    print(n)
    rec(n + 1, num)
print(rec(1, a))