"""Interface commune aux deux DAO (SQLite et MySQL) + exception métier."""
from abc import ABC, abstractmethod


class ErreurBaseDeDonnees(Exception):
    """Erreur d'accès à la base (base inaccessible, requête invalide, doublon...)."""


class BaseDAO(ABC):
    """Contrat que sqlite_dao.py et mysql_dao.py doivent respecter."""

    @abstractmethod
    def ajouter_produit(self, produit): ...

    @abstractmethod
    def lister_produits(self): ...

    @abstractmethod
    def modifier_prix_produit(self, id_produit, nouveau_prix): ...

    @abstractmethod
    def ajouter_client(self, client): ...

    @abstractmethod
    def lister_clients(self): ...

    @abstractmethod
    def rechercher_client_par_email(self, email): ...

    @abstractmethod
    def fermer(self): ...
