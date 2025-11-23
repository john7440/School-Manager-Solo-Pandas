#!/usr/bin/env python
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from abc import ABC
from address import Address

@dataclass
class Person(ABC):
    """
    Classe représentant une personne (abstraite)

    Attributs :
        first_name : prénom de la personne
        last_name : nom de la personne
        age : âge de la personne
        address : adresse de la personne (objet Address)
    """

    first_name: str
    last_name: str
    age: int
    address: Address

    def __str__(self) -> str:
        """
        Affichage print d'une personne
        """
        return f"{self.first_name} {self.last_name}, {self.age} ans, {self.address}"

    def __repr__(self) -> str:
        """
        Affichage dev
        """
        return (f"Person({self.first_name!r}, {self.last_name!r}, "
                f"{self.age!r}, {self.address!r})")
