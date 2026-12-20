# Mini projet : POO et accès aux bases de données (SQLite vs MySQL)

Mini-projet Python qui gère des produits et des clients avec deux bases de données
(SQLite embarquée et MySQL distante) derrière une interface identique.

## Structure

```
mini_projet_boutique/
├── modeles.py        # Classes Produit et Client (constructeur + __str__)
├── dao_base.py       # Interface commune (BaseDAO) + exception ErreurBaseDeDonnees
├── sqlite_dao.py     # Implémentation SQLite (boutique.db)
├── mysql_dao.py      # Implémentation MySQL (base boutique)
├── main.py           # Menu CLI de test (choix SQLite ou MySQL)
├── requirements.txt
└── README.md
```

## Fonctionnalités

- Ajouter un produit / un client
- Lister les produits / les clients
- Rechercher un client par email
- Modifier le prix d'un produit

`SqliteDAO` et `MysqlDAO` héritent de `BaseDAO` et exposent les mêmes méthodes :
`ajouter_produit()`, `lister_produits()`, `modifier_prix_produit()`,
`ajouter_client()`, `lister_clients()`, `rechercher_client_par_email()`, `fermer()`.
Le code de `main.py` ne dépend donc pas de la base utilisée.

## Installation

```bash
pip install -r requirements.txt   # seulement nécessaire pour MySQL
```

## Lancement

```bash
python main.py
```

Choisir `1` pour SQLite (le fichier `boutique.db` est créé automatiquement) ou `2` pour MySQL.

### Configuration MySQL

Par défaut : `localhost:3306`, utilisateur `root`, mot de passe vide, base `boutique`
(créée automatiquement si elle n'existe pas). Modifiable via des variables d'environnement :

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=root
export MYSQL_PASSWORD=monmotdepasse
export MYSQL_DATABASE=boutique
```

## Gestion des erreurs

Toutes les erreurs de base de données (serveur inaccessible, doublon d'email, requête invalide,
module manquant) sont converties en `ErreurBaseDeDonnees` et affichées proprement par le menu
au lieu de faire planter le programme. Les requêtes sont paramétrées (pas d'injection SQL).

## SQLite vs MySQL

| Critère | SQLite | MySQL |
|---|---|---|
| Type | Embarquée (un fichier) | Serveur distant |
| Installation | Incluse dans Python | Serveur + `mysql-connector-python` |
| Placeholders SQL | `?` | `%s` |
| Clé auto-incrémentée | `INTEGER PRIMARY KEY AUTOINCREMENT` | `INT AUTO_INCREMENT` |
| Cas d'usage | Petits projets, tests, local | Multi-utilisateurs, production |
