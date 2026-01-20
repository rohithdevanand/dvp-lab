from bokeh.plotting import figure,show,output_file
output_file('gfg.html')
graph=figure(title='bokeh plotting')
x=[1,2,3,4]
y=[5,6,7,8]
graph.line(x,y)
show(graph) 