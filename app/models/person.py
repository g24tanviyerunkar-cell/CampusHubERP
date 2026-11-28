from app.core.abc_interfaces import Person
from app.core.metaclass import ModelMeta
from app.core.descriptors import Name, Email, Age


class BasePerson(Person, metaclass=ModelMeta):

    name = Name()
    email = Email()
    age = Age()

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email