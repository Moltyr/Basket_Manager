import os
import sys
import time

from bdd_link import initialiser_bdd


# Test connection à la bdd
def main():
    connexion = initialiser_bdd("basket_manager")
    if connexion == None:
        return
    connexion.close()
    main_menu()

# Menu principal
def main_menu():
    print("""
Basket Manager - Menu principal

1.
2.
3.
4.
5. Quitter le programme.
""")
    
    main_menu_choice(input("Que voulez-vous faire ? : "))

def main_menu_choice(user_choice):
    # Quitter le programme
    if not (user_choice.strip()).isdigit():
        os.system("cls")
        print("Mauvaise commande, veuillez recommencer.")
        time.sleep(1)
        main_menu()
    user_choice = int(user_choice)
    
    # Quitter
    if user_choice == 5:
        os.system("cls")
        print("Au revoir !")
        time.sleep(2)
        sys.exit()
    




if __name__ == "__main__":
    main()