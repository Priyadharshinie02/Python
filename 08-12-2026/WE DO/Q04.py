start=10
end=20

prime_numbers=[]
total=0

for num in range(start,end+1):
    is_prime=True
    for i in range(2,num):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
        prime_numbers.append(num)
        total +=num

print("Prime Numbers:",prime_numbers)
print("Total:",total)