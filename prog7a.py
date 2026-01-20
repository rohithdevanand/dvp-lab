from sklearn.datasets import load_iris
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
iris=load_iris()
iris_df=pd.DataFrame(data=np.c_[iris['data'],iris['target']],columns=iris['feature_names']+['target'])
plt.figure(figsize=(10,6))
sns.scatterplot(x='sepal length (cm)',y='sepal width (cm)',hue='target',data=iris_df,palette='bright')
plt.title('scatter plot using seaborn')
plt.show()