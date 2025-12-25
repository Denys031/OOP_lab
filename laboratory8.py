class Student:
    """
    A class to represent a student using encapsulation.
    """

    def __init__(self, name: str, group: str, student_id: str) -> None:
        """
        Initialize public, protected, and private attributes.
        """
        self.name: str = name              
        self._group: str = group          
        self.__id: str = student_id         

    @property
    def student_id(self) -> str:
        """
        Return the hidden student ID.
        """
        return self.__id

    @student_id.setter
    def student_id(self, new_id: str) -> None:
        """
        Set a new ID if it is at least 5 characters long.
        """
        if len(new_id) >= 5:
            self.__id = new_id
        else:
            print("Error: ID is too short!")

    @student_id.deleter
    def student_id(self) -> None:
        """
        Reset the student ID.
        """
        print("ID has been removed.")
        self.__id = "None"




s = Student("Oleg", "KI-21", "ST12345")


print(f"Name: {s.name}")          
print(f"Group: {s._group}")       
# print(s.__id)                  


print(f"ID via property: {s.student_id}")

s.student_id = "ST99"             
s.student_id = "ST99887"         
print(f"New ID: {s.student_id}")

del s.student_id
print(f"ID after delete: {s.student_id}")


print("\nAttributes in dir():", dir(s))