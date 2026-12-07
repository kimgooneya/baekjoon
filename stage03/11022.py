case_count = int(input())
case_arr = []
for n in range(case_count):
    c = list(map(int, input().split()))
    case_arr.append(c)

for n in range(case_count):
    v = case_arr[n]
    print(f"Case #{n+1}: {v[0]} + {v[1]} = {v[0] + v[1]}")