
import pandas as pd

print(pd.__version__)

#Create a simple Pandas Series from a list:
a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)
#With the index argument, you can name your own labels.
myvar = pd.Series(a, index = ["x", "y", "z"])

print(myvar)

#The keys of the dictionary become the labels.
print("----Series with dictionary----")
calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories)
print(myvar)
#creating DATA FRAME
print("---DATA FRAME---")
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

mydf = pd.DataFrame(data)
print(mydf)
print("data in series")
mydf2=pd.Series(data)
print(mydf2)




