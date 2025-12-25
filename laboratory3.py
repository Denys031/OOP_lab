class Teacher:
    """
    A class to represent a teacher in a school system.
    """
    category: str = "Education"

    def __init__(self, name: str, subject: str, experience: int) -> None:
        """
        Initialize the teacher instance with name, subject, and experience.
        """
        self.name: str = name
        self.subject: str = subject
        self.experience: int = experience

    def get_status(self) -> str:
        """
        Determine the teacher's seniority level based on years of experience.
        """
        if self.experience > 10:
            return "Senior Teacher"
        return "Junior Teacher"

    def __str__(self) -> str:
        """
        Return a user-friendly string representation of the teacher.
        """
        return f"Teacher {self.name}, Subject: {self.subject}"

    def __repr__(self) -> str:
        """
        Return a formal developer-focused representation of the teacher.
        """
        return f"Teacher(name='{self.name}', subject='{self.subject}', experience={self.experience})"

    def __eq__(self, other: object) -> bool:
        """
        Compare two teachers based on their years of experience.
        """
        if not isinstance(other, Teacher):
            return False
        return self.experience == other.experience

teacher1 = Teacher("Oleg Petrenko", "Mathematics", 12)
teacher2 = Teacher("Anna Ivanova", "Physics", 5)
teacher3 = Teacher("Ihor Sydorov", "History", 12)

print(teacher1)
print(repr(teacher2))
print(teacher1.get_status())
print(teacher1 == teacher3)
print(teacher1 == teacher2)

print(dir(teacher1))
print(Teacher.__name__)
print(Teacher.__doc__)
print(teacher1.__class__)