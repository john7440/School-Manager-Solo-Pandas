# -*- coding: utf-8 -*-
"""Classe Address pour gérer les adresses."""

from dataclasses import dataclass

@dataclass
class Address:
    """
    Représente une adresse postale simple.
    """
    street: str
    city: str
    zipcode: str

    def __str__(self) -> str:
        """
        Retourne une représentation textuelle de l'adresse.
        """
        return f"{self.street}, {self.city} {self.zipcode}"
