import numpy as np
from .io.reader import TrussReader
from .io.writer import Writer
from .model.node import Node
from .model.element import Element
from .model.material import Material
from .solver.assembly import Assemble
from .solver.boundary import BoundaryCondition
from .solver.solve import Solve

# 1) read raw data
nodes_raw = TrussReader.read_nodes()
elements_raw = TrussReader.read_elements()
materials_raw = TrussReader.read_materials()

# 2) build objects
nodes = {d["ID"]: Node(**d) for d in nodes_raw}

materials = {d["name"]: Material(**d) for d in materials_raw}

elements = []
for d in elements_raw:
    n1 = nodes[d["node_1"]]
    n2 = nodes[d["node_2"]]
    mat = materials[d["material"]]
    el = Element(d["ID"], [n1, n2], d["A"], mat)    
    elements.append(el)

# 3) solve global stiffness matrix and global forces vector
K_global, F_global = Assemble.K_global_assembling(elements, nodes)
F_global = np.array(F_global, dtype=float)
K_global = np.array(K_global, dtype=float)

# 4) apply boundary condition
constrained_dofs = BoundaryCondition.apply_boundary_condition(nodes)

# 5) solve displacement
U, nodes = Solve.solve_U(K_global, F_global, nodes, constrained_dofs)

# 6) solve reaction forces
R, nodes= Solve.solve_R(K_global, U, nodes)

# 7)solve local stiffness matrix and stress
for element in elements:
    element.solve_f()
    element.solve_stress()

# 8) write result
Writer.write_results(nodes,elements)



