import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class TrussReader:

    #reading nodes_input.csv from io floder and return a list of node dict
    @staticmethod
    def read_nodes(path = "nodes_input.csv"):
        path = os.path.join(BASE_DIR, path)
        nodes = []
        with open(path, 'r') as f:
            reader = csv.reader(f)
            next(reader)  
            for line in reader:
                if line :
                    ID, x, y, Fx, Fy, cx, cy = line
                    nodes.append({
                        "ID": int(ID),
                        "x": float(x),
                        "y": float(y),
                        "x_constrained": bool(int(cx)),
                        "y_constrained": bool(int(cy)),
                        "Fx": float(Fx),
                        "Fy": float(Fy)
                    })
        return nodes

    #reading nodes_input.csv from io floder and return a list of element dict
    @staticmethod
    def read_elements(path = "elements_input.csv"):
        path = os.path.join(BASE_DIR, path)
        elements = []
        with open(path, 'r') as f:
            reader = csv.reader(f)
            next(reader)
            for line in reader:
                if line :
                    ID, node_1, node_2, A, material = line
                    node_1, node_2 = sorted((float(node_1),float(node_2)))
                    elements.append({
                        "ID": int(ID),
                        "node_1": node_1,
                        "node_2": node_2,
                        "A": float(A),
                        "material": str(material)
                    
                    })  
        return elements

    #reading nodes_input.csv from io floder and return a list of material dict
    @staticmethod
    def read_materials(path = "material.csv"):
        path = os.path.join(BASE_DIR, path)
        material = []
        with open(path, 'r') as f:
            reader = csv.reader(f)
            next(reader)
            for line in reader:
                if line :
                    name, E, Sy, Su = line
                    material.append({
                        "name": str(name),
                        "E": float(E)*1e+9,
                        "Sy": float(Sy)*1e+6,
                        "Su": float(Su)*1e+6

                    })
        return material
