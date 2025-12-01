


class BoundaryCondition:
    @staticmethod
    def apply_boundary_condition(nodes):


        constrained_dofs = []
        #displacement of constrained dof = 0
        for node in nodes.values():
            for i in (0, 1):
                if node.constrain[i]:
                    constrained_dofs.append(node.DOF[i])

        return  constrained_dofs


