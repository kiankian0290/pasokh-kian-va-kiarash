# app.py
import streamlit as st
import joblib
import numpy as np

# ۱. بارگذاری مدل
model = joblib.load('model.pkl')

# ۲. عنوان
st.title("پیش‌بینی")

# ۳. ورودی‌ها
st.header("ویژگی‌ها رو وارد کن:")

age = st.slider("سن", 18, 80, 40)
income = st.number_input("درآمد", 0, 200000, 50000)

# ۴. دکمه
if st.button("پیش‌بینی"):
    X = np.array([[age, income]])
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0]

    st.success(f"پیش‌بینی: {prediction}")
    st.write(f"احتمال: {probability}")