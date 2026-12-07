import sys
result = []

for num in sys.stdin:
    if not num.strip():
        break

    result.append(int(num))
max_num = max(result)
print(max_num)
print(result.index(max_num)+1)