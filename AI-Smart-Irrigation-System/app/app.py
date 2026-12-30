import streamlit as st
import pandas as pd

st.set_page_config(page_title="Smart Irrigation", page_icon="💧", layout="wide")
st.title("💧 AI-Based Smart Irrigation System")
st.write("Smart water management for farmers using AI and Machine Learning.")

st.sidebar.header("🌱 Farm Inputs")
soil_moisture = st.sidebar.slider("Soil Moisture (%)", 0, 100, 40)
temperature = st.sidebar.slider("Temperature (°C)", 0, 50, 30)
humidity = st.sidebar.slider("Humidity (%)", 0, 100, 50)
rainfall = st.sidebar.slider("Rainfall (mm)", 0, 100, 10)
area = st.sidebar.number_input("Farm Area (in acres)", 0.5, 100.0, 1.0)
crop = st.sidebar.selectbox("Select Crop", ["Rice", "Wheat", "Maize", "Cotton", "Vegetables", "Groundnut", "Chilli", "Banana", "Sugarcane", "Turmeric", "Onion", "Tomato"])
soil_type = st.sidebar.selectbox("Select Soil Type", ["Loamy", "Sandy", "Clay", "Black Soil", "Red Soil"])
season = st.sidebar.selectbox("Select Season", ["Summer", "Winter", "Rainy"])

col1, col2, col3, col4 = st.columns(4)
col1.metric("Soil Moisture", f"{soil_moisture}%", "Low" if soil_moisture < 35 else "Good")
col2.metric("Temperature", f"{temperature}°C", "Hot" if temperature > 32 else "Normal")
col3.metric("Humidity", f"{humidity}%")
col4.metric("Rainfall", f"{rainfall} mm")

crop_water = {"Rice": 5000, "Wheat": 3500, "Maize": 4000, "Cotton": 4500, "Vegetables": 3000, "Groundnut": 3200, "Chilli": 3800, "Banana": 6000, "Sugarcane": 7000, "Turmeric": 4200, "Onion": 3400, "Tomato": 3600}

crop_tips = {
    "Rice": "Rice needs standing water. Keep soil moisture above 60%.",
    "Wheat": "Wheat needs medium water. Avoid over-watering.",
    "Maize": "Maize needs regular water during flowering stage.",
    "Cotton": "Cotton needs less water. Dry soil for short time is ok.",
    "Vegetables": "Vegetables need frequent light watering.",
    "Groundnut": "Groundnut needs light soil moisture. Avoid water logging.",
    "Chilli": "Chilli needs regular water but not excess water.",
    "Banana": "Banana needs high water regularly.",
    "Sugarcane": "Sugarcane needs very high water for long duration.",
    "Turmeric": "Turmeric needs moist soil, avoid dry soil.",
    "Onion": "Onion needs light and frequent watering.",
    "Tomato": "Tomato needs regular water, avoid wet leaves."
}

fertilizer_tips = {
    "Rice": "Use Urea after 20 days and Potash before flowering.",
    "Wheat": "Use DAP at sowing time and Urea after first watering.",
    "Maize": "Use Nitrogen fertilizer in 2-3 splits.",
    "Cotton": "Use Potash for good boll formation.",
    "Vegetables": "Use organic compost every 15 days.",
    "Groundnut": "Use Gypsum for good pod formation.",
    "Chilli": "Use balanced NPK fertilizer, avoid excess Nitrogen.",
    "Banana": "Use Potash regularly for big fruits.",
    "Sugarcane": "Use Urea in splits, do not give all at once.",
    "Turmeric": "Use organic manure and Potash.",
    "Onion": "Use Sulphur fertilizer for good bulb size.",
    "Tomato": "Use Calcium to avoid fruit cracking."
}

st.info(f"🌾 Crop Tip for {crop}: {crop_tips[crop]}")
st.success(f"🧪 Fertilizer Tip: {fertilizer_tips[crop]}")
st.write(f"**Soil Type:** {soil_type} | **Season:** {season}")

if st.sidebar.button("Predict Irrigation"):
    score = 0
    if soil_moisture < 35: score += 40
    elif soil_moisture < 55: score += 20
    if temperature > 32: score += 25
    elif temperature > 28: score += 15
    if humidity < 40: score += 20
    elif humidity < 60: score += 10
    if rainfall < 10: score += 15
    elif rainfall < 25: score += 5

    # Soil type effect
    if soil_type == "Sandy": score += 10
    elif soil_type == "Clay": score -= 10
    elif soil_type == "Black Soil": score -= 5

    # Season effect
    if season == "Summer": score += 10
    elif season == "Rainy": score -= 15
    elif season == "Winter": score -= 5

    score = max(0, min(100, score))

    st.write("### 📊 Result")
    st.write(f"Crop: **{crop}** | Soil: **{soil_type}** | Season: **{season}**")
    st.write(f"Irrigation Need Score: **{score} / 100**")
    st.progress(score / 100)

    if score >= 60:
        water = crop_water[crop] * area
        result = "YES - Water the crop now"
        st.error(f"Irrigation Needed: {result}")
        saving = 10
        best_time = "Early Morning (5 AM - 8 AM)"
    elif score >= 35:
        water = crop_water[crop] * area * 0.5
        result = "MAYBE - Check soil again in few hours"
        st.warning(f"Irrigation Needed: {result}")
        saving = 50
        best_time = "Evening (5 PM - 7 PM)"
    else:
        water = 0
        result = "NO - Soil has enough water"
        st.success(f"Irrigation Needed: {result}")
        saving = 100
        best_time = "No need today"

    c1, c2, c3 = st.columns(3)
    c1.metric("Recommended Water", f"{water:.0f} Liters")
    c2.metric("Best Time", best_time)
    c3.metric("Water Saving", f"{saving}%")

    chart_data = pd.DataFrame({
        "Factor": ["Soil Moisture", "Temperature", "Humidity", "Rainfall"],
        "Value": [soil_moisture, temperature, humidity, rainfall]
    })
    st.bar_chart(chart_data.set_index("Factor"))

    report = f"""AI-Based Smart Irrigation Report
Crop: {crop}
Soil Type: {soil_type}
Season: {season}
Soil Moisture: {soil_moisture}%
Temperature: {temperature}C
Humidity: {humidity}%
Rainfall: {rainfall}mm
Score: {score}/100
Result: {result}
Water: {water:.0f} Liters
Best Time: {best_time}
Fertilizer Tip: {fertilizer_tips[crop]}
"""
    st.download_button("⬇️ Download Report", report, file_name="irrigation_report.txt")