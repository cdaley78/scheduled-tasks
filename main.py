
LAT = 38.795021 # 38.795021 # 35.149532
LON = -77.273300 #-77.273300 # -90.048981
API_URI = "https://api.openweathermap.org/data/2.5/forecast"
#api.openweathermap.org/data/2.5/forecast?lat=38.795021&lon=-77.273300&appid=da139a00d3ad5fad49a273ff9f3ab83d

my_email = "cjdaley@gmail.com"
password = "zwnv cmgf nqlt ozal"

import requests
import smtplib
import os

APP_ID = os.environ.get("OWM_API_KEY") # da139a00d3ad5fad49a273ff9f3ab83d
print(APP_ID)

parameters = {
    "lat": LAT,
    "lon": LON,
    "appid": APP_ID,
    "cnt": 4 # only get the first 4 of 40
}


response = requests.get(API_URI, params=parameters)
response.raise_for_status()
weather_data = response.json()

# print(response.status_code)
# print(weather_data)  # data > list[].weather[].id

condition_code_less_than_700 = False

for weather_events in weather_data["list"]:
    for hour_data in weather_events["weather"]:
        print(hour_data)
        condition_code = hour_data["id"]
        if int(condition_code) < 700:
            condition_code_less_than_700 = True

subject = "Weather Forecast Next 12 Hours"
if condition_code_less_than_700:
    body = "Bring an umbrella!"
else:
    body = "Nice and dry"

with smtplib.SMTP('smtp.gmail.com', 587) as connection:
    connection.starttls()
    connection.login(my_email, password)
    connection.sendmail(
        from_addr=my_email,
        to_addrs="cjdaleyb@gmail.com",
        msg=f"Subject:{subject}\n\n{body}"
    )
