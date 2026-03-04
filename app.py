from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import math
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    table = []
    error = None
    graph_filename = None

    if request.method == "POST":
        try:
            function_input = request.form["function"]
            exact_input = request.form["exact"]
            x = float(request.form["x0"])
            y = float(request.form["y0"])
            h = float(request.form["h"])
            n = int(request.form["n"])

            x_values = []
            y_values = []

            for i in range(n):
                table.append((i, round(x,4), round(y,4)))
                x_values.append(x)
                y_values.append(y)

                # Safe allowed math functions
                allowed = {
                    "x": x,
                    "y": y,
                    "math": math,
                    "exp": math.exp,
                    "sin": math.sin,
                    "cos": math.cos,
                    "tan": math.tan,
                    "sqrt": math.sqrt,
                    "log": math.log,
                    "pow": pow
                }

                f_value = eval(function_input, allowed)
                y = y + h * f_value
                x = x + h

            table.append((n, round(x,4), round(y,4)))
            x_values.append(x)
            y_values.append(y)

            result = round(y, 6)

            # Exact solution calculation
            allowed_exact = {
                "x": x,
                "math": math,
                "exp": math.exp,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log": math.log,
                "pow": pow
            }

            exact_value = eval(exact_input, allowed_exact)
            error = round(abs(exact_value - y), 6)

            # Plot Graph
            plt.figure()
            plt.plot(x_values, y_values)
            plt.xlabel("x")
            plt.ylabel("y")
            plt.title("Euler Method Approximation")

            if not os.path.exists("static"):
                os.makedirs("static")

            graph_filename = "static/graph.png"
            plt.savefig(graph_filename)
            plt.close()

        except Exception as e:
            result = str(e)

    return render_template("index.html", result=result, table=table, error=error, graph=graph_filename)

if __name__ == "__main__":
    app.run(debug=True)