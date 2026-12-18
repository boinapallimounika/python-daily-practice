rows = int(input('enter a number of rows:'))
for row_no in range(1,rows+1):
    print(' '*(rows-row_no+1),end='')
    for i in range(row_no,0,-1) :
        print(chr(64+i),end='')
    print()