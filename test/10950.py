repeat_count = int(input())
values = []
for i in range(repeat_count):
    temp = list(map(int, input().split()))
    values.append(temp)

for v in values:
    print(sum(v))