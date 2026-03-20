# This is an infinite loop calculator it use for grocery shop store.

sum =0
while(True):
    user_input= input("Enter the price : ")
    if(user_input!= "q"):  # Use 'q' to stop program.
        sum = sum+ int(user_input)
        print(f"The value is {sum}")
    else:
        print(f"Total price is {sum}")
        print("Thanks for visite us, Have a nice day!")