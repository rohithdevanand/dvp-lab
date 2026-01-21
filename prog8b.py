from bokeh.io import show, output_notebook 
from bokeh.plotting import figure 
from bokeh.models import ColumnDataSource 
# Scatter plot 
output_notebook() 
scatter = figure(title="Scatter Plot", x_axis_label='X data', y_axis_label='Y data') 
scatter.circle([1, 2, 3, 4, 5], [6, 7, 2, 4, 5], size=20, color="navy", alpha=0.5) 
show(scatter) 

# Line plot 
line = figure(title="Line Plot", x_axis_label='X data', y_axis_label='Y data') 
line.line([1, 2, 3, 4, 5], [5, 6, 7, 8, 9], line_width=2) 
show(line) 

# Bar plot 
bar = figure(title="Bar Plot", x_axis_label='X data', y_axis_label='Y data') 
data = ColumnDataSource(data=dict(x=[1, 2, 3, 4, 5], y=[5, 6, 7, 8, 9])) 
bar.vbar(x='x', top='y', width=0.5, source=data, color="navy") 
show(bar) 
