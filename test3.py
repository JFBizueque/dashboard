import json
import pandas as pd
import matplotlib.pyplot as plt

# JSON-Datei laden
with open("marktdaten.json", "r") as f:
    data = json.load(f)

# Die API gibt eine Liste in data["data"] zurück
df = pd.DataFrame(data["data"])

# Zeitstempel sind in Millisekunden -> umwandeln
df["start_timestamp"] = pd.to_datetime(df["start_timestamp"], unit="ms")
df["end_timestamp"] = pd.to_datetime(df["end_timestamp"], unit="ms")

# Diagramm erstellen
plt.figure(figsize=(10,5))
plt.plot(df["start_timestamp"], df["marketprice"]/10, marker="o")  # Preis in ct/kWh
plt.title("aWATTar Marktpreis (ct/kWh)")
plt.xlabel("Zeit")
plt.ylabel("Preis (ct/kWh)")
plt.grid(True)
plt.tight_layout()
plt.show()