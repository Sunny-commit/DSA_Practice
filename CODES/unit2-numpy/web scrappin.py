from urllib.request import urlopen

# Correct URL with standard quotes
url = "https://www.flipkart.com/"

# Open the URL and read the HTML content
with urlopen(url) as page:
    html = page.read().decode("utf-8")

# Find the title tag and extract the title text
start_index = html.find("<title>") + len("<title>")
end_index = html.find("</title>")
title = html[start_index:end_index]

# Print the extracted title
print(title)



import requests
from bs4 import BeautifulSoup

# Making a GET request
r = requests.get("https://example.com")

# Check status code for response received
# Success code - 200
print(f"Status Code: {r.status_code}")

# Parsing the HTML
soup = BeautifulSoup(r.content, 'html.parser')

# Pretty-print the HTML content (optional, can be very large)
print(soup.prettify())

# Find a specific div with a class 'entry-content'
s = soup.find('div', class_='entry-content')
print(s)

# Find all <p> tags (paragraphs)
content = soup.find_all('p')
for para in content:
    print(para.text)  # Print the text of each paragraph


import re
from urllib.request import urlopen

# Define the URL
url = "http://www.flipkart.com"

# Open the URL and read the content
page = urlopen(url)
html = page.read().decode("utf-8")

# Define the regex pattern for extracting title
pattern = "<title.*?>.*?</title.*?>"

# Search for the title in the HTML content
match_results = re.search(pattern, html, re.IGNORECASE)

if match_results:
    # Extract the title with HTML tags
    title = match_results.group()

    # Remove HTML tags
    title = re.sub("<.*?>", "", title)

    # Print the cleaned title
    print(title)
else:
    print("Title tag not found")


from bs4 import BeautifulSoup
from urllib.request import urlopen
from urllib.parse import urljoin  # Used to handle relative URLs

# Define the URL
url = "http://olympus.realpython.org/profiles/dionysus"

# Open the URL and read the HTML content
page = urlopen(url)
html = page.read().decode("utf-8")

# Parse the HTML using BeautifulSoup
soup = BeautifulSoup(html, "html.parser")

# Find all anchor tags (<a>) in the HTML content
for link in soup.find_all("a"):
    href = link.get("href")  # Get the 'href' attribute, which contains the link
    if href:  # Check if the 'href' attribute exists
        # Use urljoin to handle relative URLs and convert them to absolute URLs
        link_url = urljoin(url, href)
        print(link_url)


# Import necessary libraries
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# Creating a dataset for house price prediction
data = {
    'Square_Feet': [1500, 2000, 2500, 1800, 3000, 2200, 1600, 2700],
    'Bedrooms': [3, 4, 3, 2, 5, 4, 3, 4],
    'House_Age': [5, 10, 2, 15, 8, 7, 12, 3],
    'Price': [300000, 350000, 400000, 280000, 500000, 370000, 320000, 450000]
}

# Creating the DataFrame
df = pd.DataFrame(data)

# Selecting the features (independent variables) and target (dependent variable)
X = df[['Square_Feet', 'Bedrooms', 'House_Age']]  # Independent variables
Y = df['Price']  # Dependent variable

# Splitting the data into training and testing sets (80% train, 20% test)
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

# Training the model
model = LinearRegression()
model.fit(X_train, Y_train)

# Making predictions
Y_pred = model.predict(X_test)

print("Intercept (β0):", model.intercept_)
print("Coefficients (β1, β2, β3):", model.coef_)

# Calculating Mean Squared Error (MSE)
mse = mean_squared_error(Y_test, Y_pred)
print("Mean Squared Error:", mse)

# Visualizing the original data and regression plane

# Create a 3D plot
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection='3d')

# Plot the original data points
ax.scatter(X['Square_Feet'], X['Bedrooms'], Y, color='blue')

# Create a mesh grid over the feature ranges
x_range = np.linspace(X['Square_Feet'].min(), X['Square_Feet'].max(), 10)
y_range = np.linspace(X['Bedrooms'].min(), X['Bedrooms'].max(), 10)
xx, yy = np.meshgrid(x_range, y_range)

# Prepare grid data for prediction
grid = np.c_[xx.ravel(), yy.ravel(), np.zeros_like(xx.ravel())]  # Add a placeholder for 'House_Age'
zz = model.predict(grid).reshape(xx.shape)

# Plot the regression plane (best-fit surface)
ax.plot_surface(xx, yy, zz, color='red', alpha=0.5)

# Setting labels for the axes
ax.set_xlabel('Square Feet')
ax.set_ylabel('Bedrooms')
ax.set_zlabel('Price')

# Show the plot
plt.show()




import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

# 1. Data Creation: House sizes (sq. ft) and corresponding prices ($)
# Independent variable (X): House Size in square feet
# Dependent variable (Y): House Price in dollars
house_sizes = np.array([440, 554, 1650, 1765, 1876, 2000, 2100, 2200]).reshape(-1, 1)
house_prices = np.array([300000, 320000, 340000, 360000, 380000, 400000, 420000, 440000])

# 2. Splitting the data into Training and Testing sets (80% train, 20% test)
X_train, X_test, Y_train, Y_test = train_test_split(house_sizes, house_prices, test_size=0.2, random_state=42)

# 3. Model Creation and Training
model = LinearRegression()
model.fit(X_train, Y_train)

# 4. Making Predictions on Test Data
Y_pred = model.predict(X_test)

# 5. Evaluating the Model using Mean Squared Error (MSE)
mse = mean_squared_error(Y_test, Y_pred)
print("Intercept (β0):", model.intercept_)
print("Coefficient (β1):", model.coef_[0])
print("Mean Squared Error:", mse)

# 6. Visualizing the Data and the Regression Line
plt.scatter(house_sizes, house_prices, color='blue', label="Actual Data")
plt.plot(house_sizes, model.predict(house_sizes), color='red', label="Regression Line")
plt.xlabel("House Size (sq. ft)")
plt.ylabel("House Price ($)")
plt.title("Simple Linear Regression: House Price Prediction")
plt.legend()
plt.show()
