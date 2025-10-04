celsius = int(input("Enter the temperature: "))
if celsius >30 :
    print("the weather is hot")
else:
    print("the weather is cold")
fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")