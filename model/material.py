class Material:
    def __init__(self, name, E:float, Sy:float, Su:float):
        self.name = name
        self.E = E
        self.Sy = Sy
        self.Su = Su

    def __repr__(self):
        return f"Material: {self.name}, E={self.E}, Sy={self.Sy}, Su={self.Su}"