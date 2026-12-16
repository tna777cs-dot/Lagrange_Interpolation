import matplotlib.pyplot as plt
import sympy as sp

class InputHandler:
    def __init__(self):
        self.n = 0
        self.points = []
        
    def get_number_of_points(self):
        while True:
            try:
                self.n = int(input("Enter number of points: "))

                if self.n > 0:
                    return self.n

                else:
                    print("Number of points must be positive.")

            except ValueError:
                print("Please enter a valid integer.")

    def get_points(self):
        for i in range(self.n):
            while True:
                try:
                    x = float(input(f"Enter x{i}: "))
                    y = float(input(f"Enter f(x{i}): "))

                    duplicate = False
                
                    for p in self.points:
                        if p["x"] == x:
                            duplicate = True

                            break 

                    if duplicate:
                        print("This x already exists. Try again.")

                        continue

                    point = {"x": x, "y": y}
                    self.points.append(point)

                    break
                    
                except ValueError:
                    print("Please enter a valid number.")

    def get_x_value(self):
        while True:
            try:
                x_value = float(input("Enter x value: "))

                return x_value
            
            except ValueError:
                print("Please enter a valid number.")


class LagrangeInterpolator:
    def __init__(self, points):
        self.points = points
        self.n = len(points)
        self.x = sp.Symbol('x')

    def Lagrange_i(self):
        result = []
        for i in range(self.n):
            L = 1
            for j in range(self.n):
                if j != i:
                    # Convert decimal numbers to exact fractions for proper mathematical display.
                    xj = sp.Rational(str(self.points[j]["x"]))
                    xi = sp.Rational(str(self.points[i]["x"]))

                    L *= (self.x - xj) / (xi - xj)

            result.append(L)

        return result

    def Lagrange_terms(self):
        terms = []
        per_L = self.Lagrange_i()
        for i in range(self.n):
            yi = sp.Rational(str(self.points[i]["y"]))
            terms.append(yi * per_L[i])

        return terms

    def Lagrange_sum(self):
        return sp.expand(sum(self.Lagrange_terms()))

    def put_value(self, x_value):
        polynomial = self.Lagrange_sum()

        return polynomial.subs(self.x, x_value)


class TablePrinter:
    def __init__(self, points, basis, terms, polynomial, x_value, result):
        self.points = points
        self.basis = basis
        self.terms = terms
        self.polynomial = polynomial
        self.x_value = x_value
        self.result = result

    def draw_points_table(self, ax):
        cellText = []
        for p in self.points:
            cellText.append([p["x"], p["y"]])

        ax.table(
            cellText=cellText,
            colLabels=["x", "f(x)"],
            cellLoc="center",
            loc="center",
            bbox=[0.3, 0.15, 0.4, 0.7]
        )

    def draw_basis(self, ax):
        for i in range(len(self.basis)):
            ax.text(
                0.05,
                0.9 - i * 0.25,
                f"$L_{i}(x) = {sp.latex(self.basis[i])}$",
                transform=ax.transAxes,
                fontsize=14
            )

    def draw_terms(self, ax):
        terms_latex = []
        for term in self.terms:
            terms_latex.append(sp.latex(term))

        equation = " + ".join(terms_latex)

        ax.text(
            0.05,
            0.8,
            f"$P(x) = {equation}$",
            transform=ax.transAxes,
            fontsize=14
        )

    def draw_polynomial(self, ax):
        ax.text(
            0.05,
            0.8,
            f"$= {sp.latex(self.polynomial)}$",
            transform=ax.transAxes,
            fontsize=16
        )

    def print_points(self):
        fig = plt.figure(figsize=(16, 12))

        gs = fig.add_gridspec(5, 2)

        ax0 = fig.add_subplot(gs[0, :])
        ax1 = fig.add_subplot(gs[1, :])
        ax2 = fig.add_subplot(gs[2, :])
        ax3 = fig.add_subplot(gs[3, :])
        ax4 = fig.add_subplot(gs[4, 0])
        ax5 = fig.add_subplot(gs[3:, 1])

        for ax in [ax0, ax1, ax2, ax3, ax4]:
            ax.axis("off")

        self.draw_points_table(ax0)
        self.draw_basis(ax1)
        self.draw_terms(ax2)
        self.draw_polynomial(ax3)
        self.draw_result(ax4, self.x_value, self.result)
        self.draw_graph(ax5)

        plt.tight_layout()
        plt.show()
    
    def draw_result(self, ax, x_value, result):
        ax.text(
            0.05,
            0.5,
            f"$P({x_value}) = {sp.latex(result)}$",
            transform=ax.transAxes,
            fontsize=16
        )

    def draw_graph(self, ax):
        x_values = [p["x"] for p in self.points]

        x_min = min(x_values)
        x_max = max(x_values)

        x_range = [x_min + i * (x_max - x_min) / 200 for i in range(201)]

        y_range = [
            float(self.polynomial.subs("x", x))
            for x in x_range
        ]

        ax.plot(x_range, y_range, label="P(x)")
        ax.scatter(
            x_values,
            [p["y"] for p in self.points],
            color="red",
            label="Data points"
        )

        ax.set_title("Lagrange Interpolation")
        ax.set_xlabel("x")
        ax.set_ylabel("P(x)")
        ax.grid(True)
        ax.legend()


handler = InputHandler()
handler.get_number_of_points()
handler.get_points()

interpolator = LagrangeInterpolator(handler.points)

x_value = handler.get_x_value()
result = interpolator.put_value(x_value)

printer = TablePrinter(
    handler.points,
    interpolator.Lagrange_i(),
    interpolator.Lagrange_terms(),
    interpolator.Lagrange_sum(),
    x_value,
    result
)

printer.print_points()