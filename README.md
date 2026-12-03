# Gestion scolaire avec Python et pandas

Adaptation individuelle en Python d’un projet de groupe de gestion scolaire. Les élèves, enseignants, cours et inscriptions sont gérés dans des `DataFrame` pandas et sauvegardés en CSV.

## Fonctionnalités

- Enregistrer les demandes d’inscription des élèves et des enseignants, puis les accepter ou les refuser.
- Ajouter des cours à un enseignant disponible et inscrire les élèves acceptés.
- Consulter les inscrits d’un cours, l’emploi du temps d’un enseignant et les cours d’un élève.
- Sauvegarder puis recharger les quatre tables CSV.

## Installation et utilisation

Prérequis : Python 3 et pandas. Dans un environnement virtuel activé, depuis la racine du dépôt :

```bash
python -m pip install pandas
python main.py
```

[`main.py`](main.py) déroule une démonstration prédéfinie, sans menu interactif. Il génère de nouvelles données d’exemple puis **réécrit** `students.csv`, `teachers.csv`, `courses.csv` et `enrollments.csv` dans le dossier courant. Faites une copie avant de lancer la démonstration si vous avez modifié ces fichiers.

## Structure

- [`director.py`](director.py) : gestion des tables, règles d’inscription et sauvegarde CSV.
- [`data_factory.py`](data_factory.py) : création des exemples.
- [`doc/`](doc/) : spécifications et diagrammes du projet d’origine.

Le projet de groupe d’origine a été réalisé avec Rafael Da Silva, Rémi Campistron, Rafaël Ducasse et Théo Sarhane.
