# -*- coding: utf-8 -*-
from dataclasses import dataclass, field
import pandas as pd
from student import Student
from teacher import Teacher

@dataclass
class Director:
    """
    Classe représentant un directeur avec persistance via pandas.
    """
    students_df: pd.DataFrame = field(
        default_factory=lambda: pd.DataFrame(columns=["id", "first_name", "last_name", "age", "status", "address"]))
    teachers_df: pd.DataFrame = field(default_factory=lambda: pd.DataFrame(
        columns=["id", "first_name", "last_name", "age", "arrival_date", "status", "address"]))
    courses_df: pd.DataFrame = field(
        default_factory=lambda: pd.DataFrame(columns=["id", "name", "teacher_id", "start_date", "end_date"]))
    enrollments_df: pd.DataFrame = field(default_factory=lambda: pd.DataFrame(columns=["student_id", "course_id"]))

    def _generate_id(self, df: pd.DataFrame) -> int:
        """Génère un nouvel ID auto-incrémenté pour un DataFrame donné."""
        if df.empty:
            return 1
        return int(df["id"].max()) + 1

    # --- Gestion des étudiants ---
    def register_student(self, student: Student):
        new_id = self._generate_id(self.students_df)
        self.students_df = pd.concat([self.students_df, pd.DataFrame([{
            "id": new_id,
            "first_name": student.first_name,
            "last_name": student.last_name,
            "age": student.age,
            "status": student.status,
            "address": str(student.address)
        }])], ignore_index=True)
        self.save_data()
        print(f"Candidature enregistrée pour {student.first_name} {student.last_name} avec ID {new_id} !")

    def accept_student(self, student_id: int):
        if student_id in self.students_df["id"].values:
            self.students_df.loc[self.students_df["id"] == student_id, "status"] = "accepted"
            self.save_data()
            print(f"Étudiant avec ID {student_id} a été accepté!")
        else:
            print(f"Étudiant avec ID {student_id} introuvable.")

    def reject_student(self, student_id: int):
        if student_id in self.students_df["id"].values:
            self.students_df.loc[self.students_df["id"] == student_id, "status"] = "rejected"
            self.save_data()
            print(f"Étudiant avec ID {student_id} a été refusé.")
        else:
            print(f"Étudiant avec ID {student_id} introuvable.")

    def show_students(self):
        print("\nÉtudiants acceptés :")
        print(self.students_df[self.students_df["status"] == "accepted"].to_string(index=False))
        print("\nÉtudiants en attente :")
        print(self.students_df[self.students_df["status"] == "pending"].to_string(index=False))

    # --- Gestion des enseignants ---
    def register_teacher(self, teacher: Teacher):
        new_id = self._generate_id(self.teachers_df)
        self.teachers_df = pd.concat([self.teachers_df, pd.DataFrame([{
            "id": new_id,
            "first_name": teacher.first_name,
            "last_name": teacher.last_name,
            "age": teacher.age,
            "arrival_date": teacher.arrival_date,
            "status": teacher.status,
            "address": str(teacher.address)
        }])], ignore_index=True)
        self.save_data()
        print(f"Candidature enregistrée pour {teacher.first_name} {teacher.last_name} avec ID {new_id} !")

    def accept_teacher(self, teacher_id: int):
        if teacher_id in self.teachers_df["id"].values:
            self.teachers_df.loc[self.teachers_df["id"] == teacher_id, "status"] = "accepted"
            self.save_data()
            print(f"Professeur avec ID {teacher_id} a été accepté.")
        else:
            print(f"Professeur avec ID {teacher_id} introuvable.")

    def reject_teacher(self, teacher_id: int):
        if teacher_id in self.teachers_df["id"].values:
            self.teachers_df.loc[self.teachers_df["id"] == teacher_id, "status"] = "rejected"
            self.save_data()
            print(f"Professeur avec ID {teacher_id} a été refusé.")
        else:
            print(f"Professeur avec ID {teacher_id} introuvable.")

    def show_teachers(self):
        print("\nProfesseurs acceptés :")
        print(self.teachers_df[self.teachers_df["status"] == "accepted"].to_string(index=False))
        print("\nProfesseurs en attente :")
        print(self.teachers_df[self.teachers_df["status"] == "pending"].to_string(index=False))

    # --- Gestion des cours ---
    def is_teacher_available(self, teacher_id, start_date, end_date):
        """Vérifie si un professeur est disponible sur un créneau donné."""
        teacher_courses = self.courses_df[self.courses_df["teacher_id"] == teacher_id]
        for _, row in teacher_courses.iterrows():
            if not (pd.to_datetime(end_date) < pd.to_datetime(row["start_date"]) or
                    pd.to_datetime(start_date) > pd.to_datetime(row["end_date"])):
                return False
        return True

    def add_course(self, name: str, teacher_id: int, start_date, end_date):
        new_id = self._generate_id(self.courses_df)
        if not self.is_teacher_available(teacher_id, start_date, end_date):
            teacher = self.teachers_df[self.teachers_df["id"] == teacher_id]
            print(f"Conflit d'emploi du temps : {teacher.iloc[0]['first_name']} {teacher.iloc[0]['last_name']} est déjà occupé.")
            return
        self.courses_df = pd.concat([self.courses_df, pd.DataFrame([{
            "id": new_id,
            "name": name,
            "teacher_id": teacher_id,
            "start_date": start_date,
            "end_date": end_date
        }])], ignore_index=True)
        self.save_data()
        print(f"Le cours {name} a été ajouté avec ID {new_id}.")

    def remove_course(self, course_id: int):
        if course_id in self.courses_df["id"].values:
            self.courses_df = self.courses_df[self.courses_df["id"] != course_id]
            self.save_data()
            print(f"Le cours avec ID {course_id} a été supprimé.")
        else:
            print(f"Le cours avec ID {course_id} introuvable.")

    def show_courses(self):
        print("\n==== Liste des cours ====")
        print(self.courses_df.to_string(index=False))

    # --- Relations et emploi du temps ---
    def enroll_student_in_course(self, student_id: int, course_id: int):
        student = self.students_df[self.students_df["id"] == student_id]
        course = self.courses_df[self.courses_df["id"] == course_id]

        if student.empty or student.iloc[0]["status"] != "accepted":
            print("Étudiant non accepté, inscription refusée.")
            return
        if course.empty:
            print("Cours introuvable.")
            return
        if not self.enrollments_df[
            (self.enrollments_df["student_id"] == student_id) &
            (self.enrollments_df["course_id"] == course_id)
        ].empty:
            print("Étudiant déjà inscrit à ce cours.")
            return

        self.enrollments_df = pd.concat([self.enrollments_df, pd.DataFrame([{
            "student_id": student_id,
            "course_id": course_id
        }])], ignore_index=True)
        self.save_data()
        print(f"Étudiant {student.iloc[0]['first_name']} inscrit au cours {course.iloc[0]['name']}.")

    def show_course_enrollments(self, course_id: int):
        course = self.courses_df[self.courses_df["id"] == course_id]
        if course.empty:
            print(f"Cours avec ID {course_id} introuvable.")
            return
        enrolled = self.enrollments_df[self.enrollments_df["course_id"] == course_id]
        if enrolled.empty:
            print(f"Aucun étudiant inscrit au cours {course.iloc[0]['name']}.")
            return
        students = self.students_df[self.students_df["id"].isin(enrolled["student_id"])]
        print(f"\nÉtudiants inscrits au cours {course.iloc[0]['name']} :")
        print(students.to_string(index=False))

    def show_teacher_schedule(self, teacher_id: int):
        teacher = self.teachers_df[self.teachers_df["id"] == teacher_id]
        if teacher.empty:
            print(f"Professeur avec ID {teacher_id} introuvable.")
            return

        teacher_name = f"{teacher.iloc[0]['first_name']} {teacher.iloc[0]['last_name']}"
        teacher_courses = self.courses_df[self.courses_df["teacher_id"] == teacher_id]

        if teacher_courses.empty:
            print(f"{teacher_name} n'a aucun cours assigné.")
            return

        print(f"\nEmploi du temps de {teacher_name} :")
        for _, course in teacher_courses.iterrows():
            print(f"- {course['name']} ({course['start_date']} → {course['end_date']})")

            enrolled = self.enrollments_df[self.enrollments_df["course_id"] == course["id"]]
            if enrolled.empty:
                print("  Aucun étudiant inscrit.")
            else:
                students = self.students_df[self.students_df["id"].isin(enrolled["student_id"])]
                print("  Étudiants inscrits :")
                for _, student in students.iterrows():
                    print(f"    • {student['first_name']} {student['last_name']}")

    def show_student_courses(self, student_id: int):
        student = self.students_df[self.students_df["id"] == student_id]
        if student.empty:
            print(f"Étudiant avec ID {student_id} introuvable.")
            return

        student_name = f"{student.iloc[0]['first_name']} {student.iloc[0]['last_name']}"
        enrolled = self.enrollments_df[self.enrollments_df["student_id"] == student_id]

        if enrolled.empty:
            print(f"{student_name} n'est inscrit à aucun cours.")
            return

        courses = self.courses_df[self.courses_df["id"].isin(enrolled["course_id"])]
        print(f"\nCours suivis par {student_name} :")
        for _, course in courses.iterrows():
            print(f"- {course['name']} ({course['start_date']} → {course['end_date']})")

    def show_summary(self):
        print("\n====== Résumé global =======")
        print("\nÉtudiants :")
        if not self.students_df.empty:
            print(self.students_df["status"].value_counts())
        else:
            print("Aucun étudiant enregistré.")

        print("\nEnseignants :")
        if not self.teachers_df.empty:
            print(self.teachers_df["status"].value_counts())
        else:
            print("Aucun enseignant enregistré.")

        print("\nCours :")
        if not self.courses_df.empty:
            print(f"Nombre total de cours : {len(self.courses_df)}")
        else:
            print("Aucun cours enregistré.")

        print("\nInscriptions :")
        if not self.enrollments_df.empty:
            print(f"Nombre total d'inscriptions : {len(self.enrollments_df)}")
        else:
            print("Aucune inscription enregistrée.")

    # --- Persistance des données ---
    def save_data(self):
        self.students_df.to_csv("students.csv", index=False)
        self.teachers_df.to_csv("teachers.csv", index=False)
        self.courses_df.to_csv("courses.csv", index=False)
        self.enrollments_df.to_csv("enrollments.csv", index=False)
        print("==== Données sauvegardées ====")

    def load_data(self):
        self.students_df = pd.read_csv("students.csv")
        self.teachers_df = pd.read_csv("teachers.csv")
        self.courses_df = pd.read_csv("courses.csv")
        self.enrollments_df = pd.read_csv("enrollments.csv")
        print("==== Données chargées ====")
