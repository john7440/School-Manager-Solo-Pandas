# -*- coding: utf-8 -*-
from datetime import date
from address import Address
from student import Student
from teacher import Teacher
from course import Course

class DataFactory:
    @staticmethod
    def create_students():
        return [
            Student(first_name="Alice", last_name="Dupont", age=20, address=Address("123 Rue de Paris", "Paris", "75001")),
            Student(first_name="Bob", last_name="Martin", age=22, address=Address("45 Avenue de Lyon", "Lyon", "69000")),
            Student(first_name="Charlie", last_name="Durand", age=21, address=Address("78 Boulevard Saint-Germain", "Paris", "75005")),
            Student(first_name="Sara", last_name="Pilven", age=21, address=Address("12 Rue Victor Hugo", "Marseille", "13001")),
            Student(first_name="John", last_name="Maier", age=21, address=Address("5 Place Bellecour", "Lyon", "69002")),
            Student(first_name="Mouli", last_name="Moulox", age=21, address=Address("20 Avenue des Champs-Élysées", "Paris", "75008")),
        ]

    @staticmethod
    def create_teachers():
        return [
            Teacher(first_name="Pierre", last_name="Dupont", age=40, address=Address("123 Rue de Paris", "Paris", "75001"), arrival_date="2020-02-10"),
            Teacher(first_name="Martin", last_name="Dumoulin", age=35, address=Address("45 Avenue de Lyon", "Lyon", "69000"), arrival_date="2015-04-10"),
            Teacher(first_name="Sandra", last_name="Dupré", age=30, address=Address("78 Boulevard Saint-Germain", "Paris", "75005"), arrival_date="2023-05-17"),
        ]

    @staticmethod
    def create_courses(teachers):
        teacher1, teacher2, teacher3 = teachers
        return [
            Course(name="Anglais", start_date=date(2025, 2, 1), end_date=date(2025, 6, 30), teacher=teacher1),
            Course(name="Mathématiques", start_date=date(2025, 3, 1), end_date=date(2025, 7, 31), teacher=teacher2),
            Course(name="Physique", start_date=date(2025, 4, 1), end_date=date(2025, 8, 31), teacher=teacher3),
        ]

