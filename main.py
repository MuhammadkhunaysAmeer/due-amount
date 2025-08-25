import random

total_amoun = random.randint(100 , 1000)
total_amount =print("total bill is",total_amoun)


tip_decision = input("do you want togive any tip: ").lower()
if tip_decision == "yes":
   tip_amount =(input("how much tip you want to give "))
else:
   print("no issue")
money_you_got = (input("how much money you have: "))
if money_you_got == total_amount:
   print("you have exct money")
else:
   print("i will gu=ive you the remaining money")
total_bill =tip_amount + total_amount
remaining = money_you_got - total_bill
print(f"your total bill is {total_bill}and your remaining money is {remaining}")






