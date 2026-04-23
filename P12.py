months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

rain = []

# input rainfall
for m in months:
    value = float(input("Enter rainfall for " + m + ": "))
    
    while value < 0:
        value = float(input("Rainfall cannot be negative. Enter again: "))
        
    rain.append(value)
    
print("Data list:", rain)

highest = max(rain)
lowest = min(rain)
total = sum(rain)
average = total / len(rain)

high_month = months[rain.index(highest)]
low_month = months[rain.index(lowest)]

print("Highest:", high_month, highest)
print("Lowest:", low_month, lowest)
print("Total:", total)
print("Average:", average)
