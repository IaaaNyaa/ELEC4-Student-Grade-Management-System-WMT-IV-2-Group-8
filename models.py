class Student:
    """Stores one student's name and two assessment scores."""

    def __init__(self, student_id, name, score1, score2):
        self.student_id = student_id
        self.name = name
        self.score1 = score1
        self.score2 = score2

    def calculate_average(self):
        """Return the average of the two assessment scores."""
        return (self.score1 + self.score2) / 2

    def get_status(self, passing_threshold=75):
        """Return Pass or Fail based on the stated threshold."""
        return "Pass" if self.calculate_average() >= passing_threshold else "Fail"


class GradeBook:
    """Manages student records and validates submitted scores."""

    PASSING_THRESHOLD = 75
    MIN_SCORE = 0
    MAX_SCORE = 100

    def __init__(self):
        self.students = []
        self.next_id = 1

    def add_student(self, name, score1, score2):
        name = str(name).strip()
        if not name:
            raise ValueError("Student name cannot be blank.")

        try:
            first = float(score1)
            second = float(score2)
        except (TypeError, ValueError):
            raise ValueError("Both scores must be valid numbers.")

        for score in (first, second):
            if not self.MIN_SCORE <= score <= self.MAX_SCORE:
                raise ValueError("Scores must be between 0 and 100.")

        student = Student(self.next_id, name, first, second)
        self.students.append(student)
        self.next_id += 1
        return student

    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                return True
        return False

    def clear(self):
        self.students.clear()
        self.next_id = 1
