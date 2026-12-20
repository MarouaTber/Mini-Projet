"""Étape 4 : menu CLI pour tester les opérations avec SQLite ou MySQL."""
from dao_base import ErreurBaseDeDonnees
from modeles import Client, Produit
from mysql_dao import MysqlDAO
from sqlite_dao import SqliteDAO


def choisir_dao():
    print("=== Mini projet Boutique ===")
    print("1. SQLite (boutique.db)")
    print("2. MySQL (boutique)")
    choix = input("Choix de la base : ").strip()
    if choix == "1":
        return SqliteDAO()
    if choix == "2":
        return MysqlDAO()
    raise ValueError("Choix invalide.")


def lire_prix(message):
    while True:
        try:
            prix = float(input(message).replace(",", "."))
            if prix < 0:
                print("Le prix doit être positif.")
                continue
            return prix
        except ValueError:
            print("Veuillez saisir un nombre.")


def afficher_menu():
    print(
        "\n--- MENU ---\n"
        "1. Ajouter un produit\n"
        "2. Lister les produits\n"
        "3. Modifier le prix d'un produit\n"
        "4. Ajouter un client\n"
        "5. Lister les clients\n"
        "6. Rechercher un client par email\n"
        "0. Quitter"
    )


def traiter(dao, choix):
    if choix == "1":
        nom = input("Nom du produit : ").strip()
        prix = lire_prix("Prix : ")
        p = dao.ajouter_produit(Produit(None, nom, prix))
        print("Ajouté :", p)
    elif choix == "2":
        produits = dao.lister_produits()
        print("\n".join(str(p) for p in produits) or "Aucun produit.")
    elif choix == "3":
        try:
            id_p = int(input("ID du produit : "))
        except ValueError:
            print("ID invalide.")
            return
        prix = lire_prix("Nouveau prix : ")
        print("Prix modifié." if dao.modifier_prix_produit(id_p, prix) else "Produit introuvable.")
    elif choix == "4":
        nom = input("Nom du client : ").strip()
        email = input("Email : ").strip()
        c = dao.ajouter_client(Client(None, nom, email))
        print("Ajouté :", c)
    elif choix == "5":
        clients = dao.lister_clients()
        print("\n".join(str(c) for c in clients) or "Aucun client.")
    elif choix == "6":
        email = input("Email recherché : ").strip()
        c = dao.rechercher_client_par_email(email)
        print(c if c else "Aucun client avec cet email.")
    else:
        print("Choix invalide.")


def main():
    try:
        dao = choisir_dao()
    except (ErreurBaseDeDonnees, ValueError) as e:
        print("Impossible de démarrer :", e)
        return

    try:
        while True:
            afficher_menu()
            choix = input("Votre choix : ").strip()
            if choix == "0":
                break
            try:
                traiter(dao, choix)
            except ErreurBaseDeDonnees as e:
                print("Erreur :", e)
    finally:
        dao.fermer()
        print("Au revoir.")


if __name__ == "__main__":
    main()
