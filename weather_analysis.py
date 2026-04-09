import requests
import pandas as pd

API_KEY = "15faf4ed622ae2916ea6c5c0fab74542"

cities = ["Jaipur", "Delhi", "Mumbai", "Bangalore","kolkata","pune","kota","chennai"]

data_list = []

for city in cities:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    data_list.append({
        "City": city,
        "Temperature": data["main"]["temp"],
        "Humidity": data["main"]["humidity"],
        "Weather": data["weather"][0]["description"]
    })

df = pd.DataFrame(data_list)

print(df)

# Average temperature
print("\nAverage Temperature:", df["Temperature"].mean())

# Hottest city
print("\nHottest City:")
print(df.loc[df["Temperature"].idxmax()])

# Most humid city
print("\nMost Humid City:")
print(df.loc[df["Humidity"].idxmax()])

import matplotlib.pyplot as plt

df.set_index("City")["Temperature"].plot(kind="bar")
plt.title("Temperature Comparison")
plt.ylabel("Temperature (°C)")
plt.show()