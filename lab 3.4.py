num_str = input("Enter an integer: ")

total_sum = 0

for char in num_str:
    
    if char == '-':
        continue  
    else:
        total_sum = total_sum + int(char)

print(total_sum)