#Python Compound Interest rate
#While True
#While True Input Principle
#While True Input Interest Rate
#While True Input Time (Year)
#Calculation

#Expect output
#Balance after x year/s: xxx
#Total interest gained is xxx
#Gained per year is xxx

#I have not put currency to this code.
#The amount could be in any currency, so it's universal.

principle = 0
time = 0
rate = 0
#Initialize variable

while True:
    try:
        principle = float(input("Enter principle: "))
    except ValueError:
        print ("Invalid input, please enter a numeric value")
        continue

    if principle <= 0:
        print("Please enter positive amount")
    else:
        break
print(f"Your principle: {principle:,.2f}")
#While True: Loop until the user enters a positive number.
#Exit the loop once valid, then print the value to confirm the value was recorded properly.

while True:
    try:
        time = float(input("Enter time in year (full year): "))
    except ValueError:
        print("Invalid input, please enter a numeric value")
        continue

    if time <= 0:
        print("Please enter positive amount")
    else:
        break
print(f"{time} year(s)")

while True:
    try:
        rate = float(input("Enter annual interest rate(%): "))
    except ValueError:
        print("Invalid input, please enter a numeric value")
        
    if rate <= 0:
        print("Please enter positive amount")
    else:
        break
print(f"Interest rate: {rate:,.2f}%")
print("--------------------")
simple_interest = ((principle * (rate/100)) * time)
#Calculate total simple (non compounding) interest.
simple_total = principle + simple_interest
print(f"Total balance of non-compound interest after {time} year(s): {simple_total:,.2f}")
#Balance after x year/s: xxx
print(f"Total non-compound interest gained is {simple_interest:,.2f}")
#Total interest gained is xxx
peryear = simple_interest/time
print(f"Non non-compound gained per year {peryear:,.2f}")
#Gained per year is xxx
print("--------------------")
compoundtotal = principle * pow((1 + rate/100), time)
#Formula for compounding interest rate.
print(f"TOtal balance of compound interest after {time} year(s): {compoundtotal:,.2f}")
compound = compoundtotal - principle
print(f"Total compound interest gained is {compound:,.2f}")
peryearcompound = compound / time
print(f"Gained per year is {peryearcompound:,.2f}")
print("--------------------")
diff = compoundtotal - simple_total
print(f"Difference between simple interest, {simple_total:,.2f}, and compound interest, {compoundtotal:,.2f}, is {diff:,.2f}")
diffpercen = (diff/simple_interest) * 100
print(f"Percentage compound interest gain over simple interest {diffpercen:,.2f}%")
