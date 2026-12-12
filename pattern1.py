rows = int(input('enter number of rows:'))
for row_no in range(1,rows+1):
    print(' '*(row_no-1), end='')
    for i in range (1,rows-row_no+2):
        print(i,end='')
    for j in range (rows-row_no,0,-1):
        print(j,end='')
    print()