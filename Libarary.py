manga_collection = ["Naruto", "One Piece", "Attack on Titan"]
borrowed_manga = []

def display_manga():
    print("\nAvailable Manga:")
    if len(manga_collection) == 0:
        print("No manga available right now.")
    else:
        for manga in manga_collection:
            print("-", manga)

def borrow_manga():
    manga_name = input("Enter manga name to borrow: ")
    
    if manga_name in manga_collection:
        manga_collection.remove(manga_name)
        borrowed_manga.append(manga_name)
        print("Manga borrowed successfully!")
    else:
        print("This manga is not available.")

def return_manga():
    manga_name = input("Enter manga name to return: ")
    
    if manga_name in borrowed_manga:
        borrowed_manga.remove(manga_name)
        manga_collection.append(manga_name)
        print("Manga returned successfully!")
    else:
        print("This manga was not borrowed.")

while True:
    print("\n===== MANGA LIBRARY MENU =====")
    print("1. View Available Manga")
    print("2. Borrow Manga")
    print("3. Return Manga")
    print("4. Exit")

    user_choice = int(input("Enter your choice: "))

    if user_choice == 1:
        display_manga()
    elif user_choice == 2:
        borrow_manga()
    elif user_choice == 3:
        return_manga()
    elif user_choice == 4:
        print("Exiting Manga Library...")
        break
    else:
        print("Invalid choice! Please try again.")