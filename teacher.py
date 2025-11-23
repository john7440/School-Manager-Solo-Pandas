# -*- coding: utf-8 -*-
"""Classe Teacher héritant de Person"""

from dataclasses import dataclass
from person import Person

@dataclass
class Teacher(Person):
    """
    Représente un professeur qui
    hérite de Person et ajoute une date d’arrivée et un statut.
    """
    arrival_date: str = ""
    status: str = "pending"

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}, {self.age} ans, {self.address}, arrivé le {self.arrival_date} (status: {self.status})"

