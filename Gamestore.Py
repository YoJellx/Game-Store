import time, random

in_Store = True
money = 30
have_roblox = False
have_minecraft = False
have_brawlstars = False
have_robloxDLC = False
have_minecraftDLC = False
have_brawl_starsDLC = False
happiness = 50

games = ["1. Roblox","2. Minecraft","3. Brawl Stars"]
gamesDLC = ["1. Roblox DLC","2. Minecraft DLC","3. Brawl Stars DLC"]
inventory = [5]

def moreMoney(currentMoney):
    happiness = happiness - 10
    print("You lost some happiness.")
    time.sleep(2)
    print("How much money would you like to add to your spendings?")
    userInput = int(input("Please insert the amount of money: "))

    moneyAfterAdding = currentMoney + userInput

    print("You now have", moneyAfterAdding, "dollars to spend on games!")
    return moneyAfterAdding




def show_menu():
    print("What would you like to do?")
    time.sleep(2)
    print("1. Browse/Buy games")
    time.sleep(2)
    print("2. View inventory")
    time.sleep(2)
    print("3. View the DLC store")
    time.sleep(2)
    print("4. Go to the freeplay section")
    time.sleep(2)
    print("5. Leave the store")

print("Hi! Welcome to Morticard Game Store! Feel free to browse.")
time.sleep(2)

while in_Store == True:
    show_menu()

    userInput = input("What would you like to do?")

    if (userInput == "1"):
        print("Here are the current games in stock:")
        time.sleep(2)
        print(games)
        time.sleep(3)

        userInput = input("Would you like to buy any games? Yes = 1 / No = 2:")

        if (userInput == "1"):
            print("Which game would you like to buy?")
            time.sleep(2)
            print(games)
            time.sleep(3)
            
            userInput = input("Select the game you would like to buy.")

            if (userInput == "1"):
                if have_roblox == False:
                    if money >= 10:
                        print("You are currently buying Roblox. (Even though Roblox is free). It costs $10")
                        time.sleep(2)
                        print("You got Roblox!")
                        time.sleep(2)
                        money = money - 10
                        print("You currently have", money,"dollars!")
                        games.pop(0)
                        games.insert(0, "ROBLOX OUT OF STOCK")
                        have_roblox = True
                        inventory.append("Roblox")
                        inventory[0] = money
                        time.sleep(2)
                    else:
                        print("You don't have enough money.")
                        money = moreMoney(money)
                else:
                    print("You already own Roblox .")
                    happiness = happiness - 5
                continue

            if (userInput == "2"):
                if have_minecraft == False:
                    if money >= 20:
                        print("You are currently buying Minecraft. It costs $20")
                        time.sleep(2)
                        print("You got Minecraft!")
                        time.sleep(2)
                        money = money - 20
                        print("You currently have", money,"dollars!")
                        games.pop(1)
                        games.insert(1, "MINECRAFT OUT OF STOCK")
                        have_minecraft = True
                        inventory.append("Minecraft")
                        inventory[0] = money
                        time.sleep(2)
                    else:
                        print("You don't have enough money.")
                        money = moreMoney(money)
                else:
                    print("You already own Minecraft.")
                    happiness = happiness - 5
                continue

            if (userInput == "3"):
                if have_brawlstars == False:
                    if money >= 10:
                        print("You are currently buying Brawl Stars. (Even though Brawl Stars is free). It costs $10")
                        time.sleep(2)
                        print("You got Brawl Stars!")
                        time.sleep(2)
                        money = money - 10
                        print("You currently have", money,"dollars!")
                        games.pop(2)
                        games.insert(2, "BRAWL STARS OUT OF STOCK")
                        have_brawlstars = True
                        inventory.append("Brawl Stars")
                        inventory[0] = money
                        time.sleep(2)
                    else:
                        print("You don't have enough money.")
                        money = moreMoney(money)
                else:
                    print("You already own Brawl Stars.")
                    happiness = happiness - 5
                continue

        if (userInput == "2"):
            print("Feel free to buy any games!")
            continue
    print("You have",happiness,"happiness.")
    if happiness <= 0:
        print("You have 0 happiness.")
        break

            
    if (userInput == "2"):
        print(inventory)
        time.sleep(3)
        continue
    
    if (userInput == "3"):
        print("Welcome DLC store!")
        time.sleep(2)
        
        userInput = input("Would you like to buy any DLCs? Yes = 1 / No = 2:")

        if(userInput == "1"):
            print("Which game DLC would you like to buy?")
            time.sleep(2)
            print(gamesDLC)
            userInput = input("Select the game DLC you would like to buy.")
            
            
            if (userInput == "1"):
                if have_roblox == True:
                    if have_robloxDLC == False:
                        if money >= 5:
                            print("You are currently buying the Roblox DLC. It costs $5")
                            time.sleep(2)
                            print("You got the Roblox DLC!")
                            time.sleep(2)
                            money = money - 5
                            print("You currently have", money,"dollars!")
                            gamesDLC.pop(0)
                            gamesDLC.insert(0, "ROBLOX DLC OUT OF STOCK")
                            have_robloxDLC = True
                            inventory.append("Roblox DLC")
                            inventory[0] = money
                            time.sleep(2)
                        else:
                            print("You don't have enough money.")
                            money = moreMoney(money)
                    else:
                        print("You already own the Roblox DLC.")
                        happiness = happiness - 5
                else:
                    print("Go buy Roblox first.")
                    happiness = happiness - 5
                continue

            if (userInput == "2"):
                if have_minecraft == True:
                    if have_minecraftDLC == False:
                        if money >= 10:
                            print("You are currently buying the Minecraft DLC. It costs $10")
                            time.sleep(2)
                            print("You got the Minecraft DLC!")
                            time.sleep(2)
                            money = money - 10
                            print("You currently have", money,"dollars!")
                            gamesDLC.pop(1)
                            gamesDLC.insert(1, "MINECRAFT DLC OUT OF STOCK")
                            have_minecraftDLC = True
                            inventory.append("Minecraft")
                            inventory[0] = money
                            time.sleep(2)
                        else:
                            print("You don't have enough money.")
                            money = moreMoney(money)
                    else:
                        print("You already own the Minecraft DLC.")
                        happiness = happiness - 5
                else:
                    print("Go buy Minecraft first.")
                    happiness = happiness - 5
                continue

            if (userInput == "3"):
                if have_brawlstars == True:
                    if have_brawl_starsDLC == False:
                        if money >= 10:
                            print("You are currently buying the Brawl Stars DLC. It costs $10")
                            time.sleep(2)
                            print("You got Brawl Stars!")
                            time.sleep(2)
                            money = money - 10
                            print("You currently have", money,"dollars!")
                            gamesDLC.pop(2)
                            gamesDLC.insert(2, "BRAWL STARS OUT OF STOCK")
                            have_brawlstarsDLC = True
                            inventory.append("Brawl Stars")
                            inventory[0] = money
                            time.sleep(2)
                        else:
                            print("You don't have enough money.")
                            money = moreMoney(money)
                    else:
                        print("You already own the Brawl Stars DLC.")
                        happiness = happiness - 5
                else:
                    print("Go buy Brawl Stars first.")
                    happiness = happiness - 5
                continue

        if (userInput == "2"):
            print("Feel free to buy any game DLCs!")
            continue
    
    print("You have",happiness,"happiness.")
    if happiness <= 0:
        print("You have 0 happiness.")
        break

    if (userInput == "4"):
        print("Welcome to the freeplay section!")

    
    if (userInput == "5"):
        print("Bye! Come to Morticard game Store again!")
        time.sleep(3)
        in_Store = False
        