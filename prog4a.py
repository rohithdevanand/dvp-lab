import numpy as np
import matplotlib.pyplot as plt
data={'c':20,'c++':25,'java':30,'python':30}
courses=list(data.keys())
values=list(data.values())
fig=plt.figure(figsize=(10,5))
plt.bar(courses,values,color='red',width=0.5)
plt.xlabel('courses offered')
plt.ylabel('no of students enrolled')
plt.title('data of students')
plt.show()