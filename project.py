import random 
import time 
#function for the whole game
def my_game():
    score = 0 
    def print_pause(text):
        print(text)
        time.sleep(1.5)
    #function to handel the errors    
    def get_input(prompt):
        while True:
            try:
                user_input = int(input(prompt))
                return user_input
            except ValueError:
                print("Please enter a number.")
    #function for the intro
    def beginning():
        print_pause("You find yourself standing on a large ship in a strait in the Pacific Ocean.")
        print_pause("It is said that this strait is full of pirates everywhere.")
        print_pause("A pirate ship is chasing you now.")
        print_pause("You have magic cannons in your ship.")
        print_pause("In front of you is an island beach.")
        print_pause("your score now is:")
        print_pause(score)
        user_input = get_input("Enter 1 to take your ship to the beach and escape, Enter 2 to stand up to fight pirates. ")
        return user_input
    #function for play again
    def play_again(score):
        print_pause("Your final score is:")
        print_pause(score)
        user_input = get_input("Do you want to play again 1 or not 2 ")
        if user_input == 1:
            my_game()
        elif user_input == 2:
            print_pause("okey see you again!")
        else:
            print_pause("Please enter 1 or 2")
            play_again(score)
     # user choices function
    def user_choices(user_input):
        nonlocal score
        if user_input == 1:
            score += 5 
            print_pause("You have reached the shore of the island and ")
            first_random_choice=["You have found a big house where you can rest from your long sailing","You have found a big  palace where you can rest from your long sailing"]
            random_choice_1= random.choice(first_random_choice)
            print_pause(random_choice_1)
            print_pause("and you have found a big dark and scary forest that you can be brave and explore it.")
            print_pause("Your score is now:")
            print_pause(score)
            user_input = get_input("Will you enter the forest 1 or will you enter  to rest 2")
            if user_input == 1:
                score += 10
                print_pause("The forest is very dark and scary, but I encourage you for your courage that you entered it")
                print_pause("look over there ")
                print_pause(" there is an old man on whom a big tree fell")
                print_pause("He is asking you for help")
                print_pause("Your score is now:")
                print_pause(score)
                user_input = get_input("Will you help him 1 or not 2" )
                if user_input == 1:
                    score += 20
                    print_pause("You were able to help the man successfully.")
                    print_pause("Wow!")
                    print_pause("the old man turned out to be a great magician,")
                    print_pause("and he decided to give you a very big treasure for helping him.")
                    print_pause("You now have a great treasure ")
                    print_pause("and you can return to your ship and complete your journey safely")
                    print_pause("Your score is now:")
                    print_pause(score)
                    print_pause("Congratulations! you won.")
                    play_again(score)
                elif user_input == 2:
                    score -= 5 
                    print_pause("Oh my God !")
                    print_pause("The old man turned out to be a great, powerful wizard.")
                    print_pause("He managed to help himself,")
                    print_pause("but now he is very angry with you and wants to take revenge on you for not helping him.")
                    print_pause("He sank your ship with all its sailors and locked you up in an iron cage for life. You lost everything.")
                    print_pause("Your score is now:")
                    print_pause(score)
                    print_pause("You lost.")
                    play_again(score)
                else:
                    print_pause("Please enter 1 or 2")
                    user_choices(user_input)
                    
                
            elif user_input == 2:
                score -= 5
                print_pause("You knocked on the door to enter to rest.")
                second_random_choice=["Oh! This is the home of other evil pirates ","Oh! This is the palace of other evil pirates" ]
                random_choice_2 = random.choice(second_random_choice)
                print_pause(random_choice_2)
                print_pause("They surrounded you from everywhere and you have no choice to turn back or run away")
                print_pause("You did everything you could to defend yourself and fight them,")
                print_pause("but they were too numerous and you had no weapons.")
                print_pause("Your score is now:")
                print_pause(score)
                print_pause("Unfortunately, you were defeated and captured.")
                play_again(score)
            else:
                print_pause("Please enter 1 or 2")
                user_choices(user_input)
                
        elif user_input == 2:
            score += 10 
            print_pause("You have stood up to fight the pirates in the ocean now.") 
            print_pause("You have magic cannons in your ship")
            print_pause("and you also have a strong team of sailors.")
            print_pause("Your score is now:")
            print_pause(score)

            user_input = get_input("Will you fight with cannons 1 or will you make sailors fight 2")
            if user_input == 1:
                score += 20 
                print_pause("Great!") 
                print_pause("You were able to overcome them.")
                print_pause("You destroyed them and destroyed large parts of the ship already") 
                print_pause("Your score is now:")
                print_pause(score)
                user_input = get_input("will you capture them and take their ship 1, or will you leave them and continue your journey.")    
                if user_input == 1:
                    score -= 5
                    print_pause("Now you have captured the pirates on your ship and own theirs.")
                    print_pause("Oh my God!")
                    third_random_choice=["one of your sailors' team betrayed you and broke their captivity.","The pirates, casting some magic spells, untie themselves and take advantage of their power."]
                    random_choice_3 = random.choice(third_random_choice)
                    print_pause(random_choice_3)
                    print_pause("You have no chance of survival, they gathered against you to defeat you")
                    print_pause("Your score is now:")
                    print_pause(score)
                    print_pause("Unfortunately, you were defeated")
                    play_again(score)
                elif user_input == 2:
                    score += 10
                    print_pause("You let them go, their condition is very weak,")
                    print_pause("and their ship has many destroyed parts,")
                    print_pause("they can hardly complete in this condition for a few hours.")
                    print_pause("You are now completing your journey in peace, and you are close to reaching your country and resting.")
                    print_pause("Your score is now:")
                    print_pause(score)
                    print_pause("Congratulations! You won.")
                    play_again(score)
                else:
                    print_pause("Please enter 1 or 2")
                    user_choices(user_input)
                    
            elif user_input == 2:
                score -= 5
                print_pause("The team of sailors did everything they could,") 
                print_pause("but unfortunately the pirates were stronger.") 
                print_pause("They overpowered you")   
                print_pause("and captured you and the sailors") 
                print_pause("and took the ship.")
                print_pause("Your score is now:")
                print_pause(score)
                play_again(score)
            else:
                print_pause("Please enter 1 or 2")
                user_choices(user_input)
                
        else:
            print_pause("Please enter 1 or 2")
            user_choices(user_input)
            

    user_input = beginning()
    user_choices(user_input)

my_game()
