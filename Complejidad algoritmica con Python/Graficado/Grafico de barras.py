# Simpre consultar en bokeh la forma que queremos las graficas, ahi esta el codigo para hacerlo rapido

from bokeh.models import ColumnDataSource
from bokeh.palettes import Bright6
from bokeh.plotting import figure, show
from bokeh.transform import factor_cmap


if __name__ == "__main__":
    total_values = int(input("Cuantas barras vas a graficar: "))
    x_values = list(range(total_values))
    y_values = []
    
    for i in x_values:
        value = int(input(f"Cual es el valor de la barra numero {i}: "))
        y_values.append(value)
    
    source = ColumnDataSource(data = dict(x_values = x_values, y_values = y_values))
    fig = figure(x_range = [str(x) for x in x_values], height = 350, toolbar_location = None, title = "Prueba")
    fig.vbar(x = 'x_values', top = 'y_values', width = 1, source = source, legend_field = "x_values", line_color = 'white', fill_color = factor_cmap('x_values', palette = Bright6, factors = [str(x) for x in x_values]))
    fig.xgrid.grid_line_color = None
    fig.y_range.start = 0
    fig.y_range.end = max(y_values) + 1
    fig.legend.orientation = "horizontal"
    fig.legend.location = "top_center"

    show(fig)