import matplotlib.pyplot as plt
department=['cse','ise','ece','me']
data=[120,140,20,40]
fig=plt.figure(figsize=(19,10))
plt.pie(data,labels=department)
plt.show()