# ===== DATA: same nested dictionary as before =====
optimus_prime = ["Leader of the Autobots", "Brave warrior who protects Earth"]
bumblebee = ["Friendly Autobot scout", "Loyal fighter who communicates through radio"]
mirage = ["Humorous Autobot", "Uses holograms and becomes Noah's partner"]
arcee = ["Skilled female Autobot", "Fast motorcycle warrior"]

optimus_primal = ["Leader of the Maximals", "Powerful gorilla-like warrior"]
airazor = ["Maximal scout", "Falcon transformer who guides the heroes"]
rhinox = ["Maximal warrior", "Strong rhinoceros transformer"]
cheetor = ["Young Maximal fighter", "Fast cheetah-based warrior"]

scourge = ["Leader of the Terrorcons", "Main villain serving Unicron"]
nightbird = ["Terrorcon assassin", "Deadly ninja-like fighter"]
battletrap = ["Terrorcon hunter", "Brutal tow-truck warrior"]
unicron = ["Planet-eating cosmic entity", "Ancient threat seeking the Transwarp Key"]

noah_diaz = ["Human ex-military technician", "Helps the Autobots save Earth"]
elena_wallace = ["Museum researcher", "Discovers clues about the Transwarp Key"]

autobots = {"optimus_prime ": optimus_prime , "bumblebee": bumblebee, "mirage": mirage, "arcee": arcee, }
autobeats = {"optimus_primal": optimus_primal, "airazor": airazor}
demonbots = {"scourge": scourge}


movie = {"Transformer: The Rise of Beasts"}


# ===== FUNCTIONS: each one does ONE job =====

def choose(dictionary, label, allow_new=False):
    """Show the keys as a numbered menu and return the one the user picks.
    If allow_new is True, option 0 lets the user make a new one."""
    options = []
    for key in dictionary:
        options.append(key)
    if allow_new:
        print("  0 - (new " + label + ")")
    for i in range(len(options)):
        print(" ", i + 1, "-", options[i])

    while True:
        try:
            number = int(input("Enter the " + label + " number: "))
        except ValueError:
            print("Numbers only.")
            continue
        if allow_new and number == 0:
            new_key = input("Name of the new " + label + ": ")
            dictionary[new_key] = {}           # make an empty dictionary for it
            return new_key
        if number >= 1 and number <= len(options):
            return options[number - 1]
        print("No such number. Try again.")


def show_character(name, info):
    """Print one character's name, description and power."""
    print("    " + name)
    print("      Description:", info[0])
    print("      Power:", info[1])


def visit_movie():
    """Let the user pick a category, then an movie, then a character."""
    print("Which category?")
    category = choose(movie, "category")
    print("Which movie in", category + "?")
    title = choose(movie[category], "movie")
    characters = movie[category][title]
    print("Welcome to", title, "- characters here:")
    for name in characters:
        print("  *", name)
    print("Who do you want to meet?")
    name = choose(characters, "character")
    show_character(name, characters[name])


def show_all():
    """Print every category, title and character."""
    for category, titles in movie.items():
        print(category)
        for title, characters in titles.items():
            print("  " + title)
            for name, info in characters.items():
                show_character(name, info)


def count_characters():
    """Return how many characters there are in total."""
    count = 0
    for titles in movie.values():
        for characters in titles.values():
            count = count + len(characters)
    return count


def search_character(search):
    """Print where a character is from, or 'not found'."""
    found = False
    for category, titles in movie.items():
        for title, characters in titles.items():
            if search in characters:
                print(search, "is from", title, "(" + category + ")")
                show_character(search, characters[search])
                found = True
    if found == False:
        print(search, "not found.")


def add_character():
    """Ask where the character belongs, then store it in the right place."""
    print("Where does the character belong?")
    category = choose(movie, "category", allow_new=True)
    print("Which movie in", category + "?")
    title = choose(movie[category], "movie", allow_new=True)
    name = input("Character name: ")
    description = input("Description: ")
    power = input("Power: ")
    movie[category][title][name] = [description, power]
    print(name, "was saved in", category, ">", title)


# ===== MAIN PROGRAM: the while loop just CALLS the functions =====
while True:
    print()
    print("===== movie DATABASE =====")
    print("1. Visit the movie")
    print("2. Show everything")
    print("3. Search a character")
    print("4. Add a character")
    print("5. Count characters")
    print("6. Exit")
    choice = input("Choice: ")

    if choice == "1":
        visit_movie()
    elif choice == "2":
        show_all()
    elif choice == "3":
        name = input("Character name: ")
        search_character(name)
    elif choice == "4":
        add_character()
    elif choice == "5":
        print("Total characters:", count_characters())
    elif choice == "6":
        print("Sayonara!")
        break
    else:
        print("Invalid choice. Enter 1 to 6.")