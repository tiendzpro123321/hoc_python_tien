
zodiac_animals = (
    "Monkey",  
    "Rooster",  
    "Dog",      
    
    "Pig",      
    "Rat",      
    "Ox",       
    "Tiger",    
    "Rabbit",   
    "Dragon",   
    "Snake",    
    "Horse",    
    "Goat"      
)

try:
    year = int(input("Enter a year: "))
    index = year % 12
    zodiac_sign = zodiac_animals[index]
    print(f"The Chinese zodiac for {year} is {zodiac_sign}.")

except ValueError:
    print("Invalid input. Please enter a valid number for the year.")