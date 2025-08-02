import requests

api_key = '0ca557adee9fdd652cfe48a5fd756ef7'


print("Welcome to the Weather App! 🌤️")
user_input = input("Enter a city name: ")



weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&appid={api_key}&units=metric"
)


if weather_data.json()['cod'] == '404':
    print("City not found ❌ Please check the name and try again.")

else:
    weather = weather_data.json()['weather'][0]['main']

    temp = round(weather_data.json()['main']['temp'])

    print(f"The weather in {user_input} is {weather}")
    print(f"The temperature is {temp}°C.")

    if temp > 29:
        print("It's quite hot today! 🥵.")

    elif 29 > temp > 25:
        print("It's warm today 😎.")

    elif 25 > temp > 20:
        print("It's a bit chilly today 😬.")

    elif temp < 20:
        print("It's quite cold today! 🥶.")

    else:
        print("Weather data is not available ❗❗❗.")            

   
