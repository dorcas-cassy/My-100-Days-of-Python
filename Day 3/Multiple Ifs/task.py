print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        print("child ticket are $5.")
        bill = 5
    elif age <= 18:
        print("youth tickets are $7.")
        bill = 7
    else:
        bill = 12
        print("adult ticket are $12.")

        wants_photo = input("do you want to have a photo take? Type y for Yes and n for No?")
        if wants_photo == "y":
            # Add $3 to their bill
            bill += 3

else:
    print("Sorry you have to grow taller before you can ride.")
