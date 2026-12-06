string_dices = input().split()
int_dices = list(map(int, string_dices))

s_dices = set(int_dices)

if len(s_dices) == 1:
    print(10_000 + (int_dices[0]*1_000))

elif len(s_dices) == 2:
    dup = sum(int_dices) - sum(s_dices)
    print(1_000 + (dup * 100))

else :
    print(max(s_dices) * 100)