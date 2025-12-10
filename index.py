# * 
# * *
# * * *
# * * * *


n = 4

row = 0

while(row < 4): 
    col = 0
    while(col < row + 1):
        print("*", end=" ")
        col += 1
    print()
    row += 1