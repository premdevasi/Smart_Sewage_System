
import streamlit as st
import pandas as pd
import time
import random
import smtplib
from email.message import EmailMessage

# --- CONFIGURATION ---
SENDER_EMAIL = "officialprem9509@gmail.com"
RECEIVER_EMAIL = "officialprem9509@gmail.com"
APP_PASSWORD = "zkhogttvttkjzszm"

# Email bhejane wala function
def send_email_alert(area_name, ph_value):
    msg = EmailMessage()
    msg.set_content(f"⚠️ EMERGENCY ALERT: High/Low pH detected in {area_name}.\n"
                    f"Current pH: {ph_value}\n"
                    f"Status: Industrial Waste Detected. Activating Neutralization Unit.")
    msg['Subject'] = f"🚨 SEWAGE ALERT: {area_name}"
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"Email Error: {e}")
        return False

# --- STREAMLIT UI ---
st.set_page_config(page_title="Smart Sewage AI Barmer", layout="wide")
st.title("🌊 Smart Sewage AI Monitoring Dashboard")
st.markdown("### Location: Barmer, Rajasthan")

# Locations Data
areas_data = {
    "Area A (Ram Nagar)": {"lat": 25.75, "lon": 71.38},
    "Area B (Industrial)": {"lat": 25.76, "lon": 71.40},
    "Area C (Sindhari Rd)": {"lat": 25.74, "lon": 71.42}
}

# Alert management
if 'last_mail_time' not in st.session_state:
    st.session_state.last_mail_time = 0

placeholder = st.empty()

while True:
    with placeholder.container():
        rows = []
        for name, coords in areas_data.items():
            # AI Logic: pH sensing simulation
            ph = round(random.uniform(3.0, 11.0), 1)
            status = "🚨 ALERT" if (ph < 5.5 or ph > 9.5) else "✅ SAFE"
            
            rows.append({
                "Area": name, 
                "pH": ph, 
                "Status": status, 
                "lat": coords['lat'], 
                "lon": coords['lon']
            })

            # --- EMAIL NOTIFICATION LOGIC ---
            if status == "🚨 ALERT":
                current_time = time.time()
                # 60 seconds ka gap taaki inbox bhar na jaye
                if current_time - st.session_state.last_mail_time > 60:
                    if send_email_alert(name, ph):
                        st.toast(f"📧 Email Alert Sent for {name}!", icon="📩")
                        st.session_state.last_mail_time = current_time

        df = pd.DataFrame(rows)

        # Layout: Map and Table
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("📍 Live Map Tracking")
            st.map(df)

        with col2:
            st.subheader("📊 Real-time pH Levels")
            st.table(df[["Area", "pH", "Status"]])

        # Footer Alerts
        for index, row in df.iterrows():
            if row['Status'] == "🚨 ALERT":
                st.error(f"IMMEDIATE ACTION REQUIRED: {row['Area']} - pH Level {row['pH']}")

        time.sleep(4)