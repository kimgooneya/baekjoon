result = []
while(1):
    v = list(map(int,input().split()))
    if v[0] == 0 & v[1] == 0: 
        break
    result.append(v[0] + v[1])

for v in result:
    print(v)