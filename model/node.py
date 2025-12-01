import numpy as np


class Node:
    def __init__(self, ID, x, y, x_constrained=False, y_constrained=False, Fx=0.0, Fy=0.0):
        self.ID = ID
        self.x = x
        self.y = y

        self.F_ext = np.array([Fx, Fy], dtype=float)

        self.constrain = [x_constrained, y_constrained]

        self.U = np.array([None, None], dtype=float)
        self.R = np.array([None, None], dtype=float)

        self.DOF = (2*(ID-1), 2*(ID-1)+1)

    def is_constrained(self, idx):
        return self.constrain[idx]
    

    
    def __repr__(self):
        return f"node: {self.ID}, position={self.x, self.y}, DOF = {self.DOF}, displacement={self.U} "