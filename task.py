print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input('you began your journey.Which way do you go? "left" or "right"?').lower()

if choice1 == "left":
    choice2 = input("you've walked for a mile and Accidentally fell into a rapid river what do you do?\n"
           "(right)-you swim across the current\n"
           "(left)-you let the river run its course?").lower()
    if choice2 == "right":
        print('you\'ve survived....for now...............\n')
        print("you got yourself on land and walked for minutes until you found and temple,\n"
         "you walked inside,knowing the treasure is here,as it says on the map.")
        choice3 = input('In front of you stand three doors one containing the treasure your 2nd mention on tiktok\n'
                        'hid for you to find.Which door you think they left it behind?\n'
                        'Yellow\n'
                        'Blue\n'
                        'Orange\n'
                        'Red\n'
                        'Caput mortuum\n').lower()
        if choice3 == "yellow" or choice3 == "blue" or choice3 == "orange":
            print('A anaconda snake lunges at you.GAME OVER!!!')
        elif choice3 == 'Caput mortuum':
            print('your head explodes')
        elif choice3 == 'red':
            print('YOU WIN!!!!!!')
        else:
            print("you choose a room that doesn't exist,Why the fuck u would do that,this isn't \n"
                  "Five Night at Freddy's:Secret of The Mimic bozo.")
    else:
        print('you died to a rock. L BOZO!!!')
else:
    print("You walked for a mile into the forest and fell into a hole,GAME OVER!!!")