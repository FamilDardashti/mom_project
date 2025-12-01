from math import sqrt
import numpy as np


class Element:
    def __init__(self, ID, nodes, A, material):
        self.ID = ID
        self.nodes = nodes        # list of two Node objects
        self.A = A
        self.mat = material       # Material objects

        x1, y1 = nodes[0].x, nodes[0].y
        x2, y2 = nodes[1].x, nodes[1].y

        self.length = sqrt((x2-x1)**2 + (y2-y1)**2)
        self.C = (x2-x1) / self.length
        self.S = (y2-y1) / self.length

        self.create_K()

    def create_K(self):
        C, S = self.C, self.S
        AE_L = self.mat.E * self.A / self.length

        self.K = AE_L * np.array([
            [ C*C,  C*S, -C*C, -C*S],
            [ C*S,  S*S, -C*S, -S*S],
            [-C*C, -C*S,  C*C,  C*S],
            [-C*S, -S*S,  C*S,  S*S]
        ])

    def get_global_dofs(self):
        return [
            self.nodes[0].DOF[0],
            self.nodes[0].DOF[1],
            self.nodes[1].DOF[0],
            self.nodes[1].DOF[1]
        ]
    
    def solve_f(self):
        U = [self.nodes[0].U[0],
                      self.nodes[0].U[1],
                      self.nodes[1].U[0],
                      self.nodes[1].U[1],
                      ]
        U = np.array(U, dtype=float)
        self.f = self.K @ U
    
    def solve_stress(self):
        self.N = [
            self.f[0]*self.C + self.f[1]*self.S,
            self.f[2]*self.C + self.f[3]*self.S
        ]

        self.sigma = abs(self.N[0]/self.A)
        self.tension = True if self.N[0] < 0 else False
        self.Sy = True if self.sigma > self.mat.Sy else False
        self.Su = True if self.sigma > self.mat.Su else False
        if self.Su:
            self.phase = "Fracture"
        elif self.Sy:
            self.phase = "Plastic"
        else:
            self.phase = "Elastic"




    def __repr__(self):
        return f"element: {self.ID}, nodes={self.nodes[0].ID, self.nodes[1].ID}, cross sectional area = {self.A}, material={self.mat.name} "