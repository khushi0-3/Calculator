def calculator():
    while True: 
        user_input = input(f"Would you like to do calculation? (Yes or No): ").strip().lower()
        
        if user_input == ("Yes").lower() or user_input == ("Y").lower():
        # if user_input in ["Yes", "y"]:
            print("Choose an operation to perform:")
            print("1. Addition:")
            print("2. Subtraction:")
            print("3. Multiply:")
            print("4. Division:")
            # print("5. Exit:")
            
            while True:
                input_data = input("Select your choice (1/2/3/4): ")
                if input_data not in ["1","2","3","4"]:
                    print("Invalid input. Please enter valid choice.")
                    continue

                else:
                    try:
                        num_1 = float(input("Enter first number: "))
                        num_2 = float(input("Enter second number: "))
                    except ValueError:
                        print("Invalid input. Please enter numeric values.")
                        continue


                    if input_data == "1":
                        print(f"Addition of {num_1} + {num_2} = {num_1 + num_2}")

                    elif input_data == "2":
                        print(f"Subtraction of {num_1} - {num_2} = {num_1 - num_2}")

                    elif input_data == "3":
                        print(f"Multiplication of {num_1} * {num_2} = {num_1 * num_2}")
                    
                    elif input_data == "4":
                        if num_2 != 0:
                            print(f"Division of {num_1} / {num_2} = {num_1 / num_2}")
                        else:
                            print("Cannot divide by zero")
                    break

            
        elif user_input == ("No").lower() or user_input == ("N").lower():
        # elif user_input in ["No", "n"]:
            print("Ok Thank you, We will try next time.")
            break
        
        elif user_input == "":
            print("Input cannot be empty. Please type 'Yes' or 'No'.")

        else:
            print("I'm sorry, I don't understand that. Please try again.")

calculator()

