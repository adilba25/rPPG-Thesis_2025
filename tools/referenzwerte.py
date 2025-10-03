import numpy as np
import pandas as pd
from tabulate import tabulate

# ==============================================================================
# IHR EINGABEBEREICH: Fügen Sie hier Ihre abgelesenen Werte ein.
# ==============================================================================
# Jede Zeile ist ein String, die Zahlen sind durch Kommas getrennt.
roh_daten = {
    # Proband-ID: { "nat": "...", "lab": "..." }
    "Proband 1-R": {
        "nat": "66, 63, 64, 65, 66, 65, 66, 67, 66, 64, 65, 64, 65, 66, 65, 63",
        "lab": "60, 64, 66, 68, 67, 65, 64, 60, 63, 65, 64, 66, 68, 69, 67, 66, 64, 65, 66, 63"
    },
    "Proband 1-E": {
        "nat": "88, 90, 86, 84, 81, 79, 83, 79, 80, 82, 83, 82, 84, 86, 87, 89, 90, 97",
        "lab": "85, 86, 88, 91, 92, 93, 90, 92, 91, 90, 91, 93, 95, 98, 95, 91, 89, 85, 83, 85, 87"
    },
    "Proband 2-R": {
        "nat": "71, 72, 71, 72, 71, 70, 69, 70, 71, 72, 73, 75, 76, 77, 78, 77, 76",
        "lab": "69, 68, 66, 63, 66, 67, 68, 66, 67, 69, 70, 72, 71, 70, 69, 68, 67"
    },
    "Proband 2-E": {
        "nat": "82, 80, 81, 82, 83, 84, 85, 84, 85, 86, 87, 86, 85, 84, 83, 86, 85",
        "lab": "81, 78, 76, 74, 72, 73, 75, 77, 76, 75, 74, 75, 76, 79, 78, 77"
    },
    "Proband 3-R": {
        "nat": "79, 77, 75, 74, 73, 74, 73, 76, 75, 76, 77, 78, 79, 81, 83, 82",
        "lab": "73, 72, 73, 71, 76, 79, 81, 77, 76, 75, 76, 77, 78, 80"
    },
    "Proband 3-E": {
        "nat": "88, 84, 79, 83, 79, 80, 83, 84, 89, 86, 87, 88, 89, 88, 87, 86",
        "lab": "85, 87, 85, 83, 82, 81, 83, 84, 83, 81, 80, 81, 83, 84, 83"
    },
    "Proband 4-R": {
        "nat": "101, 99, 98, 99, 100, 102, 105, 102, 101, 100, 99, 100, 101, 103, 104, 102",
        "lab": "95, 96, 95, 96, 100, 102, 99, 98, 102, 101, 98, 96, 95, 96, 97, 99, 101"
    },
    "Proband 4-E": {
        "nat": "114, 112, 111, 109, 105, 101, 105, 106, 107, 108, 110, 111, 112, 113, 114, 115, 111, 110, 109, 111, 113, 114, 109",
        "lab": "136, 135, 134, 133, 132, 131, 130, 128, 126, 123, 122, 120, 118, 115, 113, 112, 111, 110, 109, 107, 106, 105, 104"
    },
    "Proband 5-R": {
        "nat": "74, 75, 78, 75, 74, 73, 72, 70, 73, 76, 74, 73, 75",
        "lab": "77, 78, 82, 79, 78, 76, 74, 73, 75, 77, 78"
    },
    "Proband 5-E": {
        "nat": "91, 95, 93, 92, 88, 86, 88, 90, 91, 92, 91, 90, 91, 90, 91, 92, 93, 94, 91",
        "lab": "94, 95, 96, 95, 94, 93, 94, 93, 95, 96, 97, 94, 92, 90, 91, 92, 94, 96, 95"
    }
}
# ==============================================================================
# VERARBEITUNGSLOGIK (nichts ändern)
# ==============================================================================

def calculate_stats(data_string):
    """Berechnet Mittelwert und Standardabweichung für einen String mit Komma-separierten Zahlen."""
    if not data_string.strip():
        return np.nan, np.nan
    try:
        numbers = [int(num.strip()) for num in data_string.split(',')]
        if len(numbers) < 2: # Std.Abw. braucht mindestens 2 Werte
            return np.mean(numbers), np.nan
        mean = np.mean(numbers)
        # ddof=1 für die empirische Standardabweichung (wie STABW.S in Excel)
        std_dev = np.std(numbers, ddof=1) 
        return mean, std_dev
    except (ValueError, TypeError):
        return np.nan, np.nan

# Verarbeite alle Daten und speichere sie in einer Liste
results = []
for proband_id, messungen in roh_daten.items():
    nat_mean, nat_std = calculate_stats(messungen.get("nat", ""))
    lab_mean, lab_std = calculate_stats(messungen.get("lab", ""))
    results.append([
        proband_id,
        nat_mean,
        nat_std,
        lab_mean,
        lab_std
    ])

# Erstelle die Kopfzeilen für die Tabelle
headers = [
    "Proband-ID",
    "Referenzpuls\n(Natürliches Licht)",
    "Standardabw.\n(Natürliches Licht)",
    "Referenzpuls\n(Laborlicht)",
    "Standardabw.\n(Laborlicht)"
]

# Gebe die formatierte Tabelle aus
print("\n=== Statistische Auswertung der abgelesenen Referenzwerte ===")
table = tabulate(results, headers=headers, tablefmt="pretty", floatfmt=".2f")
print(table)
print("\nDatenverarbeitung abgeschlossen.")