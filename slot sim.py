import time
import random
import os

money = 2000

def end():
    print(f"Current: {money}")
    Continue = input("press Enter to gamble agian else the programm will close")
    if Continue == "":
        startGame()

def startGame():
    global money
    os.system("cls")
    symbols = ( "💀", "💀","💀","💀","💀","💀","💀","💀","💀","💀","💀", "🍒", "🍒", "🍒", "🍒", "🍒", "🍒", "🔔", "🔔", "🔔", "💎")

    cherry = "🍒"
    bell = "🔔"
    diamond = "💎"
    skull = "💀"

    a = random.choice(symbols)
    b = random.choice(symbols)
    c = random.choice(symbols)

    print("┌────────────────────────┐")
    print("│                        │")
    print("│      SLOT MACHINE      │")
    print("│                        │")
    print("├────────────────────────┤") 
    print("│ │      |      |      │ │")
    print("├────────────────────────┤")
    print("│                        │")
    print("│                        │")
    print("│                        │")
    print("│                        │")
    print("│                        │")
    print("└────────────────────────┘")
    print("")
    print(f"You have {money}$.")
    print("One spin costs 200$.")
    print("")
    enter = input("press Enter to gamble else the programm will close")

    if enter == "":
        
        money -= 200
        
        print("┌────────────────────────┐")
        print("│                        │")
        print("│      SLOT MACHINE      │")
        print("│                        │")
        print("├────────────────────────┤") 
        print(f"│ │  {a}  |  {b}  |  {c}  │ │")
        print("├────────────────────────┤")
        print("│                        │")
        print("│                        │")
        print("│                        │")
        print("│                        │")
        print("│                        │")
        print("└────────────────────────┘")
        print(f"You have {money}$ left" )


    if cherry == a == b == c:
        print("You have won 200$")
        money += 200
        end()

    elif bell == a == b == c:
        print("You have won 500$")
        money += 500 
        end()

    elif diamond == a == b == c:
        print("You have won 2000$")
        money += 10000
        end()

    if cherry == a == b or cherry == a == c or cherry == b == c:
        print("You have won 200$")
        money += 200
        end()

    elif bell == a == b or bell == a == c or bell == b == c:
        print("You have won 600$")
        money += 600
        end()

    elif diamond == a == b or diamond == a == c or diamond == b == c:
        print("You have won 5000$")
        money += 5000
        end()

    if diamond == a or diamond == b or diamond == c:
        print("You have won 1000$")
        money += 1000
        end()
        
    if skull == a == b == c:
        end ()

    elif skull == a == b or a == c or b == c:
        end()

    elif skull == a or b or c:
        end()

    if money < 0:
        startGame()

startGame()
    
