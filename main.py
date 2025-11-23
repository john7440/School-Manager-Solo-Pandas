from data_factory import DataFactory
from director import Director
from address import Address

if __name__ == "__main__":
    print("\n--- Création des données ---\n")
    students = DataFactory.create_students()
    teachers = DataFactory.create_teachers()
    courses = DataFactory.create_courses(teachers)

    # Création du directeur
    director_address = Address("10 rue des jonquilles", "Paris", "75000")
    print("Directeur : Martial Bret, 55 ans,", director_address)

    # Instanciation du système
    director = Director()

    print("\n--- Système Inscription ---\n")
    # Enregistrement des étudiants
    for student in students:
        director.register_student(student)

    # Acceptation / rejet via ID
    director.accept_student(1)  # accepte Alice
    director.reject_student(3)  # refuse Charlie
    director.show_students()

    # la gestion des profs
    print("\n--- Gestion des enseignants ---\n")
    for teacher in teachers:
        director.register_teacher(teacher)

    director.accept_teacher(1)  # accepte Pierre
    director.accept_teacher(2)  # accepte Martin
    director.accept_teacher(3)  # accepte Sandra
    director.show_teachers()

    # gestion des cours
    print("\n--- Ajout des cours ---\n")
    director.add_course("Anglais", teacher_id=1, start_date="2025-02-01", end_date="2025-06-30")
    director.add_course("Mathématiques", teacher_id=2, start_date="2025-03-01", end_date="2025-07-31")
    director.add_course("Physique", teacher_id=3, start_date="2025-04-01", end_date="2025-08-31")
    director.show_courses()

    print("\n--- Inscriptions aux cours ---\n")
    director.enroll_student_in_course(student_id=1, course_id=1)  # Alice → Anglais
    director.enroll_student_in_course(student_id=3, course_id=2)  # Charlie refusé → bloqué

    print("\n--- Visualisation des cours ---\n")
    director.show_course_enrollments(1)  # Étudiants inscrits au cours d'anglais
    director.show_teacher_schedule(1)    # Emploi du temps de Pierre
    director.show_student_courses(1)     # Cours suivis par Alice

    #Sauvegarde et load datas
    print("\n--- Sauvegarde et rechargement ---\n")
    director.save_data()
    director.load_data()
    director.show_summary()

