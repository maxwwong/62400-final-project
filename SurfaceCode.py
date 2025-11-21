import numpy as np
import matplotlib.pyplot as plt

class SurfaceCode:
    def __init__(self, distance):
        self.distance = distance
        self.size = distance ** 2

        self.x_stab = []
        self.z_stab = []
        
        self.data_qubits = []

        self.neighbors = {}
        self.errors = {}

        self.construct_lattice()

    def construct_lattice(self):
        distance = self.distance

        for x in range(distance):
            for y in range(distance):
                if (x + y) % 2 == 0:
                    self.data_qubits.append((x, y))
                else:
                    if x % 2 == 0:
                        self.z_stab.append((x, y))
                    else:
                        self.x_stab.append((x, y))

        for coordinate in self.x_stab + self.z_stab:
            self.neighbors[coordinate] = []

            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                qubit_coordinate = (coordinate[0] + dx, coordinate[1] + dy)

                if qubit_coordinate in self.data_qubits:
                    self.neighbors[coordinate].append(qubit_coordinate)

    def apply_errors(self, p):
        self.errors = {}
        # at some point need to change this for comparison
        for qubit in self.data_qubits:
            r = np.random.random()
            
            if r < p:
                self.errors[qubit] = np.random.choice(["X", "Y", "Z"])

    def compute_syndrome(self):
        x_syndrome = {}
        z_syndrome = {}

        for s in self.z_stab:
            flips = 0
            for q in self.neighbors[s]:
                if self.errors.get(q) in ["X", "Y"]:
                    flips ^= 1
            z_syndrome[s] = flips

        for s in self.x_stab:
            flips = 0
            for q in self.neighbors[s]:
                if self.errors.get(q) in ["Y", "Z"]:
                    flips ^= 1

            x_syndrome[s] = flips

        self.x_syndrome = x_syndrome
        self.z_syndrome = z_syndrome
        return x_syndrome, z_syndrome

    def plot_lattice(self):
        fig, ax = plt.subplots(figsize=(6,6))

        for stab, neighs in self.neighbors.items():
            sx, sy = stab
            for (dx, dy) in neighs:
                ax.plot([sx, dx], [sy, dy],
                        color="gray", alpha=0.35, linewidth=1)

        # Data qubits
        xs = [x for (x,y) in self.data_qubits]
        ys = [y for (x,y) in self.data_qubits]
        ax.scatter(xs, ys, s=180, color="black", label="Data")

        # X stabilizers
        xs = [x for (x,y) in self.x_stab]
        ys = [y for (x,y) in self.x_stab]
        ax.scatter(xs, ys, s=180, marker="s", color="royalblue",
                edgecolors="black", linewidths=0.6, label="X-stab")

        # Z stabilizers
        xs = [x for (x,y) in self.z_stab]
        ys = [y for (x,y) in self.z_stab]
        ax.scatter(xs, ys, s=180, marker="D", color="firebrick",
                edgecolors="black", linewidths=0.6, label="Z-stab")

        ax.set_aspect("equal", "box")
        ax.set_xticks(range(self.distance))
        ax.set_yticks(range(self.distance))
        ax.grid(alpha=0.2)
        ax.set_title(f"Surface Code Lattice (d={self.distance})")
        ax.legend(loc="upper right")
        plt.tight_layout()
        plt.show()

    def plot_syndrome(self):

        fig, ax = plt.subplots(figsize=(6,6))

        for stab, neighs in self.neighbors.items():
            sx, sy = stab
            for (dx, dy) in neighs:
                ax.plot([sx, dx], [sy, dy],
                        color="gray", alpha=0.35, linewidth=1)

        xs = [x for (x,y) in self.data_qubits]
        ys = [y for (x,y) in self.data_qubits]
        ax.scatter(xs, ys, s=180, color="black", label="Data")

        xs_normal = []
        ys_normal = []
        xs_defect = []
        ys_defect = []

        for (x, y) in self.x_stab:
            if self.x_syndrome.get((x, y), 0) == 1:
                xs_defect.append(x)
                ys_defect.append(y)
            else:
                xs_normal.append(x)
                ys_normal.append(y)

        ax.scatter(xs_normal, ys_normal, s=180, marker="s",
                   color="royalblue", edgecolors="black",
                   linewidths=0.6, label="X-stab")

        ax.scatter(xs_defect, ys_defect, s=180, marker="s",
                   color="cyan", edgecolors="black",
                   linewidths=1.2, label="X-syndrome")

        xs_normal = []
        ys_normal = []
        xs_defect = []
        ys_defect = []

        for (x, y) in self.z_stab:
            if self.z_syndrome.get((x, y), 0) == 1:
                xs_defect.append(x)
                ys_defect.append(y)
            else:
                xs_normal.append(x)
                ys_normal.append(y)

        ax.scatter(xs_normal, ys_normal, s=180, marker="D",
                   color="firebrick", edgecolors="black",
                   linewidths=0.6, label="Z-stab")

        ax.scatter(xs_defect, ys_defect, s=180, marker="D",
                   color="yellow", edgecolors="black",
                   linewidths=1.2, label="Z-syndrome")

        ax.set_aspect("equal", "box")
        ax.set_xticks(range(self.distance))
        ax.set_yticks(range(self.distance))
        ax.grid(alpha=0.2)
        ax.set_title(f"Syndrome Pattern (d={self.distance})")
        ax.legend(loc="upper right")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    lat = SurfaceCode(distance=5)
    lat.apply_errors(p=.20)
    
    print(lat.compute_syndrome())
    lat.plot_lattice()
    lat.plot_syndrome()
