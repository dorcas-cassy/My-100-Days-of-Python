print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
bill_with_tip = tip / 100 * bill + bill
print(bill_with_tip)
bill_with_tip = (0.12 * 150 + 150)
print(round(bill_with_tip), 2)
each_person_pays = (150 / 5) * 1.12
final_amount = round(each_person_pays, 2)
print(f"Each person should pay: ${final_amount:.2f}")