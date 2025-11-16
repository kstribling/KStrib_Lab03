import streamlit as st
import requests
import matplotlib.pyplot as plt

st.title("🌤 Weather App")
st.write("Check the current weather for any city!")

# --- Container for user input ---
with st.container():
    city = st.text_input("Enter a city name:", "Atlanta")
    st.write(f"Fetching weather for: **{city}**")

# --- Container for current weather ---
with st.container():
    api_key = "c4845ede15da045c5798fad3028014bf"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        temp = data['main']['temp']
        weather_desc = data['weather'][0]['description']

        # Use columns to split temperature and description
        col1, col2 = st.columns(2)
        col1.metric("🌡 Temperature (°C)", f"{temp}")
        col2.metric("☁ Weather", weather_desc)
    else:
        st.error("City not found. Please enter a valid city.")
        st.stop()

# --- Container for user choice display ---
with st.container():
    option = st.selectbox("Choose data to display:", ["Temperature", "Weather Description"])
    if option == "Temperature":
        st.write(f"Temperature in {city}: {temp}°C")
    else:
        st.write(f"Weather in {city}: {weather_desc}")

# --- Container for 5-day forecast chart ---
with st.container():
    forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
    forecast_response = requests.get(forecast_url)
    forecast_data = forecast_response.json()

    if forecast_response.status_code == 200:
        dates, temps = [], []

        for item in forecast_data['list']:
            date_text = item['dt_txt'].split()[0]
            temp_val = item['main']['temp']

            if date_text not in dates:
                dates.append(date_text)
                temps.append(temp_val)
            else:
                index = dates.index(date_text)
                temps[index] = (temps[index] + temp_val) / 2  # daily average

        plt.figure(figsize=(8, 4))
        plt.plot(dates, temps, marker='o')
        plt.title(f"5-Day Temperature Forecast for {city}")
        plt.xlabel("Date")
        plt.ylabel("Temperature (°C)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(plt)
    else:
        st.warning("Could not fetch forecast data.")
