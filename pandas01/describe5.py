#step-1 sample data frame
import pandas as pd

data={
    "Name":['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age":[28,34,22,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,78,92,88,95,80,89]

}
df=pd.DataFrame(data)
print("Sample Dataframe")
print(df)
print("Descriptive statistics")
print(df.describe())

# output
# Sample Dataframe
#         Name  Age  Salary  Performance Score
# 0        Ram   28   50000                 85
# 1      Shyam   34   60000                 90
# 2  Ghanshyam   22   45000                 78
# 3  Dhanshyam   30   52000                 92
# 4      Aditi   29   49000                 88
# 5    Jagdish   40   70000                 95
# 6        Raj   25   48000                 80
# 7     Simran   32   58000                 89
# Descriptive statistics
#              Age        Salary  Performance Score
# count   8.000000      8.000000           8.000000                  total null rows
# mean   30.000000  54000.000000          87.125000                  average
# std     5.529144   8194.074514           5.817154                  standard devuation  -> small and large
# min    22.000000  45000.000000          78.000000                  min
# 25%    27.250000  48750.000000          83.750000                  minimum 25%
# 50%    29.500000  51000.000000          88.500000                  median of sorted
# 75%    32.500000  58500.000000          90.500000                  highest 25%
# max    40.000000  70000.000000          95.000000                  maximum