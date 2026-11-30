numbers=[]
for i in range(0,8):
    numbers.append(int(input()))
print("list of numbers : ",numbers)
max=numbers[0]
for num in numbers:
    if num>max:
        max=num
print("max number in the list is ",max)