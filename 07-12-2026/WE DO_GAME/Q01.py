height = 35
width = 165

for i in range(0,height):    #0 to 35 is the height
    
   
    for j in range(0,width):     #0 to 165 is the width
        
        if i==0 or i==height-1:
            print("_", end="")
        elif j==0 or j==width-1:
            print("|", end="")
        else:
            print(" ", end="")
        
    print(" ")
    print("_", end="")
    print("|", end="")
