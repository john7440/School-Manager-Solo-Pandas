# -*- coding: utf-8 -*-
"""Classe Course représentant un cours."""

from dataclasses import dataclass
from datetime import date
from teacher import Teacher

@dataclass
class Course:
    """
    Représente un cours dans le système.

    Attributs :
        name : intitulé du cours
        start_date : date de début
        end_date : date de fin
        teacher : professeur responsable (objet Teacher)
    """
    name: str
    start_date: date
    end_date: date
    teacher: Teacher

    def __str__(self) -> str:
        """
        Retourne une représentation textuelle du cours.
        """
        start = self.start_date.strftime("%Y-%m-%d")
        end = self.end_date.strftime("%Y-%m-%d")
        return (
            f"Intitulé du cours : {self.name}\n"
            f"Début             : {start}\n"
            f"Fin               : {end}\n"
            f"Professeur        : {self.teacher.first_name} {self.teacher.last_name}\n"
        )
