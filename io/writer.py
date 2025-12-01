import os
from tabulate import tabulate

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Writer:
    @staticmethod
    def write_results(nodes, elements, path="result.txt"):
        path = os.path.join(BASE_DIR, path)


        # 1) Nodal Displacements
        disp_table = []
        for node in nodes.values():
            ux, uy = node.U
            disp_table.append([
                node.ID,
                f"{ux:.6e}",
                f"{uy:.6e}"
            ])

        # 2) Support Reactions
        react_table = []
        for node in nodes.values():
            if node.constrain[0] or node.constrain[1]:
                rx, ry = node.R
                rx = 0 if rx is None else rx
                ry = 0 if ry is None else ry
                react_table.append([
                    node.ID,
                    f"{rx:.6e}",
                    f"{ry:.6e}"
                ])

        # 3) Element results
        elem_table = []
        for el in elements:
            N = el.N[0]
            sigma = el.sigma
            state = "Tension" if el.tension else "Compression"
            elem_table.append([
                el.ID,
                f"{N:.6e}",
                f"{sigma:.6e}",
                state,
                el.phase
            ])

        # write
        with open(path, "w") as f:
            f.write("2D Truss Analysis Results\n")
            f.write("="*40 + "\n\n")

            # Table 1
            f.write("Nodal Displacements (Ux, Uy):\n")
            f.write(tabulate(
                disp_table,
                headers=["Node", "Ux", "Uy"],
                tablefmt="grid"
            ))
            f.write("\n\n")

            # Table 2
            f.write("Support Reactions (Rx, Ry):\n")
            f.write(tabulate(
                react_table,
                headers=["Node", "Rx", "Ry"],
                tablefmt="grid"
            ))
            f.write("\n\n")

            # Table 3
            f.write("Element Axial Forces and Stresses:\n")
            f.write(tabulate(
                elem_table,
                headers=["Element", "N", "Sigma", "State", "Phase"],
                tablefmt="grid"
            ))
            f.write("\n")