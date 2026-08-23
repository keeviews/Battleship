#Import the libraries
from colorama import init, Fore
import random
init()

#Specify the various spaces and their colors
hit_space = Fore.RED + "[X]" + Fore.RESET
alive_space = Fore.GREEN + "[O]" + Fore.RESET
clear_space = Fore.BLUE + "[ ]" + Fore.RESET
missed_space = Fore.YELLOW + "[ ]" + Fore.RESET
placement_count = 0

#Order choices for randomness on who goes first
order_choices = ["player","computer"]

#Give the ships and their lengths as well as the available ships left for selection when placing
ships = {"Carrier":5, "Battleship":4,"Cruiser":3,"Submarine":2,"Destroyer":1}
available_ships = ["Carrier", "Battleship", "Cruiser", "Submarine", "Destroyer"]

#Estbalish the player board with coordinate and their color on the board
board_1 = {"L1":"[A]","A1":clear_space, "A2":clear_space,"A3":clear_space,"A4":clear_space,"A5":clear_space,"A6":clear_space,"A7":clear_space,"A8":clear_space,"A9":clear_space,"A10":clear_space,
           "L2":"[B]","B1":clear_space, "B2":clear_space,"B3":clear_space,"B4":clear_space,"B5":clear_space,"B6":clear_space,"B7":clear_space,"B8":clear_space,"B9":clear_space,"B10":clear_space,
           "L3":"[C]","C1":clear_space, "C2":clear_space,"C3":clear_space,"C4":clear_space,"C5":clear_space,"C6":clear_space,"C7":clear_space,"C8":clear_space,"C9":clear_space,"C10":clear_space,
           "L4":"[D]","D1":clear_space, "D2":clear_space,"D3":clear_space,"D4":clear_space,"D5":clear_space,"D6":clear_space,"D7":clear_space,"D8":clear_space,"D9":clear_space,"D10":clear_space,
           "L5":"[E]","E1":clear_space, "E2":clear_space,"E3":clear_space,"E4":clear_space,"E5":clear_space,"E6":clear_space,"E7":clear_space,"E8":clear_space,"E9":clear_space,"E10":clear_space,
           "L6":"[F]","F1":clear_space, "F2":clear_space,"F3":clear_space,"F4":clear_space,"F5":clear_space,"F6":clear_space,"F7":clear_space,"F8":clear_space,"F9":clear_space,"F10":clear_space,
           "L7":"[G]","G1":clear_space, "G2":clear_space,"G3":clear_space,"G4":clear_space,"G5":clear_space,"G6":clear_space,"G7":clear_space,"G8":clear_space,"G9":clear_space,"G10":clear_space,
           "L8":"[H]","H1":clear_space, "H2":clear_space,"H3":clear_space,"H4":clear_space,"H5":clear_space,"H6":clear_space,"H7":clear_space,"H8":clear_space,"H9":clear_space,"H10":clear_space,
           "L9":"[I]","I1":clear_space, "I2":clear_space,"I3":clear_space,"I4":clear_space,"I5":clear_space,"I6":clear_space,"I7":clear_space,"I8":clear_space,"I9":clear_space,"I10":clear_space,
           "L10":"[J]","J1":clear_space,"J2":clear_space,"J3":clear_space,"J4":clear_space,"J5":clear_space,"J6":clear_space,"J7":clear_space,"J8":clear_space,"J9":clear_space,"J10":clear_space}

#Establish the enemy board with coordinates and colors
board_enemy = {"L1":"[A]","A1":clear_space, "A2":clear_space,"A3":clear_space,"A4":clear_space,"A5":clear_space,"A6":clear_space,"A7":clear_space,"A8":clear_space,"A9":clear_space,"A10":clear_space,
           "L2":"[B]","B1":clear_space, "B2":clear_space,"B3":clear_space,"B4":clear_space,"B5":clear_space,"B6":clear_space,"B7":clear_space,"B8":clear_space,"B9":clear_space,"B10":clear_space,
           "L3":"[C]","C1":clear_space, "C2":clear_space,"C3":clear_space,"C4":clear_space,"C5":clear_space,"C6":clear_space,"C7":clear_space,"C8":clear_space,"C9":clear_space,"C10":clear_space,
           "L4":"[D]","D1":clear_space, "D2":clear_space,"D3":clear_space,"D4":clear_space,"D5":clear_space,"D6":clear_space,"D7":clear_space,"D8":clear_space,"D9":clear_space,"D10":clear_space,
           "L5":"[E]","E1":clear_space, "E2":clear_space,"E3":clear_space,"E4":clear_space,"E5":clear_space,"E6":clear_space,"E7":clear_space,"E8":clear_space,"E9":clear_space,"E10":clear_space,
           "L6":"[F]","F1":clear_space, "F2":clear_space,"F3":clear_space,"F4":clear_space,"F5":clear_space,"F6":clear_space,"F7":clear_space,"F8":clear_space,"F9":clear_space,"F10":clear_space,
           "L7":"[G]","G1":clear_space, "G2":clear_space,"G3":clear_space,"G4":clear_space,"G5":clear_space,"G6":clear_space,"G7":clear_space,"G8":clear_space,"G9":clear_space,"G10":clear_space,
           "L8":"[H]","H1":clear_space, "H2":clear_space,"H3":clear_space,"H4":clear_space,"H5":clear_space,"H6":clear_space,"H7":clear_space,"H8":clear_space,"H9":clear_space,"H10":clear_space,
           "L9":"[I]","I1":clear_space, "I2":clear_space,"I3":clear_space,"I4":clear_space,"I5":clear_space,"I6":clear_space,"I7":clear_space,"I8":clear_space,"I9":clear_space,"I10":clear_space,
           "L10":"[J]","J1":clear_space,"J2":clear_space,"J3":clear_space,"J4":clear_space,"J5":clear_space,"J6":clear_space,"J7":clear_space,"J8":clear_space,"J9":clear_space,"J10":clear_space}

#Make a copy of the player board in order to display to the player
clear_board = board_1.copy()

#Clear the screen by doing 50 blank spaces
def clear_screen():
    print("\n"*50)

#Make the enemy
def create_enemy():
    global board_enemy
    #Letters to choose from, reversed letters for matching number with letter, and then the value of each ship
    letters = {"A":1,"B":2,"C":3,"D":4,"E":5,"F":6,"G":7,"H":8,"I":9,"J":10}
    letters_reversed = {1:"A",2:"B",3:"C",4:"D",5:"E",6:"F",7:"G",8:"H",9:"I",10:"J"}
    ship_values = [1,2,3,4,5]

    #Place the ship
    def place_ship_enemys(orientation_place, letter_choice, ship_value, number_choice):
        for numbers in range(ship_value):
            #Place the ship horizontally by adding up num from the start location until the ship length is reached
            if orientation_place == 0:
                num = number_choice + numbers
                position = f"{letter_choice}{num}"
            else:
                #Place the ship vertically by adding up the letter choice from the start location until the ship length is reached
                lett = letters_reversed[letters[letter_choice] + numbers]
                position = f"{lett}{number_choice}"
            #Set the created position to alive
            board_enemy[position] = alive_space

    #Check if the radom position is possible
    def placement_possible(orientation_possible, letter_choice, ship_value, number_choice):
        for numbers in range(ship_value):
            #Go through each horizontal position and if it runs into an alive space return false
            num = number_choice + numbers
            #Check if the ship can be placed
            try:
                # Go through each horizontal position and if it runs into an alive space return false
                if orientation_possible == 0:
                    if board_enemy[f'{letter_choice}{num}'] == alive_space:
                        return False
                    #If the horizontal selected space goes over the board then return false
                    if num > 10:
                        return False
                else:
                    num = letters[letter_choice] + numbers
                    #Go through each vertical position and if it runs into an alive space return false
                    lett = letters_reversed[letters[letter_choice] + numbers]
                    if board_enemy[f'{lett}{number_choice}'] == alive_space:
                        return False
                    #If the vertical selected space goes over the board then return false
                    if num > 10:
                        return False
            #If KeyError appears than it can't work
            except KeyError:
                return False
        #If no errors occur return True
        return True

    #For each ship in ship values
    for values in ship_values:
        #Can not place ship to begin
        possible = False
        while not possible:
            #Randomize the orientation, letter, and number
            orientation = random.randint(0, 1)
            position_letter = random.choice(list(letters.keys()))
            position_number = random.randint(1, 10)
            #Check if placement is possible and if possible place the ship
            if placement_possible(orientation, position_letter, values, position_number):
                place_ship_enemys(orientation, position_letter, values, position_number)
                possible = True
create_enemy()

#Check for the win
def win_check(order):
    #Check if player wins by running through the enemy board and if no alive spaces the player wins
    if order == "player":
        for value in board_enemy.values():
            if value == alive_space:
                game_loop("computer")
        clear_screen()
        print("You win!!!")
        exit()
    #Check if computer wins by running through the player board and if no alive spaces the computer wins
    if order == "computer":
        for value in board_enemy.values():
            if value == alive_space:
                game_loop("player")
        clear_screen()
        print("Computer Wins, lock in!")
        exit()

#Check if the desired position can be attacked
def square_check(board, choice):
    #If the player is attacking check if the spot is alive and if it is then it's a hit and if not then it's a miss
    if board == board_enemy:
        if board_enemy[choice] == alive_space:
            board_enemy[choice] = hit_space
            clear_board[choice] = hit_space
            print("You hit a square!")
            win_check("player")
        else:
            board_enemy[choice] = missed_space
            clear_board[choice] = missed_space
            print("You missed!")
            game_loop("computer")
    #If the enemy is attacking check if the spot is alive and if it is then it's a hit and if not then it's a miss
    if board == board_1:
        if board_1[choice] == alive_space:
            board_1[choice] = hit_space
            print("Computer hit a square!")
            win_check("computer")
        else:
            board_1[choice] = missed_space
            print("Computer missed!")
            game_loop("player")

#Check if the enemy can attack
def spot_check(choice):
    for pos, space in board_1.items():
        #If the space selected is already hit or missed return false and if not return true
        if pos == choice:
            if space == hit_space:
                return False
            if space == missed_space:
                return False
            else:
                return True
    return False

#Main game loop
def game_loop(order):
    letters = ["A","B","C","D","E","F","G","H","I","J"]

    #Players turn
    if order == "player":
        #Print the boards
        print("Enemy Board:")
        print_board(clear_board)
        print("Player Board:")
        print_board(board_1)
        #Ask the user what space they want to attack
        while True:
            choice = input("\nWhat enemy square would you like to attack? ").upper()
            #Check if the space is already been selected before
            for pos, space in board_enemy.items():
                if pos == choice:
                    if space == hit_space:
                        print("Please type a valid point!\n")
                        continue
                    if space == missed_space:
                        print("Please type a valid point!\n")
                        continue
                    else:
                        square_check(board_enemy, choice)
    #Computer turn
    if order == "computer":
        possible = False
        #While it is not possible to select run the randomizer
        while not possible:
            #Randomize the letter and the number and create the code for the spot
            letter = random.choice(letters)
            number = random.randint(1, 10)
            choice = f"{letter}{number}"
            #Check if the spot is possible to place in
            if spot_check(choice):
                possible = True
        square_check(board_1, choice)

#Print the board of choice
def print_board(board):
    #Print the top of the board
    print("   [1][2][3][4][5][6][7][8][9][10]")
    values = ""
    #Look through the entire board
    for number, spot in board.items():
        #If the first layer don't make a new line
        if number == "L1":
            values += spot
        #If it contains an L in the key than make a new line
        elif "L" in number:
            values += f"\n{spot}"
        #Everything else add it to the last value
        else:
            values += spot
    #print the entire board
    print(values)

#Place the ship at the position and then the value of the ship
def place_ship(position, ship_selected):
    global board_1
    global available_ships
    global ships

    #Set the letter to the first value of the key
    letter_values = ["L","A","B","C","D","E","F","G","H","I","J"]
    letter = position[0]
    vertical = True
    horizontal = True

    #If its layer 10 than set number to 10 because of an error with the 1
    if "10" in position:
        number = 10
    else:
        number = position[1]
    count = int(number)
    space_h = 0
    #Make a copy of the board to modify
    board_h = board_1.copy()
    #Try to print the board
    try:
        #Look at all the keys in the horizontal board copy
        for pos in board_h.keys():
            #If the desired position is selected than set it to alive
            if pos == position:
                board_h[position] = alive_space
            #Add up for each value of the ship
            while space_h < ships[ship_selected] - 1:
                count += 1
                #Maintain the letter but add up the count for each spot
                position_new = f"{letter}{count}"
                #Check if overlaps with ship
                if board_h[position_new] == alive_space:
                    raise Exception
                #Set the new position to alive
                board_h[position_new] = alive_space
                space_h += 1
        print("\nOption [1]")
        print_board(board_h)
    #If it does not work than horizontal will not work
    except Exception:
        horizontal = False
    space_v = 0
    #Make a copy for a vertical board
    board_v = board_1.copy()
    #Try to print the board
    try:
        #Take the letter and equate it to the index from the list
        letter_space = letter_values.index(letter)
        #Look at all the keys in the vertical board copy
        for pos in board_v.keys():
            #If the desired position is selected than set it to alive
            if pos == position:
                board_v[position] = alive_space
            #Add up for each value of the ship
            while space_v < ships[ship_selected] - 1:
                letter_space += 1
                #Maintain the number and for each index in the letter list add up the list
                position_new = f"{letter_values[letter_space]}{number}"
                #Check if overlaps with ship
                if board_v[position_new] == alive_space:
                    raise Exception
                #Set the chosen spot to alive
                board_v[position_new] = alive_space
                space_v += 1
        print("\nOption [2]")
        print_board(board_v)
    #If it does not work than vertical will not work
    except Exception:
        vertical = False

    #If both orientations work then run this
    if vertical and horizontal:
        while True:
            #Ask user what choice they want
            choice = input("Which option would you like to use?").strip().lower()
            #If they are on their last choice run the game and set board to board of choice
            if choice == "1" and placement_count == 5:
                board_1 = board_h
                clear_screen()
                game_loop(random.choice(order_choices))
            if choice == "2" and placement_count == 5:
                board_2 = board_v
                clear_screen()
                game_loop(random.choice(order_choices))
            #If they are not on last choice run start function again to replace ships
            elif choice == "1":
                board_1 = board_h
                #Remove the used ship from usage
                del ships[ship_selected]
                available_ships.remove(ship_selected)
                clear_screen()
                start()
            elif choice == "2":
                board_1 = board_v
                #Remove the used ship from usage
                del ships[ship_selected]
                available_ships.remove(ship_selected)
                clear_screen()
                start()
            #Reprompt if wrong value inputted
            else:
                print("\nInvalid choice. Please try again.\n")
    #If just horizontal works
    elif horizontal:
        while True:
            choice = input("Which option would you like to use?").strip().lower()
            #If they are on their last choice run the game and set board to board of choice
            if choice == "1" and placement_count == 5:
                board_1 = board_h
                clear_screen()
                game_loop(random.choice(order_choices))
            #If they are not on last choice run start function again to replace ships
            elif choice == "1":
                board_1 = board_h
                #Remove the used ship from usage
                del ships[ship_selected]
                available_ships.remove(ship_selected)
                clear_screen()
                start()
            #Reprompt if wrong value inputted
            else:
                print("\nInvalid choice. Please try again.\n")
    #If just vertical works
    elif vertical:
        while True:
            choice = input("Which option would you like to use?").strip().lower()
            #If they are on their last choice run the game and set board to board of choice
            if choice == "2" and placement_count == 5:
                board_1 = board_v
                clear_screen()
                game_loop(random.choice(order_choices))
            #If they are not on last choice run start function again to replace ships
            elif choice == "2":
                board_1 = board_v
                #Remove the used ship from usage
                del ships[ship_selected]
                available_ships.remove(ship_selected)
                clear_screen()
                start()
            #Reprompt if wrong value inputted
            else:
                print("\nInvalid choice. Please try again.\n")
    #If nothing works ask the user to replace the ship in a different area
    else:
        replace(ship_selected)

#Start function to place ships
def start():
    global placement_count
    #Print the player board
    print_board(board_1)
    while True:
        #Print all the remaining ships
        ship_statement = ""
        for ship,length in ships.items():
            ship_statement += f"[{ship}]   "
        print(ship_statement)
        #Prompt user to place a ship
        while True:
            choice = input("\nWhich ship would you like to place?").strip().title()
            #If the ship exists run this
            if choice in available_ships:
                #Prompt the user to choose a position
                while True:
                    position = input("What position would you like to place?").strip().upper()
                    for pos,space in board_1.items():
                        #If the spot is already taken reprompt
                        if pos == position:
                            if space == alive_space:
                                print("\nYou can not place a Ship here!")
                                break
                            #If it works at to placement count and ask user to place the ship
                            placement_count += 1
                            place_ship(pos, choice)
                    print("Please type a valid point!\n")

#Function to place the ship in a different spot
def replace(choice):
    global placement_count
    #print user board
    print_board(board_1)
    print("Please place a Ship in a valid space!")
    #Prompt user to place a ship
    while True:
        position = input("What position would you like to place?").strip().upper()
        for pos,space in board_1.items():
            # If the spot is already taken reprompt
            if pos == position:
                if space == alive_space:
                    print("\nYou can not place a Ship here!")
                    break
                # If it works at to placement count and ask user to place the ship
                placement_count += 1
                place_ship(pos, choice)
        print("Please type a valid point!\n")

#Start the game
print("\nWelcome to the Battleship Game!\n")
start()