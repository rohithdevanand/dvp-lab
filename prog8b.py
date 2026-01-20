from bokeh.io import show
from bokeh.plotting import figure, output_file
from bokeh.models import ColumnDataSource
from bokeh.layouts import column  # 1. Import column (or row)

output_file('figure.html')

# --- Plot 1: Scatter ---
scatter = figure(title='scatter plot', x_axis_label='xdata', y_axis_label='ydata')
scatter.circle([1, 2, 3, 4], [5, 6, 7, 8], size=20, color='red', alpha=0.5)
# Removed: show(scatter)

# --- Plot 2: Line ---
line = figure(title='line plot', x_axis_label='xdata', y_axis_label='ydata')
line.line([1, 2, 3, 4], [5, 6, 7, 8], line_width=0.5)
# Removed: show(line)

# --- Plot 3: Bar ---
bar = figure(title='bar plot', x_axis_label='xdata', y_axis_label='ydata')
data = ColumnDataSource(data=dict(x=[1, 2, 3, 4], y=[5, 6, 7, 8]))
bar.vbar(x='x', top='y', source=data, color='red', width=0.5)
# Removed: show(bar)

# 2. Fixed: Use 'column' to stack them vertically and show ONCE
layout = column(scatter, line, bar)
show(layout)