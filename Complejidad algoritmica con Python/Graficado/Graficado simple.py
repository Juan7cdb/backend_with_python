# Simpre consultar en bokeh la forma que queremos las graficas, ahi esta el codigo para hacerlo rapido

from bokeh.plotting import figure, output_file, show


if __name__ == "__main__":
    output_file("graficado simple.html")
    fig = figure()
    total_values = int(input("Cuantos valores quieres graficar: "))
    x_values = list(range(total_values))
    y_values = []
    
    for i in x_values:
        value = int(input(f" Valor Y para {i}: "))
        y_values.append(value)
        
    fig.line(x_values, y_values, line_width=3)
    show(fig)
