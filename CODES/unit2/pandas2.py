import pandas as pd

# df = pd.read_csv('data.csv')

#print(df.to_string())
# print(df.head())
# print(df.tail()) 

#If your JSON code is not in a file, but in a Python Dictionary,
#you can load it into a DataFrame directly:

data = {
  "Duration":{
    "0":60,
    "1":60,
    "2":60,
    "3":45,
    "4":45,
    "5":60
  },
  "Pulse":{
    "0":110,
    "1":117,
    "2":103,
    "3":109,
    "4":117,
    "5":102
  },
  "Maxpulse":{
    "0":130,
    "1":145,
    "2":135,
    "3":175,
    "4":148,
    "5":127
  },
  "Calories":{
    "0":409,
    "1":479,
    "2":340,
    "3":282,
    "4":406,
    "5":300
  }
}

df = pd.DataFrame(data)
print("data 1 values")
print(df) 
data2={
  "Duration":
    [60,
    60,
    60,
    45,
    45,
    60],
  "Duration2":
    [60,
    60,
    60,
    45,
    45,
    60],
  "Duration3":
    [60,
    60,
    60,
    45,
    45,
    60]
  ,
  "Duration4":
    [60,
    60,
    60,
    45,
    45,
    60]
}
print("data2 values")
df2=pd.DataFrame(data2)
print(df2)

