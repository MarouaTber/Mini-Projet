"""Étape 3 : implémentation MySQL (base distante `boutique`).

Nécessite : pip install mysql-connector-python
Paramètres de connexion modifiables via variables d'environnement :
MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE
"""
import os

from dao_base import BaseDAO, ErreurBaseDeDonnees
from modeles import Client, Produit

try:
    import mysql.connector
    from mysql.connector import Error as MySQLError
except ImportError:  # module non installé
    mysql = None
    MySQLError = Exception


class MysqlDAO(BaseDAO):
    def __init__(self, host=None, port=None, user=None, password=None, database=None):
        if mysql is None:
            raise ErreurBaseDeDonnees(
                "Le module mysql-connector-python n'est pas installé "
                "(pip install mysql-connector-python)."
            )
        self.config = {
            "host": host or os.getenv("MYSQL_HOST", "localhost"),
            "port": int(port or os.getenv("MYSQL_PORT", 3306)),
            "user": user or os.getenv("MYSQL_USER", "root"),
            "password": password or os.getenv("MYSQL_PASSWORD", ""),
        }
        self.database = database or os.getenv("MYSQL_DATABASE", "boutique")
        try:
            self._creer_base()
            self.conn = mysql.connector.connect(
                database=self.database, **self.config
            )
            self._creer_tables()
        except MySQLError as e:
            raise ErreurBaseDeDonnees(f"MySQL inaccessible : {e}") from e

    def _creer_base(self):
        conn = mysql.connector.connect(connection_timeout=5, **self.config)
        cur = conn.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{self.database}`")
        conn.commit()
        cur.close()
        conn.close()

    def _creer_tables(self):
        cur = self.conn.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS produits (
                   id INT AUTO_INCREMENT PRIMARY KEY,
                   nom VARCHAR(100) NOT NULL,
                   prix DECIMAL(10,2) NOT NULL CHECK (prix >= 0)
               )"""
        )
        cur.execute(
            """CREATE TABLE IF NOT EXISTS clients (
                   id INT AUTO_INCREMENT PRIMARY KEY,
                   nom VARCHAR(100) NOT NULL,
                   email VARCHAR(150) NOT NULL UNIQUE
               )"""
        )
        self.conn.commit()
        cur.close()

    def _executer(self, requete, params=()):
        """Exécute une requête et gère les erreurs de façon uniforme."""
        try:
            cur = self.conn.cursor()
            cur.execute(requete, params)
            self.conn.commit()
            return cur
        except MySQLError as e:
            self.conn.rollback()
            raise ErreurBaseDeDonnees(f"Erreur MySQL : {e}") from e

    # ---------- Produits ----------
    def ajouter_produit(self, produit):
        cur = self._executer(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
            (produit.nom, produit.prix),
        )
        produit.id = cur.lastrowid
        return produit

    def lister_produits(self):
        cur = self._executer("SELECT id, nom, prix FROM produits ORDER BY id")
        return [Produit(i, n, float(p)) for i, n, p in cur.fetchall()]

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        cur = self._executer(
            "UPDATE produits SET prix = %s WHERE id = %s", (nouveau_prix, id_produit)
        )
        return cur.rowcount > 0

    # ---------- Clients ----------
    def ajouter_client(self, client):
        cur = self._executer(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)",
            (client.nom, client.email),
        )
        client.id = cur.lastrowid
        return client

    def lister_clients(self):
        cur = self._executer("SELECT id, nom, email FROM clients ORDER BY id")
        return [Client(*ligne) for ligne in cur.fetchall()]

    def rechercher_client_par_email(self, email):
        cur = self._executer(
            "SELECT id, nom, email FROM clients WHERE email = %s", (email,)
        )
        ligne = cur.fetchone()
        return Client(*ligne) if ligne else None

    def fermer(self):
        try:
            self.conn.close()
        except MySQLError:
            pass
