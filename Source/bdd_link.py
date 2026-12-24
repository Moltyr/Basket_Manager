import os
import time

import mariadb


def get_connexion(bdd_name):
    """
    Crée et retourne une connexion MariaDB.

    Retourne :
        connexion MariaDB si la connexion réussit,
        None si la connexion échoue.
    """
    try:
        connexion = mariadb.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="",
            database=bdd_name,
            autocommit=False,
            reconnect=True,
            connect_timeout=15,
        )
        connexion.auto_reconnect = True
        return connexion

    except mariadb.Error as e:
        print(f"Connexion à la base de données échouée : {e}")
        return None


def initialiser_bdd(bdd_name):
    """
    Affiche les informations de démarrage de la base de données.

    Retourne :
        connexion MariaDB si l'initialisation réussit,
        None sinon.
    """
    connexion = get_connexion(bdd_name)

    if connexion is None:
        return None
    print("Connexion à la base de données réussie.")

    curseur = None
    try:
        curseur = connexion.cursor()

        curseur.execute("SELECT VERSION()")
        print(f"Version de MariaDB : {curseur.fetchone()[0]}")

        print("\nVeuillez patienter...")
        time.sleep(1)
        os.system("cls")

        return connexion

    finally:
        if curseur is not None:
            curseur.close()
