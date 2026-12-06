total = int(input())
num = int(input())
sum = 0
for n in range(num):
    t = list(map(int, input().split()))
    sum += t[0] * t[1]

if sum == total:
    print("Yes")
else:
    print("No")