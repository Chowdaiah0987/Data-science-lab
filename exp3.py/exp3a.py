import pandas as pd
import numpy as np
data = {'A': [1, 2, np.nan, 4],
        'B': [5, np.nan, np.nan, 8],
}
df = pd.DataFrame(data)
print(df.isna())
df_clean=df.dropna()
df_filled=df.fillna(0)
print(df_clean)
print(df_filled)