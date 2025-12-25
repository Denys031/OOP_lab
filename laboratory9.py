class Course:
    """Base educational course."""
    def __init__(self, title: str, duration: int, **kwargs) -> None:
        """Initialize title and duration."""
        super().__init__(**kwargs)
        self.title = title
        self.duration = duration

    def outline(self) -> str:
        """Base outline method."""
        return f"{self.title} ({self.duration}h)"

    def __repr__(self) -> str:
        """Formal representation."""
        return f"Course('{self.title}', {self.duration})"


class LectureCourse(Course):
    """Theoretical course subclass."""
    def outline(self) -> str:
        return f"Theory: {super().outline()}"


class LabCourse(Course):
    """Practical course subclass."""
    def outline(self) -> str:
        return f"Practice: {super().outline()}"


class AccreditedEntity:
    """Organizational entity for accreditation."""
    def __init__(self, body: str, **kwargs) -> None:
        super().__init__(**kwargs)
        self.body = body

    def info(self) -> str:
        return f"Accredited by {self.body}"


class AccreditedLecture(LectureCourse, AccreditedEntity):
    """Multiple inheritance example."""
    def __init__(self, title: str, duration: int, body: str) -> None:
        super().__init__(title=title, duration=duration, body=body)

    def outline(self) -> str:
        return f"{super().outline()} | {self.info()}"



class A:
    """Diamond problem root[cite: 711]."""
    def msg(self) -> str:
        return "A"


class B(A):
    """Diamond problem left branch."""
    def msg(self) -> str:
        return f"B -> {super().msg()}"


class C(A):
    """Diamond problem right branch."""
    def msg(self) -> str:
        return f"C -> {super().msg()}"


class D(B, C):
    """Diamond problem resolution."""
    def msg(self) -> str:
        return f"D -> {super().msg()}"


course = AccreditedLecture("Python", 40, "ISO")
print(course.outline())
print(f"MRO: {AccreditedLecture.mro()}")

diamond = D()
print(f"Diamond resolution: {diamond.msg()}")
print(f"Diamond MRO: {D.mro()}")