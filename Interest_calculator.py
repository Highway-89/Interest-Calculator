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

principle = 0
time = 0
rate = 0

while True:
    principle = float(input("Enter principle: "))
    if principle <= 0:
        print("Please enter positive amount")
    else:
        break
print(f"{principle:,.2f}")

while True:
    time = float(input("Enter time in year (full year): "))
    if time <= 0:
        print("Please enter positive amount")
    else:
        break
print(f"{time} year/s")

while True:
    rate = float(input("Enter interest rate(%): "))
    if rate <= 0:
        print("Please enter positive amount")
    else:
        break
print(f"{rate:,.2f}%")
print("--------------------")
simple_interest = ((principle * (rate/100)) * time)
simple_total = principle + simple_interest
print(f"Balance compound interest after {time} year/s: {simple_total:,.2f}")
#Balance after x year/s: xxx
print(f"Total compound interest gained is {simple_interest:,.2f}")
#Total interest gained is xxx
peryear = simple_interest/time
print(f"Non compound gained per year {peryear:,.2f}")
#Gained per year is xxx
print("--------------------")
compoundtotal = principle * pow((1 + rate/100), time)
print(f"Balance compound interest after {time} year/s: {compoundtotal:,.2f}")
compound = compoundtotal - principle
print(f"Total compound interest gained is {compound:,.2f}")
peryearcompound = compound / time
print(f"Gained per year is {peryearcompound:,.2f}")
print("--------------------")
diff = compoundtotal - simple_total
print(f"The difference between non compound interest, {simple_total:,.2f}, and compound interest, {compoundtotal:,.2f}, is {diff:,.2f}")
diffpercen = (diff/simple_interest) * 100
print(f"or {diffpercen:,.2f}%")
