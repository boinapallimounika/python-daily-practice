x = [1,2,3,0,0,0,4]
p2 = 0
for p1 in range(0,len(x)):
    if x[p1]!=0:
        x[p1],x[p2] = x[p2],x[p1]
        p2 = p2+1
print(x)