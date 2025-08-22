
class DescriptionBuggie:

    def __init__(self, value: str):
        value = value.strip()

        # if not value:
        #     raise ValueError("La descripción no puede estar vacía.")

        if len(value) > 100:
            raise ValueError(
                "La descripción no puede tener más de 100 caracteres."
            )

        self.value = value

    def __str__(self):
        return self.value

    def __eq__(self, other):
        if isinstance(other, DescriptionBuggie):
            return self.value == other.value
        if isinstance(other, str):
            return self.value == other.strip()
        return False

    def __repr__(self):
        return f'Description("{self.value}")'
