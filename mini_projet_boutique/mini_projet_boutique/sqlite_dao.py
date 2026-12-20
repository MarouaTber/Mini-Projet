"""Étape 2 : implémentation SQLite (base embarquée boutique.db)."""
import sqlite3

from dao_base import BaseDAO, ErreurBaseDeDonnees
from modeles import Client, Produit


class SqliteDAO(BaseDAO):
    def __init__(self, chemin="boutique.db"):
        try:
            self.conn = sqlite3.connect(chemin)
            self._creer_tables()
        except sqlite3.Error as e:
            raise ErreurBaseDeDonnees(f"SQLite inaccessible : {e}") from e

    def _creer_tables(self):
        cur = self.conn.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS produits (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nom TEXT NOT NULL,
                   prix REAL NOT NULL CHECK (prix >= 0)
               )"""
        )
        cur.execute(
            """CREATE TABLE IF NOT EXISTS clients (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nom TEXT NOT NULL,
                   email TEXT NOT NULL UNIQUE
               )"""
        )
        self.conn.commit()

    def _executer(self, requete, params=()):
        """Exécute une requête et gère les erreurs de façon uniforme."""
        try:
            cur = self.conn.cursor()
            cur.execute(requete, params)
            self.conn.commit()
            return cur
        except sqlite3.Error as e:
            self.conn.rollback()
            raise ErreurBaseDeDonnees(f"Erreur SQLite : {e}") from e

    # ---------- Produits ----------
    def ajouter_produit(self, produit):
        cur = self._executer(
            "INSERT INTO produits (nom, prix) VALUES (?, ?)",
            (produit.nom, produit.prix),
        )
        produit.id = cur.lastrowid
        return produit

    def lister_produits(self):
        cur = self._executer("SELECT id, nom, prix FROM produits ORDER BY id")
        return [Produit(*ligne) for ligne in cur.fetchall()]

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        cur = self._executer(
            "UPDATE produits SET prix = ? WHERE id = ?", (nouveau_prix, id_produit)
        )
        return cur.rowcount > 0

    # ---------- Clients ----------
    def ajouter_client(self, client):
        cur = self._executer(
            "INSERT INTO clients (nom, email) VALUES (?, ?)",
            (client.nom, client.email),
        )
        client.id = cur.lastrowid
        return client

    def lister_clients(self):
        cur = self._executer("SELECT id, nom, email FROM clients ORDER BY id")
        return [Client(*ligne) for ligne in cur.fetchall()]

    def rechercher_client_par_email(self, email):
        cur = self._executer(
            "SELECT id, nom, email FROM clients WHERE email = ?", (email,)
        )
        ligne = cur.fetchone()
        return Client(*ligne) if ligne else None

    def fermer(self):
        self.conn.close()
