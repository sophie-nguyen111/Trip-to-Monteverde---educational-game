# student name: Sophie Nguyen
# student number 101404184

# this imports the game based module generated for me
import updated_base_module_for_101404184 as my_library
import random
import sys

# opens the window for the title scene
def title_window() -> None:

    # pygame introduction window
    my_library.open_surf("trip through monteverde", 720, 450)
    my_library.fill_surf(84, 16, 18)

# draws the border and title for the title splash scene
def splash_scene_title() -> None:

    my_library.draw_text(170, "Trip to Monteverde", [255, 255, 255])

    # border design
    my_library.draw_rect([100, 145, 520, 90], [255, 255, 255], 4)
    my_library.draw_rect([100, 145, 20, 20], [84, 16, 18], 4)
    my_library.draw_rect([600, 145, 20, 20], [84, 16, 18], 4)
    my_library.draw_rect([100, 215, 20, 20], [84, 16, 18], 4)
    my_library.draw_rect([600, 215, 20, 20], [84, 16, 18], 4)

    # top left corner
    my_library.draw_line([100,170], [112, 170], [255, 255, 255], 4)
    my_library.draw_line([110,170], [110, 155], [255, 255, 255], 4)
    my_library.draw_line([109,155], [125, 155], [255, 255, 255], 4)
    my_library.draw_line([125,157], [125, 145], [255, 255, 255], 4)
    # top right corner
    my_library.draw_line([619,170], [607, 170], [255, 255, 255], 4)
    my_library.draw_line([608,170], [608, 155], [255, 255, 255], 4)
    my_library.draw_line([609,155], [593, 155], [255, 255, 255], 4)
    my_library.draw_line([593,157], [593, 145], [255, 255, 255], 4)
    # bottom left corner
    my_library.draw_line([100,208], [112, 208], [255, 255, 255], 4)
    my_library.draw_line([110,207], [110, 222], [255, 255, 255], 4)
    my_library.draw_line([109,222], [125, 222], [255, 255, 255], 4)
    my_library.draw_line([125,221], [125, 233], [255, 255, 255], 4)
    # bottom right corner
    my_library.draw_line([619,208], [607, 208], [255, 255, 255], 4)
    my_library.draw_line([608,207], [608, 222], [255, 255, 255], 4)
    my_library.draw_line([609,222], [593, 222], [255, 255, 255], 4)
    my_library.draw_line([593,221], [593, 233], [255, 255, 255], 4)

    my_library.display_update()
    
    # keeps window open for 3 seconds
    my_library.hold_surf(300)

# introduces the game
def game_intro(game_title: str) -> None:
    # game description
    print(f"Welcome to {game_title}!\n")
    print("In this game, you and your friends decide that you all want to travel to the Monteverde forest. You volunteered to be the tour guide, so now it's your responsibility to prepare for the journey.\n")

    # keeps user in a loop until valid answer given
    while True:
        # ask if the user wants to learn more about the game
        learn_more = input("Would you like to learn more? ").lower()

        if learn_more == "yes" or learn_more == "no":
            break
        else:
            print("This is not a valid input! Please try again.")

    # determines if the player wants to know more or not
    if(learn_more == "yes"):
        print("\nImagine going on a journey and traveling through the lakes and rivers of Monteverde in your little boat."
              " That is what you'll be doing in this game! Sail the rocky rivers of Monteverde!")
        print("\nHow will you traverse through the rocky rapid rivers of the forest?"
              " You could power through and hope all is fine and dandy, or you can take a detour and go around on land.")
        print("\nWhat will you do when you run out of supplies??"
              " Well, you can go fishing! Or go scavenging for food in the forest!")
        print("\nHopefully you can make it through your journey! It'd be a real shame if you somehow went missing...")

# lets the user choose what role they'd like to be and the money according to that role
def choose_role() -> tuple[int, int]:
    # lets the user choose what role they'll have
    print("\nFor this journey you can be...:\n1) A wildlife photographer\n2) A cartographer\n3) A zoologist")

    valid_yes_no = False

    # checks if the user's answer to learn more is valid
    while valid_yes_no == False:
        # option to learn more
        learn_roles = input("Would you like to learn more about the roles? (yes/no): ").lower()

        if learn_roles == "yes" or learn_roles == "no":
            valid_yes_no = True
        else:
            print("That's not a valid answer! Try again.")

    if(learn_roles == "yes"):
        print("\nA simple trip down Monteverde is not very simple!"
              " Being a photographer won't give you much money for supplies and such compared to a cartographer or zoologist!")

    # puts the user in a loop until they give a valid answer
    valid_role = False
    while valid_role == False:

        # sets the user's role
        user_role = int(input("Who will you be? (Type the corresponding number): "))

        if user_role > 0 and user_role < 4:
            valid_role = True
        else:
             print("\nSorry, that is an invalid answer! Please try again.")

    # determines the amount of starting money the user will have based on their role
    if(user_role == 1):
        current_amount_of_money = 43000
    elif(user_role == 2):
        current_amount_of_money = 77000
    else:
        current_amount_of_money = 55000

    return current_amount_of_money, user_role

# this function allows the user to select a place of departure and returns the value for the place and distance
def departure_place_selection() -> tuple [int, int, int]:
    # provides the user options on where to start their journey
    print("Where shall you start your journey?\n1) San Jose\n2) Guanacaste\n3) Puntarenas\n4) Alajuela")

    # checks if the user put in a valid yes or no answer
    valid_yes_no = False

    while valid_yes_no == False:
        learn_starter_place = input("Would you like to learn more?(yes/no) ").lower()

        if learn_starter_place == "yes" or learn_starter_place == "no":
            valid_yes_no = True
        else:
            print("That is not a valid answer! Try again.")

    # info on starter province
    if(learn_starter_place == "yes"):
            print("\nKnowing where to start is quite an important part of your trip!"
                  " The options above are just some provinces you can find in Costa Rica around Monteverde!"
                  " After choosing a province to begin your journey, you'll be asked of the specific city you'd like to start in!")

    # checks if the user's choice is valid (any number from 1-3)
    valid_province = False

    while valid_province == False:
        starter_place = int(input("What's your choice? (Type the corresponding number): "))

        if starter_place > 0 and starter_place < 5:
            valid_province = True
        else:
            print("That's not a valid answer! Try again.")

    # lets users choose the specific city to start in
    print("What city will you start in?")
    if starter_place == 1:
        print("1) San Jose\n2) San Carlos")
    elif starter_place == 2:
        print("1) Tamarindo\n2) Santa Cruz")
    elif starter_place == 3:
        print("1) Jaco\n2) Montezuma")
    else:
        print("1) Monterrey\n2) Boca Tapada")

    # checks if the answer given by user is a proper yes or no
    valid_yes_no = False
    
    while valid_yes_no == False:
        learn_starter_city = input("Would you like to learn more?(yes/no) ").lower()

        if learn_starter_city == "yes" or learn_starter_city == "no":
            valid_yes_no = True
        else:
            print("That is not a valid answer! Try again.")

    # more info for the cities
    if(learn_starter_city == "yes"):
        print("\nThese are some cities within the province you picked earlier!"
              " The only difference between the 2 options presented here is the distance to Monteverde!")

    # checks if the user's choice of city is valid, and keeps them in a loop otherwise
    valid_city = False

    while valid_city == False:
        starter_city = int(input("what's your choice? (Type the corresponding number): "))

        if starter_city > 0 and starter_city <3:
            valid_city = True
        else:
            print("That's not a valid answer! Try again.")

    # the distance from monteverde and whatever city the user chose
    if starter_place == 1:
        if starter_city == 1:
            distance = 100
        else:
            distance = 115
    elif starter_place == 2:
        if starter_city == 1:
            distance = 111
        else:
            distance = 146
    elif starter_place == 3:
        if starter_city == 1:
            distance = 96
        else:
            distance = 93
    else:
        if starter_city == 1:
            distance = 90
        else:
            distance = 190
    return starter_place, starter_city, distance

# this function allows players to select a date of departure and returns the date
def departure_date_selection() -> str:
    # provides options for when the user can leave to travel
    print("When will you be leaving for your journey?\n1) March\n2) April\n3) May\n4) June")

    # chek if the user typed yes or no
    while True:
        learn_departure_date = input("Would you like to learn more?(yes/no) ").lower()

        if learn_departure_date == "yes" or learn_departure_date == "no":
            break
        else:
            print("This is not a valid answer! Try again.")

    # info on the times
    if(learn_departure_date == "yes"):
                print("\nKnowing to leave is just a part of good planning!"
                      " Monteverde, being a tropical rainforest, has a dry and wet season! if you prefer a lush condition with occasional rain in the afternoon, then you'll enjoy the wet season! Dry seasons are usually earlier in the year and don't rain as much.")

    # puts the user in a loop until they type in a valid answer
    while True:
        departure_date = int(input("What's your choice? (Type the corresponding number): "))

        if departure_date > 0 and departure_date < 5:
            break
        else:
             print("This is not a valid answer! Please try again.")

    if departure_date == 1:
        return "march"
    elif departure_date == 2:
        return "april"
    elif departure_date == 3:
        return "may"
    else:
        return "june"

# names for the team members
def new_name(name_index: int) -> str:
    name = input(f"{name_index}. ")
    return name

# the shop that allows users to buy resources
def game_shop() -> tuple [int, int, int, int, int, int]:

    # the current bill of stuff bought by player
    current_bill = 0

    # process for buying water
    print("\nI sell plastic water bottles for $2. I recomend you buy one for each person on the trip.")

    valid_purchace = False

    # keeps the user in a loop until their purchase is valid
    while valid_purchace == False:

        water_amount = int(input("how much will you buy? "))

        water_price = water_amount * 2

        current_bill += water_price

        # if user has enough money, asks if they're ok with their purchase
        print(f"\nyour current bill is: ${current_bill:.2f}")

        # checks if the user's response is a proper yes or no
        valid_yes_no = False

        while valid_yes_no == False:

            confirm_purchase = input("Are you sure this is how much you want? (yes/no):\n ")

            if confirm_purchase == "yes" or confirm_purchase == "no":
                valid_yes_no = True
            else:
                print("This is not a valid response! Try again.")

        if confirm_purchase.lower() == "no":

            # removes amount from the bill
            current_bill -= water_price

        else:
            valid_purchace = True

    # process for buying sandwiches
    print("\nI sell sandwiches for $10. It's recommended you buy one for each person on the trip.")

    valid_purchace = False

    # keeps the user in a loop until their purchase is valid
    while valid_purchace == False:

        sandwich_amount = int(input("how much will you buy? "))

        sandwich_price = sandwich_amount * 10

        current_bill += sandwich_price

        # if user has enough money, asks if they're ok with their purchase
        print(f"\nyour current bill is: ${current_bill:.2f}")

        # checks if the user's response is a proper yes or no
        valid_yes_no = False

        while valid_yes_no == False:

            confirm_purchase = input("Are you sure this is how much you want? (yes/no):\n ")

            if confirm_purchase == "yes" or confirm_purchase == "no":
                valid_yes_no = True
            else:
                print("This is not a valid response! Try again.")

        if confirm_purchase.lower() == "no":

            # removes amount from the bill
            current_bill -= sandwich_price
        else:
            valid_purchace = True

    # process for buying clothes
    print("\nI sell a set of clothes for $60. Clothes are essential! It's recommended that you buy a set per person!")

    valid_purchace = False

    # keeps the user in a loop until their purchase is valid
    while valid_purchace == False:

        clothes_amount = int(input("How many sets will you buy? "))

        clothes_price = clothes_amount * 60

        # adds amount to the bill
        current_bill += clothes_price

        # if user has enough money, asks if they're ok with their purchase
        print(f"\nyour current bill is: ${current_bill:.2f}")

        # checks if the user's response is a proper yes or no
        valid_yes_no = False

        while valid_yes_no == False:

            confirm_purchase = input("Are you sure this is how much you want? (yes/no):\n ")

            if confirm_purchase == "yes" or confirm_purchase == "no":
                valid_yes_no = True
            else:
                print("This is not a valid response! Try again.")

        if confirm_purchase.lower() == "no":

            # removes amount from the bill
            current_bill -= clothes_price
        else:
            valid_purchace = True

    # process for buying oil
    print("\nI sell oil for $108 per barrel. There is about 159L of oil per barrel, which can let you travel 100 nautical miles.")

    valid_purchace = False

    # keeps the user in a loop until their purchase is valid
    while valid_purchace == False:

        oil_amount = int(input("How many barrels will you buy? "))

        oil_price = oil_amount * 108

        # adds amount to the bill
        current_bill += oil_price

        # if user has enough money, asks if they're ok with their purchase
        print(f"\nyour current bill is: ${current_bill:.2f}")

        # checks if the user's response is a proper yes or no
        valid_yes_no = False

        while valid_yes_no == False:

            confirm_purchase = input("Are you sure this is how much you want? (yes/no):\n ")

            if confirm_purchase == "yes" or confirm_purchase == "no":
                valid_yes_no = True
            else:
                print("This is not a valid response! Try again.")

        if confirm_purchase.lower() == "no":

            # removes amount from the bill
            current_bill -= oil_price
        else:
            valid_purchace = True

    # process for buying first aid
    print("\nI sell first aid equipment for $10. It's important to buy things for first aid in case someone gets injured!")

    valid_purchace = False

    # keeps the user in a loop until their purchase is valid
    while valid_purchace == False:

        first_aid_amount = int(input("how much will you buy? "))

        first_aid_price = first_aid_amount * 10

        # adds amount to the bill
        current_bill += first_aid_price

        # if user has enough money, asks if they're ok with their purchase
        print(f"\nyour current bill is: ${current_bill:.2f}")

        # checks if the user's response is a proper yes or no
        valid_yes_no = False

        while valid_yes_no == False:

            confirm_purchase = input("Are you sure this is how much you want? (yes/no):\n ")

            if confirm_purchase == "yes" or confirm_purchase == "no":
                valid_yes_no = True
            else:
                print("This is not a valid response! Try again.")

        if confirm_purchase.lower() == "no":

            # removes amount from the bill
            current_bill -= first_aid_price
        else:
            valid_purchace = True

    # subtracts bill from surrent amount of money
    print(f"The final bill is: {current_bill}")

    return current_bill, water_amount, sandwich_amount, clothes_amount, oil_amount, first_aid_amount

# renders the background
def render_background(distance: int) -> None:
    sprite = my_library.read_image("wagon_sprite_for_101404184.png")
    my_library.fill_surf(38, 83, 43)

    # moves the boat up and down
    if distance % 2 == 0:
        my_library.blit_image(200, 245, sprite)
    else:
        my_library.blit_image(198, 245, sprite)

    # renders the distances and other elements
    my_library.draw_rect([1, 250, 700, 320], [90, 188, 185], 0)
    my_library.draw_rect([95,300,460,150], [0,0,0], 0)

    my_library.display_update()

# updates the random number that appears on screen
def update_random_num(debug:bool) -> int:
    # generates a random number and renders it on screen
    if debug == True:
        # events appear more frequently in debug mode
        random_num = random.randint(0,10)
    else:
        random_num = random.randint(0, 100)
    
    my_library.draw_text(380, f"Random Number: {random_num}", [90, 188, 185])

    my_library.display_update()

    return random_num

# updates the distance on scree
def update_distance(distance: int) -> int:

    # prints the distance on the window
    my_library.draw_text(325, f"Next Landmark: {distance}km", [90, 188, 185])

    my_library.display_update()

    # reduce distance
    distance -= 1

    return distance

# prints out the random event that's happening
def random_event(random_num: int, events: list, names: list, debug:bool) -> None:
    # determines the randome event that happens
    if random_num < len(events) and debug == False:
        event_text = events[random_num]

        # replaces RANDOM_NAME only if it is an event with random name
        random_name_place = event_text.find("RANDOM_NAME")
        if random_name_place != -1:

            # replacement name is a random name from the team, excluding the leader
            event_text = concatenate_event(event_text, names[random.randint(2,4)])

        # prints the event on screen
        my_library.render_smaller_text(330, [0,0,0], event_text, 30, [250,250,250], 20, 200)
        my_library.display_update()

        # the delay is longer if an event appears so users know what's going on
        my_library.wait_delay(1500)

    # happens only if in debug mode: events are only random name events
    elif random_num < 3 and debug == True:
        event_text = events[random_num]

        # replacement name is a random name from the team, excluding the leader
        event_text = concatenate_event(event_text, names[random.randint(2,4)])

        # prints the event on screen
        my_library.render_smaller_text(330, [0,0,0], event_text, 30, [250,250,250], 20, 200)
        my_library.display_update()

        # the delay is longer if an event appears so users know what's going on
        my_library.wait_delay(1500)

        print(event_text)

    else:
        my_library.wait_delay(500)

# replaces RANDOM_NAME with an actual random name from the team
def concatenate_event(og_event_str: str, name: str) -> str:
    # finds the position of RANDOM_NAME in the original event string
    random_name_place = og_event_str.find("RANDOM_NAME")

    # using the found placement from earlier, slice the original event string into 2
    sliced_event_text_first = og_event_str[ :random_name_place]
    sliced_event_text_second = og_event_str[(random_name_place + 12) :]

    # combines the replacement name and the event texts in order
    string_combo = (sliced_event_text_first, name , sliced_event_text_second)
    final_event = " ".join(string_combo)

    return final_event

# fixes the capitalization of characters and strips away non-letter characters at ends of names
def fix_names(name:str) -> str:
    # strips any non letter characters on outside of str
    stripped_name = name.strip("!@#$%^&*(),./;'[]-=<>?:|`~1234567890")

    # changes the letters in the name to have proper capitalization
    new_name = list(stripped_name.upper())

    for index in range(len(new_name)):

        # removes hyphens in names
        if new_name[index] == "-":
            new_name[index] = ""

        elif new_name[index] == " ":
            pass
        # replaces index of the str to be correct
        elif index != 0 and new_name[index - 1] != " ":
            new_name[index] = chr(ord(new_name[index]) + 32)
    
    # joins it together into a string again
    new_name = "".join(new_name)

    return new_name

# lets the user decide where they want to go next and returns the landmark's index
def traversing(current_location:str, adjacancy_list:list, place_names: list,) -> int:
    # gets the index of the current location user is at
    current_landmark_index = place_names.index(current_location)

    # checks to see if there is more than 1 opetion to travel to
    # if true, then user should just go there automatically instead of choosing
    if len(adjacancy_list[current_landmark_index]) < 2:

        # returns the index of the next landmark to go to
        return adjacancy_list[current_landmark_index][0]
    
    else:
        # lets the user choose where they want to go if there is more than 1 option 
        print("Where would you like to go now?")

        # prints out all possible options
        for places in range(len(adjacancy_list[current_landmark_index])):

            print(f"{places + 1}) {place_names[adjacancy_list[place_names.index(current_location)][places]]}")

        new_location = int(input("select a number corresponding to where you'd like to go: "))

        # validation loop
        while new_location < 1 or new_location > len(adjacancy_list[current_landmark_index]):

            print("\nOops! That's not an option! :(\n")
            new_location = int(input("\nselect a number corresponding to where you'd like to go: "))
        
        return new_location - 1

# prints out the menu
def game_menu() -> int:
    print("Menu:"
        "\n1) continue"
        "\n2) fish"
        "\n3) exit game")
    user_input = int(input("What shall you do?: "))

    # checking for valid answer
    while user_input < 1 or user_input > 3:
        print("Oops! That's not a valid option! Try again.")
        user_input = int(input("What shall you do?: "))

    return user_input

# picks out random questions to be used in the quiz
def get_questions() -> list[dict[str,object]]:
    # List of quiz questions
    questions = [
        {
            "question": "Where is Monteverde located?",
            "options": ["A. Guanacate", "B. Alajuela", "C. Puntarenas"],
            "answer": "C"
        },
        {
            "question": "What animal can be found in Monteverde?",
            "options": ["A. Howler Monkeys", "B. white tailed deer", "C. mallard ducks"],
            "answer": "A"
        },
        {
            "question": "How far is Monteverde from San Jose city?",
            "options": ["A. 88 km", "B. 193 km", "C. 146 km"],
            "answer": "C"
        },
        {
            "question": "What type of rainforest is Monteverde?",
            "options": ["A. tropical rainforest", "B. cloud forest", "C. mangrove forest"],
            "answer": "B"
        },
        {
            "question": "When is dry season in Monteverde?",
            "options": ["A. March to october", "B. June to December", "C. December to April"],
            "answer": "C"
        },
        {
            "question": "How many days are in a leap year?",
            "options": ["A. 365", "B. 366", "C. 364"],
            "answer": "B"
        }
    ]

    # Randomly select 3 questions
    return random.sample(questions, 3)

# asks the questions for the quiz
def ask_question(q: dict[str, object], number: int) -> int:
    """Displays a question, validates the answer and returns 1 or 0."""

    # Display the question number and question text
    print("\nQuestion", number)
    print(q["question"])

    # Display all available answer options
    for option in q["options"]:
        print(option)

    # Ask the user to enter an answer and convert it to uppercase
    answer = input("Your answer (A, B or C): ").upper()

    # Keep asking until the user enters a valid option
    while answer not in ["A", "B", "C"]:
        print("Invalid answer! Please choose A, B or C.")
        answer = input("Your answer (A, B or C): ").upper()

    # Compare the user's answer with the correct answer
    if answer == q["answer"]:
        print("Correct!")
        return 1  # Award one point for a correct answer
    else:
        print("Incorrect! The correct answer is", q["answer"])
        return 0  # Award zero points for an incorrect answer

# gives the user their score
def display_results(score: int) -> int:
    """Displays the user's final score and a feedback message."""

    print("\n-------------------------")
    print("Quiz completed!")

    # Display the total number of correct answers
    print("Your final score is", score, "out of 3")

    return score

# function for the full quiz
def quiz() -> int:
    selected_questions = get_questions()

    score = 0

    # goes through each question for the quiz
    for number, q in enumerate(selected_questions, start=1):
        score += ask_question(q, number)

    display_results(score)

    return score

# Function for displaying landmark descriptions upon arrival 
def display_landmark_description(current_landmark: str, description: dict[str, str]) -> None:

    # Making sure that what's transferred from the text file comes cleanly so no match errors come up
    landmark: str = current_landmark.title()
    key: str = current_landmark.strip().lower()

    # Grabbing the descriptions corresponding to the landmarks
    if key in description:
        text: str = description[key]
    # Fall back so program doesn't crash with modifications
    else:
        text = "No description found for this landmark yet."

    # Display in the terminal
    print(f"\nYou have arrived at {landmark}!")
    print(text)

# this is the main function, which runs the whole game and opens the introduction window
def main():

    debug = False

    # debugging command
    if len(sys.argv) > 1:
        if sys.argv[1] == "DEBUG_MODE":
            print("Debug mode: Activated")
            debug = True
        else:
            print("To enter debug mode, put in 'DEBUG_MODE' after the file name.")

    # Reading the txt file containing the landmark descriptions
    descriptions: dict[str, str] = {}

    with open("landmark_descriptions.txt", "r", encoding="utf-8") as file:
        for line in file:
            cleaned_line: str = line.strip()
            # Skip empty lines or lines without the key/description separator
            if not cleaned_line or "|" not in cleaned_line:
                continue

            key, desc = cleaned_line.split("|", 1)
            descriptions[key.strip().lower()] = desc.strip()

    # opens and renders the title splash scene
    title_window()
    splash_scene_title()

    # intro to the game
    game_intro("Trip to Monteverde")
    
    current_amount_of_money, user_role = choose_role()

    province, city, distance = departure_place_selection()

    date = departure_date_selection()
    
    valid_names = False

    while valid_names == False:
        # empty list for team names
        team = []
        
        # input of player name
        player_name = input("What is your name? ")
        team.append(fix_names(player_name))

        # input for team member names
        print("\n\nWhat are the names of the friends you're bringing along on this trip?\n")
        print("1. " + player_name)
        for member in range(4):
            team.append(fix_names(new_name(member + 2)))

        valid_yes_no = False

        print(team)

        while valid_yes_no == False:
            # checks if the user is satisfied with the choice of names
            confirm_team = input("Are you satisfied with the team member names?(yes/ no): ").lower()

            if confirm_team == "yes" or confirm_team == "no":
                valid_yes_no = True

        if confirm_team == "yes":
            valid_names = True

    # introducing the shop
    print("\nIt's important to prepare and pack for a long journey!"
            f" You currently have ${current_amount_of_money}, but you don't have to spend it all now.")

    # valid loop for the shop
    while True:
        final_bill, water_amount, sandwiches_amount, clothes_amount, oil_amount, first_aid_amount = game_shop()

        if final_bill > current_amount_of_money:
            print("You can't afford that! Try again.")
        else:
            current_amount_of_money -= final_bill
            break

    landmarks = [ "Tabacon Hot Springs", "Cerro Primitivo", "Treetopia Park", "Cataratas El Tigre", "Estación Biologica San Luis", "monteverde cheese factory", "Curi-Cancha Reserve", "Cañón Dorado Río Aranjuez"]
    landmark_distance = [[102,90],[23,34,55],[102,9,17,7],[90,9],[23,17],[34,1],[7,1],[55]]
    adjacancy_list = [[2,3],[4,5,7],[0,3,4,6],[0,2],[1,2],[1,6],[2,5],[1]]
    next_location = landmarks[0]

    game_loop = True

    # game window loop
    my_library.open_surf("rainforest")

    # the possible events
    events = ["RANDOM_NAME fell off the boat",
          "RANDOM_NAME has sea sickness and threw up",
          "RANDOM_NAME got bit by a snake",
          "fallen trees are blocking the way",
          "a monkey has gotten to your food supplies",
          "dead end, gotta take a detour"]

    while game_loop:

        print(f"\n[You are currently headead to {next_location}!]")
    
        while True:
            # renders graphics
            render_background(distance)

            # stores what event is possibly happening
            possible_event = update_random_num(debug)

            distance = update_distance(distance)

            # event happens
            random_event(possible_event, events, team, debug)

            if my_library.was_any_key_pressed():
                user_option = game_menu()

                if user_option == 2:
                    # displays the quiz and gives the prize according to the score
                    score = quiz()
                    sandwiches_amount += score
                    print(f"You just obtained {score} fishes! That means more fish sandwiches for you!")
                    print(f"sandwiches: {sandwiches_amount}")

                elif user_option == 3:
                    # ends the program
                    print("bye bye!")
                    game_loop = False
                    break

            if distance == 0:
                break

        # incase the user decided to exit the game before reaching a destination,
        # the game should only run this part if user didn't want to exit
        if game_loop == True:

            current_landmark = next_location
            display_landmark_description(current_landmark, descriptions)

            # determines if the journey is over
            if landmarks.index(current_landmark) == 7:
                print("\nYou've made it through Monteverde!")
                game_loop = False

            else:

                # sets the new location
                new_location_adj_placement = traversing(current_landmark, adjacancy_list, landmarks)
                distance = landmark_distance[landmarks.index(current_landmark)][new_location_adj_placement]
                next_location = landmarks[adjacancy_list[landmarks.index(current_landmark)][new_location_adj_placement]]

    # end credits
    print("\nThanks for playing!" \
    "\n\nGenerated with the help of ChatGPT, an AI language model developed by open AI" \
    "\nsprites were generated by 'Game-icons.net'\n")

# runs the main program, which is defined above
main()