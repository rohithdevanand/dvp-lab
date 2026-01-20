from sklearn.datasets import load_iris
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
iris=load_iris()
iris_df=pd.DataFrame(data=np.c_[iris['data'],iris['target']],columns=iris['feature_names']+['target'])
plt.figure(figsize=(10,6))
sns.violinplot(x='target',y='sepal length (cm)',data=iris_df,palette='bright')
plt.title('violin plot from sepal length')
plt.show()