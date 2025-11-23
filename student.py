# -*- coding: utf-8 -*-
"""Classe Student héritant de Person."""

from dataclasses import dataclass
from person import Person

@dataclass
class Student(Person):
    """
    Représente un étudiant qui
    hérite de Person et ajoute un statut
    """
    status: str = "pending"

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}, {self.age} ans, {self.address} (status: {self.status})"
