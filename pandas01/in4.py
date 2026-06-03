import pandas as pd
# df=pd.read_json("sample_data.json")
# print("displaying the info of the data-set")
# print(df.info())
# df=pd.read_json("output.json")
# print("displaying the info of the data-set")
# print(df.info())
data={
    "Name":['Ram','Shyam','ghanshyam'],
    "Age":[10,20,30],
    "City":['Nagpur',"Mumbai",'Delhi']
}

df=pd.DataFrame(data)
print(df.info())