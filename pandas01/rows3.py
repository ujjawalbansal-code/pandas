#head() tail()
#head(n)    first n row display de dega dataframe ki  bydefault 5
#tail(n)    last 
import pandas as pd
df = pd.read_json("sample_data.json")
print('Display 10 rows of first')
print(df.head(10))
print('Display 5 rows of Last')
print(df.tail())
