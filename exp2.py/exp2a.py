import requests
import pandas as pd
url = "https://raw.githubusercontent.com/selva86/datasets/master/College.csv"
response = requests.get(url)
from io import StringIO
df = pd.read_csv(StringIO(response.text))
print(df.head())