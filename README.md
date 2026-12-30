# AI-Based Smart Irrigation System

## Overview
A smart system that predicts whether irrigation is needed based on soil moisture, temperature, humidity, rainfall, soil type, and season. It recommends water quantity in liters, best irrigation time, crop tips, and fertilizer tips.

## Features
- Irrigation prediction (Yes / Maybe / No)
- Irrigation need score out of 100
- 12 crops support
- Soil type and season based prediction
- Crop-wise water recommendation in liters
- Fertilizer tips for each crop
- Water saving percentage
- Bar chart visualization
- Downloadable report
- Machine Learning model using Random Forest

## Tech Stack
- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn

## How to Run
pip install -r requirements.txt
python model/train_model.py
streamlit run app/app.py

## Project Structure
app/app.py - Streamlit web app
model/train_model.py - ML model training
data/farm_data.csv - Farm dataset
requirements.txt - Required libraries