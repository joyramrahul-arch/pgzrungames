# FOOTBALL CLUB EXPLORER
# STORING INFORMATION USING NESTED TUPLES.

clubs= clubs = (
    ("Real Madrid", "Spain", "the Bernabéu", "Xabi Alonso", 1902, 15),
    ("Manchester United", "England", "Old Trafford", "Mauricio Pochettino", 1878, 3),
    ("Liverpool", "England", "Anfield", "Andoni Iraola", 1892, 6),
    ("Barcelona", "Spain", "Spotify Camp Nou", "Hansi Flick", 1899, 5)
)

# Starting the program.

print("Welcome to the Football Club Explorer!")
print("--------------------------------------")

while True:

    print("Choose a club please.")
    print("(1) Real Madrid")
    print("(2) Manchester United")
    print("(3) Liverpool")
    print("(4) Barcelona")
    print("(5) Exit🙋‍♂️")

    choice= input("Please enter your choice (1,5):")

    # Checking the user's choice.

    if choice == "5":

        print("Thank you for using Footbal Club Explorer.😎")
        exit()

    elif choice in ("1","2","3","4"):

        club = clubs[int(choice)-1]

# Showing th information about the city

        print("---CLUB DETAILS---")
        print("Club: ",club[0])
        print("Country: ",club[1])
        print("Home Stadium: ",club[2])
        print("Manager: ",club[3])
        print("Founded In: ",club[4])
        print("Champions League Titles: ",club[5])

        exit()

    else:
        print("Invalid choice. Please enter a number through 1 and 5.")


