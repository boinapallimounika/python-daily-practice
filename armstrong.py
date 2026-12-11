num = int (input('enter a number:'))
bkp = num
s = 0
d_cnt = 0
while num>0:
    num = num//10
    d_cnt = d_cnt+1
num = bkp
while num > 0:
    d = num%10
    s = s+d**d_cnt
    num = num//10
if s == bkp:
    print('armstrong')
else:
    print('not a armstrong')



