#Write a python program to convert the following units :-
  #(a) inch to feet.
  #(b) kg to grams and miligrams
  #(c) centigrade temp to farenhite temp
  #(d) mete to centimeter.
# (a) Inch to Feet
inch = float(input("Enter length in inches: "))
feet = inch / 12
print("Length in feet =", feet)

# (b) Kg to Grams and Milligrams
kg = float(input("\nEnter weight in kg: "))
grams = kg * 1000
milligrams = kg * 1000000
print("Weight in grams =", grams)
print("Weight in milligrams =", milligrams)

# (c) Centigrade to Fahrenheit
c = float(input("\nEnter temperature in Centigrade: "))
f = (c * 9/5) + 32
print("Temperature in Fahrenheit =", f)

# (d) Meter to Centimeter
meter = float(input("\nEnter length in meter: "))
centimeter = meter * 100
print("Length in centimeter =", centimeter)