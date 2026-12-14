
readings =[8, -2, 5, 0, 12]
accepted_count=0
total=0
for num in readings:
    if num==0:
        break
    if num<0:
        continue
    total += num

    print("Accepted : ",accepted_count)
    print("Total : ",total)



