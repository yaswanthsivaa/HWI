n = 3
m = 5

v = [5,7,9]
d = [2,4,6]

ans = []

for i in range(len(v)):
    t = 0
    while True:
        taste = v[i] - d[i] * t
        if taste <= 0:
            break
        ans.append(taste)
        t += 1


ans.sort(reverse = True)

res = 0
for i in range(m):
    res = res + ans[i]
    
print(res)
    
       