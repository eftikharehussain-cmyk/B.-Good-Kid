# B.-Good-Kid
t = int(input())
for _ in range(t):
	n = int(input())
	lst = list(map(int, input().split()))
	_min = min(lst)
	index = lst.index(_min)
	lst[index] += 1
	count = 1
	for i in lst:
		count *= i
	print(count)
