a=5
for row in range (1,a+1):
    numberofStars=0
    for col in range(1,2*(a+1)):
        if(col<a-row):
            print(" ", end="")
        else:
            if row%2==0:
                if col % 2==0:
                    print("*",end="")
                    numberofStars= numberofStars+1
                else:
                    print(" ",end="")
            else:
                if col%2!=0:
                    print("*", end="")
                    numberofStars=numberofStars+1
                else:
                    print(" ",end="")
        if numberofStars==row:
            break                
    print()
