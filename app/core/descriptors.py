class Name:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty")

        setattr(instance, self.name, value.strip())


class Email:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if not isinstance(value, str) or "@" not in value:
            raise ValueError("Invalid email address")

        setattr(instance, self.name, value)


class Age:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Age must be an integer")

        if not 16 <= value <= 80:
            raise ValueError("Age must be between 16 and 80")

        setattr(instance, self.name, value)