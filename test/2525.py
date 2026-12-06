v = input().split()
r_m = int(input())
h_m = list(map(int, v))

h = h_m[0]
m = h_m[1]

e_h = r_m // 60
e_m = r_m % 60

r_h = h + e_h
r_m = m + e_m

if r_m >= 60:
    r_h += 1
    r_m -= 60

if r_h >= 24:
    r_h -= 24

print(f"{r_h} {r_m}")