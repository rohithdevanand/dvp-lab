import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data=np.random.normal(size=365)

index=pd.date_range(start='1/1/2022',periods=365,freq='D')
pf=pd.DataFrame(data,index=index,columns=['value'])
fig,ax=plt.subplots()
ax.plot(pf.index,pf['value'])
ax.set_xlabel('date')
ax.set_ylabel('values')
ax.set_title('time series plot')
ax.xaxis_date()
plt.show()