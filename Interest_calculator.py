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
    time = int(input("Enter time in year (full year): "))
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

Interest = principle * (rate/100)
Total = principle + Interest
print(f"Balance after {time} year/s: {Total:,.2f}")
#Balance after x year/s: xxx
print(f"Total interest gained is {Interest:,.2f}")
#Total interest gained is xxx
peryear = Interest/time
print(f"Gained per year {peryear:,.2f}")
#Gained per year is xxx
