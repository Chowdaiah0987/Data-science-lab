import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
sns.boxplot(data=np.random.randn(200, 3))
plt.title("Box Plot")
plt.show()