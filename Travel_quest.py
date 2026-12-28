
# TRAVEL PLANNER GAME
# Storing information using nested tuples.

cities = (
    ("London","United Kingdom","Big Ben","English","Pound Sterling"),
    ("Paris","France","Eiffel Tower","French","Euro"),
    ("Dubai","United Arab Emirates","Burj Khalifa","Arabic","Dirham"),
    ("New York","United States","Statue Of Liberty","English","US Dollars"),
    ("Tokyo","Japan","Tokyo Tower","Japanese","Japanese Yen")
)

# Starting the program.

print("WELCOME TO THE TRAVEL PLANNER!")
print("------------------------------")

while True:

    print("Choose a city:")
    print("(1) London 🇬🇧")
    print("(2) Paris 🇫🇷")
    print("(3) Dubai 🇦🇪")
    print("(4) New York 🇺🇸")
    print("(5) Tokyo 🇯🇵")
    print("(6) Exit 🙋‍♂️")

    choice = input("Enter your choice (1-6): ")

    # Checking the user's choice.

    if choice == "6":
        print("Thank you for using Travel Planner.😎")
        exit()

    elif choice in ("1","2","3","4","5"):

        # Showing the information about the city.

        city = cities[int(choice)-1]

        print("\n--- TRAVEL DETAILS ---")
        print("\nCity: ",city[0])
        print("\nCountry: ",city[1])
        print("\nFamous Attraction: ",city[2])
        print("\nLanguage: ",city[3])
        print("\nCurrency: ",city[4])
        exit()

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")


