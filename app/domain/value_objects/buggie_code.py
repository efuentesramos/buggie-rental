class BuggieCode:
    def __init__(self, value: str):
        value = value.strip()

        if not value:
            raise ValueError("El código no puede estar vacío.")
        if len(value) < 3:
            raise ValueError("El código debe tener al menos 3 caracteres.")

        self.value = value

    def __str__(self):
        return self.value

    def __eq__(self, other):
        if isinstance(other, BuggieCode):
            return self.value == other.value
        if isinstance(other, str):
            return self.value == other.strip()
        return False

    def __repr__(self):
        return f'BuggieCode("{self.value}")'
