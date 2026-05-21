for i in range(int(input())):
    a = input()
    b = set(map(int,input().split()))
    print("YES" if ((67 in b) and (1 in b)) else "NO")