v = input().split()
h_m = list(map(int, v))

h = h_m[0]
m = h_m[1]
m -= 45
if m < 0 :
    h = h - 1
    m = 60 + m
    if h < 0 :
        h = 23

print(f"{h} {m}")