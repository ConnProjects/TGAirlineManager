import os
import json

# ======================
# CREATE AIRLINE
# ======================
def create_airline():
    airline_name = input("\nEnter airline name: ").strip()

    if not airline_name:
        print("Airline name cannot be empty.")
        return None

    safe_name = airline_name.replace(" ", "")
    filename = f"{safe_name}_SAVEFILE.json"

    if os.path.exists(filename):
        print("An airline with that name already exists.")
        return None

    game_data = {
        "airline_name": airline_name,
        "money": 1000000,
        "fleet": [],
        "routes": [],
        "day": 1
    }

    with open(filename, "w") as file:
        json.dump(game_data, file, indent=4)

    print(f"Airline '{airline_name}' created successfully.")
    return filename


# ======================
# LOAD AIRLINE
# ======================
def load_airline():
    saves = [f for f in os.listdir() if f.endswith("_SAVEFILE.json")]

    if not saves:
        print("\nNo airline saves found.")
        return None

    print("\nAvailable Airlines:")
    for i, save in enumerate(saves, start=1):
        display_name = save.replace("_SAVEFILE.json", "")
        print(f"{i}. {display_name}")

    choice = input("Select an airline: ")

    if not choice.isdigit():
        print("Invalid selection.")
        return None

    choice = int(choice)
    if choice < 1 or choice > len(saves):
        print("Invalid selection.")
        return None

    return saves[choice - 1]


# ======================
# LOAD / SAVE GAME
# ======================
def load_game(filename):
    with open(filename, "r") as file:
        return json.load(file)

def save_game(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


# ======================
# MAIN MENU (PLACEHOLDER)
# ======================
def game_menu(game):
    while True:
        print("\n=== Airline CEO Terminal ===")
        print(f"Airline: {game['airline_name']}")
        print(f"Day: {game['day']}")
        print(f"Money: ${game['money']:,}")
        print("\n1. Advance Day")
        print("2. Save & Exit")

        choice = input("Select an option: ")

        if choice == "1":
            game["day"] += 1
            print("A day has passed.")
        elif choice == "2":
            return
        else:
            print("Invalid option.")


# ======================
# PROGRAM ENTRY POINT
# ======================
def main():
    while True:
        print("\n=== Airline CEO Terminal ===")
        print("1. Create Airline")
        print("2. Load Airline Save")

        choice = input("Select an option: ")

        if choice == "1":
            save_file = create_airline()
            if save_file:
                game = load_game(save_file)
                game_menu(game)
                save_game(save_file, game)
                print("Game saved. Goodbye!")
                break

        elif choice == "2":
            save_file = load_airline()
            if save_file:
                game = load_game(save_file)
                game_menu(game)
                save_game(save_file, game)
                print("Game saved. Goodbye!")
                break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()