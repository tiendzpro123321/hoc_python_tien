try:
    n = int(input("Enter an integer (n): "))
    total_sum = 0.0

    if n % 2 == 1:
        stop_value = n + 1
    else:
        stop_value = n      
    for k in range(1, stop_value, 2):
        # Cộng 1/k vào tổng
        total_sum = total_sum + (1 / k)
    print(f"The sum of the series is: {total_sum}")

except ValueError:
    print("Invalid input. Please enter an integer.")