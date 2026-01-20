import matplotlib.pyplot as plt
plt.xkcd()
age=[20,18,21,22,30]
dypy=[34342,342,234234,3423234,324242]
plt.plot(age,dypy,label='python')
dyjs=[3422,342,3242,32434,342324]
plt.plot(age,dyjs,label='javascript')
dyal=[3423,4232,324423,32442,32424]
plt.plot(age,dyal,color='black',linestyle='--',label='all devs')
plt.xlabel('ages')
plt.ylabel("median salary")
plt.title('median salary ac to devs')
plt.legend()
plt.tight_layout()
plt.savefig('plot.png')
plt.show()
