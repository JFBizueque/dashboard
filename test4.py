import streamlit as st
import pandas as pd
import requests
import datetime as dt

st.set_page_config(page_title="aWATTar Dashboard", layout="wide")

st.title("⚡ aWATTar Strompreis Dashboard")

# --- Daten abrufen ---
url = "https://api.awattar.de/v1/marketdata"
response = requests.get(url)
data = response.json()["data"]
df = pd.DataFrame(data)

# --- Zeit konvertieren & Preis anpassen ---
df["start_timestamp"] = pd.to_datetime(df["start_timestamp"], unit="ms")
df["marketprice"] = df["marketprice"] / 10  # in ct/kWh

# --- Statistiken ---
st.sidebar.header("📊 Statistiken")
avg_price = df["marketprice"].mean()
min_price = df["marketprice"].min()
max_price = df["marketprice"].max()

st.sidebar.metric("Durchschnittspreis (ct/kWh)", f"{avg_price:.2f}")
st.sidebar.metric("Niedrigster Preis", f"{min_price:.2f}")
st.sidebar.metric("Höchster Preis", f"{max_price:.2f}")

# --- Diagramm ---
st.line_chart(df.set_index("start_timestamp")["marketprice"])

# --- Tabelle ---
st.dataframe(df[["start_timestamp", "marketprice"]])
