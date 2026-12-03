#Write a short dungeon crawler with a boss at the end
#import magic
#print(magic.magic_number)
"""print(magic.magic)"""

#Establish classes and their stats
barbarian={'ATK':5,'DEF':4,'HP':40,'MP':0}
cleric={'ATK':3,'DEF':2,'HP':20,'MP':20}
fighter={'ATK':4,'DEF':3,'HP':30,'MP':8}
Classes =[]
Classes.append(barbarian)
Classes.append(cleric)
Classes.append(fighter)
#Establish potion, armor, weapon variables these are constants
#weapons: sword, mace, staff
sword = "Sword"
mace ="Mace"
staff = "Staff"
weapons = [sword,mace,staff]
#damage numbers
sworddmg = float(4)
macedmg = float(6)
staffdmg = float(2)
weaponD = [sworddmg,macedmg,staffdmg]
#item prices
swPrice = int(9)
mPrice = int(10)
sPrice=int(5)
weapon_prices = [swPrice,mPrice,sPrice]
#initialize armor_def and weapon_dmg
weapon_dmg = int(0)
armor_def = int(0)
#armor: leather, iron, gold
leather = "Leather Armor"
iron = "Iron Armor"
gold = "Gold Armor"
armor = [leather,iron,gold]
#defense numbers
leatherD = int(3)
ironD = int(5)
goldD = int(1)
armorD = [leatherD,ironD,goldD]
#armor pricing
lPrice = int(3)
iPrice = int(7)
gPrice = int(10)
armor_prices = [lPrice,iPrice,gPrice]
#potions: health, mana, fire, ice
health_v = int(10)
mana_v = int(10)
fire_v = int(5)
ice_v = int(7)
potion_effect = [health_v,mana_v,fire_v,ice_v]
#names
health = "Health Potion"
mana = "Mana Potion"
ice = "Ice Potion"
fire = "Fire Potion"
potions = [health,mana,fire,ice]
#pricing
hPrice = int(3)
mPrice = int(4)
fPrice = int(6)
iPrice = int(8)
potion_prices = [hPrice,mPrice,fPrice,iPrice]
#Establish enemy variables and stats using lists these are constants
#enemies: orc, gnome,elemental,fairy
Enemy = ["Orc","Gnome","Fairy","Elemental","King Slime"]
orc = {'ATK':6, 'DEF':6, 'HP':20,'MP':0}
gnome = {'ATK':4, 'DEF':2, 'HP':10,'MP':3}
elemental = {'ATK':1, 'DEF':7, 'HP':5,'MP':10}
fairy = {'ATK':2, 'DEF':3, 'HP':15,'MP':5}
king_slime = {'ATK':8, 'DEF':6, 'HP':45,'MP':0}

Enemies = []
Enemies.append(orc)
Enemies.append(gnome)
Enemies.append(fairy)
Enemies.append(elemental)
Enemies.append(king_slime)
#start if statement to end later
Player = bool
Player = True
while Player == True:
    
    decision = input("Do you want to enter the Dungeon? Yes or No? ")
    if decision == "Yes" or decision == "yes":
        decision = 1
        while decision == 1:
            #Ask the user their na
            #me for the variable player_Name
            
            player_Name = input("Please enter name here: ")
            
            #Provide a list of classes, each class has a different set of stats and abilities
            #Ask the user which class they want for the variable player_Class and player_c
            
            player_Class = input("Please pick a class: Barbarian, Cleric, Fighter (Please capatilize the class name): ")
            
            player_c = player_Class
            if player_c == "Barbarian" or player_c == "barbarian":
                player_c = 0
                stats = barbarian
            elif player_c == "Cleric" or player_c == "cleric":
                player_c = 1
                stats = cleric
            elif player_c == "Fighter"or player_c == "fighter":
                player_c = 2
                stats = fighter
            else:
                print("I think you spelled the class wrong, please start from the top!")
                
            

            print(player_Name,"chose the", player_Class, " with these stats: ",(Classes[player_c]))

            # based on class determine coin amount. Use if statements
            
            if stats == barbarian:
                coin = float(20)
            elif stats == cleric:
                coin = float(35)
            elif stats == fighter:
                coin = float(25)
            else:
                print("You didn't pick a class that was avaliable, please try again.")
            
            player_Purse = coin
            
            #Show small shop with weapons and items with pricing
            print("Shop Owner: 'Welcome",player_Name,"! Please come purchase something from my store to aid you on your adventure!'")
            print("Shop Owner: If you don't wish to purchase something, you're welcome to tell me so with a simple 'no'.")
            print()
            print("-"*3,"Dungeon Shop, get your gear!","-"*3)
            print(f'{"Items":<30}{"Prices":<30}')
            print(f"{(weapons[0]):<30}{(weapon_prices[0])} gold")
            print(f"{(weapons[1]):<30}{(weapon_prices[1])} gold")
            print(f"{(weapons[2]):<30}{(weapon_prices[2])} gold")
            print(f"{(armor[0]):<30}{(armor_prices[0])} gold")
            print(f"{(armor[1]):<30}{(armor_prices[1])} gold")
            print(f"{(armor[2]):<30}{(armor_prices[2])} gold")
            print(f"{(potions[0]):<30}{(potion_prices[0])} gold")
            print(f"{(potions[1]):<30}{(potion_prices[1])} gold")
            print(f"{(potions[2]):<30}{(potion_prices[2])} gold")
            print(f"{(potions[3]):<30}{(potion_prices[3])} gold")
            print("-"*37)
            print("*"*20)
            print("You have:",player_Purse,"of gold coins!")
            print("*"*20)
            print()
            weapon_select = bool
            weapon_select = False
            #give the user an amount of gold between 10-40 pieces and set coin_Purse variable
            while weapon_select == False:
                print("Shop Owner:'Please tell me the weapon you want to buy': ")
                Item1 = input("")
                if Item1 == "Sword":
                    Item1 = 0
                    coin = (coin-(weapon_prices[Item1]))
                    print("You have",coin,"left in your coinpurse.")
                    weapon_name=(weapons[Item1])
                    weapon_dmg = (weaponD[Item1])
                    weapon_select = True
                elif Item1 == "Mace":
                    Item1 = 1
                    coin = (coin-(weapon_prices[Item1]))
                    print("You have",coin,"left in your coinpurse.")
                    weapon_name=(weapons[Item1])
                    weapon_dmg = (weaponD[Item1])
                    weapon_select = True
                elif Item1 == "Staff":
                    Item1 = 2
                    coin = (coin-(weapon_prices[Item1]))
                    print("You have",coin,"left in your coinpurse.")
                    weapon_name=(weapons[Item1])
                    weapon_dmg = (weaponD[Item1])
                    weapon_select = True
                else:
                    print("Shop Owner:'You didn't buy a weapon. Are you sure you would like to continue without one?'")
                    answer = input()
                    if answer == "Yes":
                        print("Shop Owner:'If you're sure, it'll make the dungeon impossible. Onto armor then!'")
                        weapon_name = ""
                        weapon_select = True
                    else:
                        weapon_select = False
            armor_select = bool
            armor_select = False
            while armor_select == False:
                print("Shop Owner:'Please tell me the armor you want to buy': ")
                Item2 = input("")
                if Item2 == "Leather":
                    Item2 = 0
                    if coin < (armor_prices[Item2]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        armor_select = False
                    else:
                        coin = (coin-(armor_prices[Item2]))
                        print("You have",coin,"left in your coinpurse.")
                        armor_name=(armor[Item2])
                        armor_def = (armorD[Item2])
                        armor_select = True
                elif Item2 == "Iron":
                    Item2 = 1
                    if coin < (armor_prices[Item2]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        armor_select = False
                    else:
                        coin = (coin-(armor_prices[Item2]))
                        print("You have",coin,"left in your coinpurse.")
                        armor_name=(armor[Item2])
                        armor_def = (armorD[Item2])
                        armor_select = True
                elif Item2 == "Gold":
                    Item2 = 2
                    if coin < (armor_prices[Item2]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        armor_select = False
                    else:
                        coin = (coin-(armor_prices[Item2]))
                        print("You have",coin,"left in your coinpurse.")
                        armor_name=(armor[Item2])
                        armor_def = (armorD[Item2])
                        armor_select = True
                else:
                    print("Store Owner:'You didn't buy any armor. Are you sure you would like to continue without any?'")
                    answer = input()
                    if answer == "Yes":
                        print("Store Owner:'If you're sure, it'll make the dungeon impossible. Onto the first Potion!'")
                        armor_name = ""
                        armor_select = True
                    else:
                        armor_select = False

            potion1_select = bool
            potion1_select = False
            while potion1_select == False:
                print("Shop Owner:'Please tell me a potion you want to buy': ")
                Item3 = input("")
                if Item3 == "Health":
                    Item3 = 0
                    if coin < (potion_prices[Item3]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion1_select = False
                    else:
                        coin = (coin-(potion_prices[Item3]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name1=(potions[Item3])
                        potion_slot1 = (potion_effect[Item3])
                        potion1_select = True
                elif Item3 == "Mana":
                    Item3 = 1
                    if coin < (potion_prices[Item3]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion_select = False
                    else:
                        coin = (coin-(potion_prices[Item3]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name1=(potions[Item3])
                        potion_slot1 = (potion_effect[Item3])
                        potion1_select = True
                elif Item3 == "Fire":
                    Item3 = 2
                    if coin < (potion_prices[Item3]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        armor_select = False
                    else:
                        coin = (coin-(potion_prices[Item3]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name1=(potions[Item3])
                        potion_slot1 = (potion_effect[Item3])
                        potion1_select = True
                elif Item3 == "Ice":
                    Item3 = 3
                    if coin < (potion_prices[Item3]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion1_select = False
                    else:
                        coin = (coin-(potion_prices[Item3]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name1=(potions[Item3])
                        potion_slot1 = (potion_effect[Item3])
                        potion1_select = True
                else:
                    print("Store Owner:'You didn't buy a potion. Are you sure you would like to continue without any?'")
                    answer = input()
                    if answer == "Yes":
                        print("Store Owner:'If you're sure, it'll make the dungeon difficult. Onto the second Potion!'")
                        potion_name1 = ""
                        potion1_select = True
                    else:
                        potion1_select = False
                

            potion2_select = bool
            potion2_select = False
            while potion2_select == False:
                print("Shop Owner:'Please tell me a potion you want to buy': ")
                Item4 = input("")
                if Item4 == "Health":
                    Item4 = 0
                    if coin < (potion_prices[Item4]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion2_select = False
                    else:
                        coin = (coin-(potion_prices[Item4]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name2=(potions[Item4])
                        potion_slot2 = (potion_effect[Item4])
                        potion2_select = True
                elif Item4 == "Mana":
                    Item4 = 1
                    if coin < (potion_prices[Item4]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion2_select = False
                    else:
                        coin = (coin-(potion_prices[Item4]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name2=(potions[Item4])
                        potion_slot2 = (potion_effect[Item4])
                        potion2_select = True
                elif Item4 == "Fire":
                    Item4 = 2
                    if coin < (potion_prices[Item4]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion2_select = False
                    else:
                        coin = (coin-(potion_prices[Item4]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name2=(potions[Item4])
                        potion_slot2 = (potion_effect[Item4])
                        potion2_select = True
                elif Item4 == "Ice":
                    Item4 = 3
                    if coin < (potion_prices[Item4]):
                        print("Shop Owner:'You don't have enough gold for this item!'")
                        potion2_select = False
                    else:
                        coin = (coin-(potion_prices[Item4]))
                        print("You have",coin,"left in your coinpurse.")
                        potion_name2=(potions[Item4])
                        potion_slot2 = (potion_effect[Item4])
                        potion2_select = True
                else:
                    print("Store Owner:'You didn't buy a potion. Are you sure you would like to continue without any?'")
                    answer = input()
                    if answer == "Yes":
                        print("Store Owner:'If you're sure, it'll make the dungeon difficult!'")
                        potion2_select = True
                        potion_name2 = ""
                    else:
                        potion2_select = False
            if potion_name1 == "" and potion_name2 != "":
                print("Shop Owner: You have a",weapon_name,"you have",armor_name,"and you have a",potion_name2)
            elif potion_name2 == "" and potion_name1 != "":
                print("Shop Owner: You have a",weapon_name,"you have,",armor_name, "and you have a", potion_name1)
            elif potion_name1 == "" and potion_name2 == "":
                print("Shop Owner: You have a",weapon_name,"and",armor_name)
            else:
                print("Shop Owner: You have a",weapon_name,"you have",armor_name,"you have a",potion_name1,"and you have a",potion_name2)
    #ask user what and if they want to buy anything, 1 weapon, 1 armor, up to 2 potions.

    #Input what they chose for variables player_Weapon, player_Armor, potion_slot1, potion_slot2

    #subtract the price of each item from the coin_Purse

    #Ask if user is sure about their chioce, if no, ask if they'd like to try again, if yes, send them back to the top
    #end if statement, and move to next section if they choose to
            decision = input("Would you like to go back and restart? Yes or No? ")
            if decision == "Yes":
                decision = 1
            else:
                print("Lets head into the dungeon")
    
    

    #make an if statement for if someone doesnt buy a weapon or armor
        max_dmg = weapon_dmg + stats['ATK']
        player_dmg = weapon_dmg + stats['ATK']
        max_def = armor_def + stats['DEF']
        player_def = armor_def + stats['DEF']
        max_hp = stats['HP']
        player_hp = stats['HP']
        max_mp = stats['MP']
        player_mp = stats['MP']

    #check inventory

        print()
        print("*"*5,"Magicks!","*"*5)
        if stats == cleric:
            print("As a Cleric you have access to two magic spells: Heal and Holy.\nHeal will heal you back 5 health and Holy does 6 dmg to enemies.\nHeal uses 3 Mana and Holy uses 5 Mana.")
        elif stats == fighter:
            print("As a Fighter you have access to one magic spell: Barrier.\nBarrier will increase you defense by 3 for 1 turn.\nBarrier costs 2 Mana.")
        else:
            print("You are a Barbarian and have no need for spells and magick!")
        print("*"*20)
        print()
        print()
        print("You enter a hallway! You see multiple rooms, which one will you pick? ")
        battle = True
        while battle == True:
            monster = input("Pick a room: 1, 2, 3, or 4: ")
            if monster != "1" and monster != "2" and monster != "3" and monster != "4":
                print("You didn't pick a room!")
                battle = True
            elif monster == "1":
                monster = 0
                print("*"*30)
                print("You see an Orc standing in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "2":
                monster = 1
                print("*"*30)
                print("You see a Gnome sitting on a mushroom in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "3":
                monster = 2
                print("*"*30)
                print("You see a Fairy flittering about the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "4":
                monster = 3
                print("*"*30)
                print("You see a Elemental floating in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
        
        #Spells
        Heal = 5
        healcost = 3
        Barrier = 3
        barriercost = 2
        Holy = -6
        holycost = 5
        #Fight!!
        #fight sequence will be, atk, atk, def, mag(if they have it, if not atk), def, def, atk
        
        print("The monster sees you! The battle begins!!")
        print("The",enemy_name,"prepares an action!")
        print("*"*30)
        # combat_continues = True # set to False when player or enemy hp <= 0
        # while combat_continues:
        while enemy_hp != 0 and enemy_hp > 0 and player_hp != 0 and player_hp > 0:
            print("What will you do? Attack, Defend, use Magick, or use a Potion?")
            print()
            action = input()
            
            if action == "Attack" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You and the",enemy_name,"attack each other!")
                player_hp = player_hp - enemy_atk
                print("You have",player_hp,"HP left!")
                enemy_hp = enemy_hp - player_dmg
                print(f"The enemy has {enemy_hp:.0f} HP left")
                print("-"*40)
                player_dmg = max_dmg
            elif action == "Defend" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You defend yourself\nThe",enemy_name,"attacks you!")
        #need another if statement for if an enemy attack bounces off the player
                if player_def < enemy_atk:
                    player_hp = player_hp - (enemy_atk - player_def)
                    print("You have",player_hp,"HP left!")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                elif player_def > enemy_atk:
                    print("The",enemy_name,"attack bounces off your armor.")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                print("-"*40)
# move all the changes from magick to the other magick!
            elif action == "Magick" and enemy_hp >= (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    
                #print("You don't have enough mana to cast spells.")
            #switch up the attacks to defense while the enemy has health under half
            elif action == "Attack" and enemy_hp < (enemy_maxhp * .5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                if enemy_def < player_dmg:
                    enemy_hp = enemy_hp - (player_dmg - enemy_def)
                    print("You have ",player_hp,"HP left!")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    player_dmg = max_dmg
                elif player_def > enemy_atk:
                    print("Your attack bounces off the",enemy_name,".")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    print("You have ",player_hp,"HP left!")
                    player_dmg = max_dmg
                print("-"*40)
            elif action == "Defend" and enemy_hp < (enemy_maxhp*.5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                print("You defend yourself!")
                print("Neither of you attack the other.")
                print("-"*40)
        #need another if statement for if an enemy attack bounces off the player
                
            elif action == "Magick" and enemy_hp < (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                            magick == False
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                                        magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    

            elif action == "Potion":
                if potion_name1 !="" and potion_name2 != "":
                    potion_use = ""
                    print("-"*40)
                    print("You have a",potion_name1,"and a",potion_name2,"to use. Which would you like to use? Slot 1 or Slot 2:")
                    print("Please enter the numbered slot you'd like to use (1/2):")
                    potion_num = int(input())
                    if potion_num == 1:
                        if potion_name1 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                    elif potion_num == 2:
                        if potion_name2 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            
                            print("-"*40)

                    else:
                        print("Please choose a number associated with the potion slots.")
                        print("-"*40)
                elif potion_name1 != "" and potion_name2 == "":
                    print("-"*40)
                    print("You have a",potion_name1,"to use.")
                    print("Would you like to use this potion? (y/n):")
                    #print("Would you like to use the potion in this slot? (yes/no):")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name1 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        
                            
                elif potion_name1 =="" and potion_name2 != "":
                    print("-"*40)
                    print("You have a",potion_name2,"to use.")

                    print("Would you like to use this potion?: (y/n)")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name2 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                elif potion_name1 == "" and potion_name2 == "":
                    print("You don't have any potions to use. Please pick something else.")
                    print("-"*40)
        if enemy_hp == 0 or enemy_hp < 0:
            print("You have defeated the",enemy_name,"! Continue onward through the next hallway!")
            #Player = False
        else:
            print("You have perished!")
            print()
            print("Would you like to try this adventure from the beginning? (Yes/No): ")
            Player_choice = input()
            if Player_choice == "Yes" or Player_choice == "yes":
                Player = True
            else:
                Player = False

        print("*"*40)
        print("You enter a hallway! You see multiple rooms, which one will you pick? ")
        battle = True
        while battle == True:
            monster = input("Pick a room: 1, 2, 3, or 4: ")
            print()
            if monster != "1" and monster != "2" and monster != "3" and monster != "4":
                print("You didn't pick a room!")
                battle = True
            elif monster == "1":
                monster = 0
                print("*"*30)
                print("You see an Orc standing in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "2":
                monster = 1
                print("*"*30)
                print("You see a Gnome sitting on a mushroom in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "3":
                monster = 2
                print("*"*30)
                print("You see a Fairy flittering about the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "4":
                monster = 3
                print("*"*30)
                print("You see a Elemental floating in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            
        
        print("The monster sees you! The battle begins!!")
        print("The",enemy_name,"prepares an action!")
        print("*"*30)
        # combat_continues = True # set to False when player or enemy hp <= 0
        # while combat_continues:
        while enemy_hp != 0 and enemy_hp > 0 and player_hp != 0 and player_hp > 0:
            print("What will you do? Attack, Defend, use Magick, or use a Potion?")
            print()
            action = input()
            
            if action == "Attack" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You and the",enemy_name,"attack each other!")
                player_hp = player_hp - enemy_atk
                print("You have",player_hp,"HP left!")
                enemy_hp = enemy_hp - player_dmg
                print(f"The enemy has {enemy_hp:.0f} HP left")
                print("-"*40)
                player_dmg = max_dmg
            elif action == "Defend" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You defend yourself\nThe",enemy_name,"attacks you!")
        #need another if statement for if an enemy attack bounces off the player
                if player_def < enemy_atk:
                    player_hp = player_hp - (enemy_atk - player_def)
                    print("You have",player_hp,"HP left!")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                elif player_def > enemy_atk:
                    print("The",enemy_name,"attack bounces off your armor.")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                print("-"*40)
# move all the changes from magick to the other magick!
            elif action == "Magick" and enemy_hp >= (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    
                #print("You don't have enough mana to cast spells.")
            #switch up the attacks to defense while the enemy has health under half
            elif action == "Attack" and enemy_hp < (enemy_maxhp * .5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                if enemy_def < player_dmg:
                    enemy_hp = enemy_hp - (player_dmg - enemy_def)
                    print("You have ",player_hp,"HP left!")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    player_dmg = max_dmg
                elif player_def > enemy_atk:
                    print("Your attack bounces off the",enemy_name,".")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    print("You have ",player_hp,"HP left!")
                    player_dmg = max_dmg
                print("-"*40)
            elif action == "Defend" and enemy_hp < (enemy_maxhp*.5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                print("You defend yourself!")
                print("Neither of you attack the other.")
                print("-"*40)
        #need another if statement for if an enemy attack bounces off the player
                
            elif action == "Magick" and enemy_hp < (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                            magick == False
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                                        magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    
            elif action == "Potion":
                if potion_name1 !="" and potion_name2 != "":
                    potion_use = ""
                    print("-"*40)
                    print("You have a",potion_name1,"and a",potion_name2,"to use. Which would you like to use? Slot 1 or Slot 2:")
                    print("Please enter the numbered slot you'd like to use (1/2):")
                    potion_num = int(input())
                    if potion_num == 1:
                        if potion_name1 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                    elif potion_num == 2:
                        if potion_name2 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            
                            print("-"*40)

                    else:
                        print("Please choose a number associated with the potion slots.")
                        print("-"*40)
                elif potion_name1 != "" and potion_name2 == "":
                    print("-"*40)
                    print("You have a",potion_name1,"to use.")
                    print("Would you like to use this potion? (y/n):")
                    #print("Would you like to use the potion in this slot? (yes/no):")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name1 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        
                            
                elif potion_name1 =="" and potion_name2 != "":
                    print("-"*40)
                    print("You have a",potion_name2,"to use.")

                    print("Would you like to use this potion?: (y/n)")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name2 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                elif potion_name1 == "" and potion_name2 == "":
                    print("You don't have any potions to use. Please pick something else.")
                    print("-"*40)
        if enemy_hp == 0 or enemy_hp < 0:
            print("You have defeated the",enemy_name,"! Continue onward through the next hallway!")
            Player = False
        else:
            print("You have perished!")
            print()
            print("Would you like to try this adventure from the beginning? (Yes/No): ")
            Player_choice = input()
            if Player_choice == "Yes" or Player_choice == "yes":
                Player = True
            else:
                Player = False
                
        print("*"*40)
        print("You enter a hallway! You see multiple rooms, which one will you pick? ")
        battle = True
        while battle == True:
            monster = input("Pick a room: 1, 2, 3, or 4: ")
            print()
            if monster != "1" and monster != "2" and monster != "3" and monster != "4":
                print("You didn't pick a room!")
                battle = True
            elif monster == "1":
                monster = 0
                print("*"*30)
                print("You see an Orc standing in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "2":
                monster = 1
                print("*"*30)
                print("You see a Gnome sitting on a mushroom in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "3":
                monster = 2
                print("*"*30)
                print("You see a Fairy flittering about the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            elif monster == "4":
                monster = 3
                print("*"*30)
                print("You see a Elemental floating in the center of the room!")
                enemy = Enemies[monster]
                enemy_name = Enemy[monster]
                enemy_hp = enemy['HP']
                enemy_atk = enemy['ATK']
                enemy_def = enemy['DEF']
                enemy_mp = enemy['MP']
                enemy_maxhp = enemy_hp
                battle = False
            
        
        print("The monster sees you! The battle begins!!")
        print("The",enemy_name,"prepares an action!")
        print("*"*30)
        # combat_continues = True # set to False when player or enemy hp <= 0
        # while combat_continues:
        while enemy_hp != 0 and enemy_hp > 0 and player_hp != 0 and player_hp > 0:
            print("What will you do? Attack, Defend, use Magick, or use a Potion?")
            print()
            action = input()
            
            if action == "Attack" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You and the",enemy_name,"attack each other!")
                player_hp = player_hp - enemy_atk
                print("You have",player_hp,"HP left!")
                enemy_hp = enemy_hp - player_dmg
                print(f"The enemy has {enemy_hp:.0f} HP left")
                print("-"*40)
                player_dmg = max_dmg
            elif action == "Defend" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You defend yourself\nThe",enemy_name,"attacks you!")
        #need another if statement for if an enemy attack bounces off the player
                if player_def < enemy_atk:
                    player_hp = player_hp - (enemy_atk - player_def)
                    print("You have",player_hp,"HP left!")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                elif player_def > enemy_atk:
                    print("The",enemy_name,"attack bounces off your armor.")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                print("-"*40)
# move all the changes from magick to the other magick!
            elif action == "Magick" and enemy_hp >= (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                #print("You don't have enough mana to cast spells.")
            #switch up the attacks to defense while the enemy has health under half
            elif action == "Attack" and enemy_hp < (enemy_maxhp * .5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                if enemy_def < player_dmg:
                    enemy_hp = enemy_hp - (player_dmg - enemy_def)
                    print("You have ",player_hp,"HP left!")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    player_dmg = max_dmg
                elif player_def > enemy_atk:
                    print("Your attack bounces off the",enemy_name,".")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    print("You have ",player_hp,"HP left!")
                    player_dmg = max_dmg
                print("-"*40)
            elif action == "Defend" and enemy_hp < (enemy_maxhp*.5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                print("You defend yourself!")
                print("Neither of you attack the other.")
                print("-"*40)
        #need another if statement for if an enemy attack bounces off the player
                
            elif action == "Magick" and enemy_hp < (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                            magick == False
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                                        magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    
            elif action == "Potion":
                if potion_name1 !="" and potion_name2 != "":
                    potion_use = ""
                    print("-"*40)
                    print("You have a",potion_name1,"and a",potion_name2,"to use. Which would you like to use? Slot 1 or Slot 2:")
                    print("Please enter the numbered slot you'd like to use (1/2):")
                    potion_num = int(input())
                    if potion_num == 1:
                        if potion_name1 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                    elif potion_num == 2:
                        if potion_name2 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            
                            print("-"*40)

                    else:
                        print("Please choose a number associated with the potion slots.")
                        print("-"*40)
                elif potion_name1 != "" and potion_name2 == "":
                    print("-"*40)
                    print("You have a",potion_name1,"to use.")
                    print("Would you like to use this potion? (y/n):")
                    #print("Would you like to use the potion in this slot? (yes/no):")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name1 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        
                            
                elif potion_name1 =="" and potion_name2 != "":
                    print("-"*40)
                    print("You have a",potion_name2,"to use.")

                    print("Would you like to use this potion?: (y/n)")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name2 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                elif potion_name1 == "" and potion_name2 == "":
                    print("You don't have any potions to use. Please pick something else.")
                    print("-"*40)
        if enemy_hp == 0 or enemy_hp < 0:
            print("You have defeated the",enemy_name,"! Continue onward to the FINAL BOSS!")
            Player = False
        else:
            print("You have perished!")
            print()
            print("Would you like to try this adventure from the beginning? (Yes/No): ")
            Player_choice = input()
            if Player_choice == "Yes" or Player_choice == "yes":
                Player = True
            else:
                Player = False

        print("*"*30)
        print("You see a King Slime wobbling in the center of the room!")
        enemy = Enemies[4]
        enemy_name = Enemy[4]
        enemy_hp = enemy['HP']
        enemy_atk = enemy['ATK']
        enemy_def = enemy['DEF']
        enemy_mp = enemy['MP']
        enemy_maxhp = enemy_hp

        print("You approach the monster, ready to finish this dungeon! The battle begins!!")
        print("The",enemy_name,"prepares an action!")
        print("*"*30)
        # combat_continues = True # set to False when player or enemy hp <= 0
        # while combat_continues:
        while enemy_hp != 0 and enemy_hp > 0 and player_hp != 0 and player_hp > 0:
            print("What will you do? Attack, Defend, use Magick, or use a Potion?")
            print()
            action = input()
            
            if action == "Attack" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You and the",enemy_name,"attack each other!")
                player_hp = player_hp - enemy_atk
                print("You have",player_hp,"HP left!")
                enemy_hp = enemy_hp - player_dmg
                print(f"The enemy has {enemy_hp:.0f} HP left")
                print("-"*40)
                player_dmg = max_dmg
            elif action == "Defend" and enemy_hp >= (enemy_maxhp*.5):
                print("-"*40)
                print("You defend yourself\nThe",enemy_name,"attacks you!")
        #need another if statement for if an enemy attack bounces off the player
                if player_def < enemy_atk:
                    player_hp = player_hp - (enemy_atk - player_def)
                    print("You have",player_hp,"HP left!")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                elif player_def > enemy_atk:
                    print("The",enemy_name,"attack bounces off your armor.")
                    print(f"The enemy still has {enemy_hp:.0f} HP left")
                print("-"*40)
# move all the changes from magick to the other magick!
            elif action == "Magick" and enemy_hp >= (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                            magick == False
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                                        magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    
                #print("You don't have enough mana to cast spells.")
            #switch up the attacks to defense while the enemy has health under half
            elif action == "Attack" and enemy_hp < (enemy_maxhp * .5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                if enemy_def < player_dmg:
                    enemy_hp = enemy_hp - (player_dmg - enemy_def)
                    print("You have ",player_hp,"HP left!")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    player_dmg = max_dmg
                elif player_def > enemy_atk:
                    print("Your attack bounces off the",enemy_name,".")
                    print(f"The enemy has {enemy_hp:.0f} HP left")
                    print("You have ",player_hp,"HP left!")
                    player_dmg = max_dmg
                print("-"*40)
            elif action == "Defend" and enemy_hp < (enemy_maxhp*.5):
                print("-"*40)
                print("The",enemy_name,"defends itself!")
                print("You defend yourself!")
                print("Neither of you attack the other.")
                print("-"*40)
        #need another if statement for if an enemy attack bounces off the player
                
            elif action == "Magick" and enemy_hp < (enemy_maxhp *.5):
                if stats != barbarian:
                    magick = True
                    while magick == True and player_mp != 0:  #trying new while statement to check for mp
                        spell = input("Which spell will you use? ")
                        print()
                        if spell == "Heal":
                            if stats == cleric:

                                if max_hp == player_hp:
                                    choice = input("Are you sure you want to use this spell?\n You're still at full HP. (Yes/No)")
                                    if choice == "Yes" or choice == "yes":
                                        if player_mp > 0 and player_mp >= healcost:
                                            print("-"*40)
                                            print("You used Heal! But you are at full health already...Oh well!")
                                            player_mp = player_mp - healcost
                                            
                                            print("You have",player_mp,"MP left.")
                                            print("The",enemy_name,"attacks you!")
                                            
                                            player_hp = player_hp - enemy_atk
                                            print("You have",player_hp,"HP left!")
                                            print("-"*40)
                                            magick == False
                                        else:
                                            print("You don't have enough mana to cast this spell!")
                                            magick == False
                                    else:
                                        print("Alright then, choose again.")
                                        magick == True
                                else:
                                    if player_mp > 0 and player_mp >= healcost:
                                        player_hp = Heal + player_hp
                                        print("-"*40)
                                        print("You healed 5 HP! You're current health is",player_hp)
                                        player_mp = player_mp - healcost
                                        print("You have",player_mp,"MP left.")
                                        print("The",enemy_name,"attacks you!")
                                        player_hp = player_hp - enemy_atk
                                        print("You have ",player_hp,"HP left!")
                                        print("-"*40)
                                        magick = False
                                    else:
                                        print("You don't have enough mana to cast this spell!")
                                        magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Holy":
                            if stats == cleric:
                                if player_mp > 0 and player_mp >= holycost:
                                    enemy_hp = enemy_hp + Holy
                                    print("-"*40)
                                    player_mp = player_mp - holycost
                                    print(f"The enemy has {enemy_hp:.0f} HP left")
                                    print("The",enemy_name,"attacks you!")
                                    player_hp = player_hp - enemy_atk
                                    print("You have ",player_hp,"HP left!")
                                    print("-"*40)
                                    magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    magick == False
                            else:
                                print("You're not a Cleric, you don't have access to this spell!")
                                magick = False
                        elif spell == "Barrier":
                            if stats == fighter:
                                if player_mp > 0 and player_mp >= holycost:
                                    player_def = player_def + Barrier
                                    print("-"*40)
                                    player_mp = player_mp - barriercost
                                    print("The",enemy_name,"attacks you!")
                                    print("You have",player_mp,"MP left!")
                                    if player_def < enemy_atk:
                                        player_hp = player_hp - (player_def - enemy_atk)
                                        print("You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                    elif player_def > enemy_atk:
                                        print("The",enemy_name,"attack bounces off your armor. You have ",player_hp,"HP left!")
                                        print(f"The enemy has {enemy_hp:.0f} HP left")
                                        player_def = max_def
                                        magick = False
                                else:
                                    print("You don't have enough mana to cast this spell!")
                                    print(f"The enemy has{enemy_hp:.0f} HP left")
                                    print("-"*40)
                                    magick = False
                            else:
                                print("You're not a Fighter, you don't have access to this spell!")
                                magick = False
                        else:
                            print("You don't have any MP to cast spells!")
                            magick = False
                else:
                    print("You're a Barbarian! You don't need spells!")
                    
            elif action == "Potion":
                if potion_name1 !="" and potion_name2 != "":
                    potion_use = ""
                    print("-"*40)
                    print("You have a",potion_name1,"and a",potion_name2,"to use. Which would you like to use? Slot 1 or Slot 2:")
                    print("Please enter the numbered slot you'd like to use (1/2):")
                    potion_num = int(input())
                    if potion_num == 1:
                        if potion_name1 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                        elif potion_name1 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name1 = ""
                            print("-"*40)
                            
                    elif potion_num == 2:
                        if potion_name2 == "Health Potion":
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[1]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Mana Potion":
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[2]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Fire Potion":
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            print("-"*40)
                            
                        elif potion_name2 == "Ice Potion":
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            potion_name2 = ""
                            
                            print("-"*40)

                    else:
                        print("Please choose a number associated with the potion slots.")
                        print("-"*40)
                elif potion_name1 != "" and potion_name2 == "":
                    print("-"*40)
                    print("You have a",potion_name1,"to use.")
                    print("Would you like to use this potion? (y/n):")
                    #print("Would you like to use the potion in this slot? (yes/no):")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name1 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        elif potion_name1 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")

                            potion_name1 = ""
                            print("-"*40)
                        
                            
                elif potion_name1 =="" and potion_name2 != "":
                    print("-"*40)
                    print("You have a",potion_name2,"to use.")

                    print("Would you like to use this potion?: (y/n)")
                    potion_use = input()
                    if potion_use == "Y" or potion_use == "y":
                        if potion_name2 == potions[0]:
                            print("You uncap the potion and tip it back, it closes your wounds and helps you feel re-energized! It also tastes like cherries!")
                            player_hp = player_hp + potion_effect[0]
                            print("You healed 10 HP! You now have", player_hp,"HP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[1]:
                            print("You uncap the potion and tip it back, it rejuvinizes your mana reserves. It tastes like blueberries!")
                            player_mp = player_mp + potion_effect[1]
                            print("You restored 10 MP! You now have",player_mp,"MP")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[2]:
                            print("You take out the vial of liquid fire and throw it at the",enemy_name,". It explodes and covers the floor with fire!")
                            enemy_hp = enemy_hp + (potion_effect[2]*-1)
                            print("The",enemy_name,"takes 5 Fire damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                        elif potion_name2 == potions[3]:
                            print("You take out the vial of frozen crystals and throw it at the",enemy_name,". It explodes and a hail of ice comes out!")
                            enemy_hp = enemy_hp + (potion_effect[3]*-1)
                            print("The",enemy_name,"takes 7 Ice damage! The",enemy_name,"has",enemy_hp,"left.")
                            if potion_use == potion_name2:
                                potion_name2 = ""
                            print("-"*40)
                elif potion_name1 == "" and potion_name2 == "":
                    print("You don't have any potions to use. Please pick something else.")
                    print("-"*40)
        if enemy_hp == 0 or enemy_hp < 0:
            print("*"*30)
            print("You have defeated the",enemy_name,"! As it's body melts away\nYou find a treasure chest and exit the dungeon with your spoils!")
            print("*"*30)
            Player = False
        else:
            print("You have perished!")
            print()
            print("Would you like to try this adventure from the beginning? (Yes/No): ")
            Player_choice = input()
            if Player_choice == "Yes" or Player_choice == "yes":
                Player = True
            else:
                Player = False
                
        print("Thank you for playing!")
    else:
        print("Have fun elsewhere!")
        Player = False



