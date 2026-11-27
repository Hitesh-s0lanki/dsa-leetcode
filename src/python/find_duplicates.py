nums = [1, 2, 3, 3, 4, 5]

seen = set()
ans = []

for num in nums:
    if num in seen:
        ans.append(num)
    else:
        seen.add(num)

print(ans)
