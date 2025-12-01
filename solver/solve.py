from math import sqrt
import numpy as np



class Solve:
    @staticmethod
    def solve_U(K_global, F_global, nodes, constrained_dofs):

        all_dofs = np.arange(K_global.shape[0])
        free_dofs = [d for d in all_dofs if d not in constrained_dofs]

        #delete constrained rows and columns
        K_ff = K_global[np.ix_(free_dofs, free_dofs)]
        F_f  = F_global[free_dofs]

        #solve : U_f = K_ff^-1 F_f
        U_f = np.linalg.solve(K_ff, F_f)

        #update U vector
        U = np.zeros_like(F_global, dtype=float)
        U[free_dofs] = U_f
        U[constrained_dofs] = 0.0      

        #update displacement nodes
        for node in nodes.values():
            node.U[0],  node.U[1] = U[node.DOF[0]], U[node.DOF[1]]

        return (U, nodes)

    @staticmethod
    def solve_R(K_global, U, nodes):
        R = K_global @ U
        #update constrained nodes reaction forces
        for node in nodes.values():
            if node.constrain[0]:
                node.R[0] = R[node.DOF[0]]
            if node.constrain[1]:
                node.R[1] = R[node.DOF[1]]

        return R, nodes