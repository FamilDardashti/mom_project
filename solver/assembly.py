import numpy as np
class Assemble:
    @staticmethod
    def K_global_assembling(elements, nodes):
        n = len(nodes)
        K_global = np.zeros((2 * n, 2 * n), dtype=float)

        # create global stiffness matrix
        for element in elements:
            dofs = element.get_global_dofs()
            for i in range(4):
                for j in range(4):
                    K_global[dofs[i], dofs[j]] += element.K[i, j]


        # create global forces vector
        F_global = []
        for node in nodes.values():
            F_global.append(node.F_ext[0])
            F_global.append(node.F_ext[1])

                    
        return K_global, F_global
    





