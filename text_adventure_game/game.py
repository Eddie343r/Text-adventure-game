print("===================================")
print("   WELCOME TO THE ADVENTURE GAME   ")
print("===================================")

name = input("Enter your name: ")
print(f"\nHello {name}! Your adventure begins now...\n")

def start_game():
    while True:
        print("\nYou are standing in front of a dark forest.")
        print("1. Enter the forest")
        print("2. Walk away")

        choice = input("Enter 1 or 2: ")

        if choice == "1":
            forest()
            break
        elif choice == "2":
            print("\nYou chose safety. Game Over 😴")
            break
        else:
            print("\n❌ Invalid choice! Please enter 1 or 2.")

def forest():
    while True:
        print("\nYou entered the forest.")
        print("You see a cave and a river.")
        print("1. Enter the cave")
        print("2. Go to the river")

        choice = input("Enter 1 or 2: ")

        if choice == "1":
            cave()
            break
        elif choice == "2":
            river()
            break
        else:
            print("\n❌ Invalid choice! Please enter 1 or 2.")

def cave():
    while True:
        print("\nInside the cave, you find a sleeping dragon!")
        print("1. Try to steal treasure")
        print("2. Quietly leave the cave")

        choice = input("Enter 1 or 2: ")

        if choice == "1":
            print("\n🔥 The dragon wakes up! You lose!")
            break
        elif choice == "2":
            print("\n🏆 You escaped safely. You Win!")
            break
        else:
            print("\n❌ Invalid choice! Please enter 1 or 2.")

def river():
    while True:
        print("\nYou reach the river.")
        print("1. Swim across")
        print("2. Build a boat")

        choice = input("Enter 1 or 2: ")

        if choice == "1":
            print("\n🌊 The current is too strong. Game Over!")
            break
        elif choice == "2":
            print("\n🏆 You crossed safely and found treasure!")
            break
        else:
            print("\n❌ Invalid choice! Please enter 1 or 2.")

start_game()

input("\nPress Enter to exit...")
