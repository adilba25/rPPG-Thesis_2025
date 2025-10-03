import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Daten aus den Latex-Tabellen
data = {
    'Proband': [
        # Natürliches Licht
        'Proband 1', 'Proband 1', 'Proband 2', 'Proband 2', 'Proband 3',
        'Proband 3', 'Proband 4', 'Proband 4', 'Proband 5', 'Proband 5',
        # Künstliches Licht
        'Proband 1', 'Proband 1', 'Proband 2', 'Proband 2', 'Proband 3',
        'Proband 3', 'Proband 4', 'Proband 4', 'Proband 5', 'Proband 5'
    ],
    'Hautton': [
        # Natürliches Licht
        'II', 'II', 'II', 'II', 'III', 'III', 'III', 'III', 'II', 'II',
        # Künstliches Licht
        'II', 'II', 'II', 'II', 'III', 'III', 'III', 'III', 'II', 'II'
    ],
    'Lichtbedingung': [
        # Natürliches Licht
        'Natürlich'] * 10 + ['Künstlich'] * 10,
    'Pulszustand': [
        # Natürliches Licht
        'Ruhepuls', 'Erhöht', 'Ruhepuls', 'Erhöht', 'Ruhepuls',
        'Erhöht', 'Ruhepuls', 'Erhöht', 'Ruhepuls', 'Erhöht',
        # Künstliches Licht
        'Ruhepuls', 'Erhöht', 'Ruhepuls', 'Erhöht', 'Ruhepuls',
        'Erhöht', 'Ruhepuls', 'Erhöht', 'Ruhepuls', 'Erhöht'
    ],
    'Ground_Truth': [
        # Natürliches Licht
        65, 85, 73, 84, 77, 85, 101, 110, 74, 91,
        # Künstliches Licht
        65, 90, 68, 76, 76, 83, 98, 120, 77, 94
    ],
    'Geschätzt': [
        # Natürliches Licht
        54.84, 55.55, 59.06, 57.66, 61.17, 56.95, 58.36, 50.62, 56.95, 56.95,
        # Künstliches Licht
        54.84, 62.58, 64.69, 59.06, 61.88, 62.58, 50.62, 57.66, 59.77, 59.06
    ],
    'Absoluter_Fehler': [
        # Natürliches Licht
        10.16, 29.45, 13.94, 26.34, 15.83, 28.05, 42.64, 59.38, 17.05, 34.05,
        # Künstliches Licht
        10.16, 27.42, 3.31, 16.94, 14.12, 20.42, 47.38, 62.34, 17.23, 34.94
    ]
}

df = pd.DataFrame(data)

# Seaborn Stil setzen
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [15, 10]

# --- Box Plot für beide Lichtbedingungen ---
plt.figure()

# Box Plot mit zusätzlichen Parametern für bessere Darstellung
ax = sns.boxplot(data=df, 
                x='Pulszustand',
                y='Absoluter_Fehler',
                hue='Lichtbedingung',
                palette=['lightblue', 'lightgreen'],
                width=0.8,
                fliersize=10,
                linewidth=2)

# Einzelne Datenpunkte überlagern
sns.swarmplot(data=df,
              x='Pulszustand',
              y='Absoluter_Fehler',
              hue='Lichtbedingung',
              palette=['darkblue', 'darkgreen'],
              dodge=True,
              size=8)

# Position für die Textbox festlegen
positions = {
    ('Ruhepuls', 'Natürlich'): (-0.3, 65),
    ('Ruhepuls', 'Künstlich'): (0.3, 65),
    ('Erhöht', 'Natürlich'): (0.7, 65),
    ('Erhöht', 'Künstlich'): (1.3, 65)
}

# Statistiken hinzufügen
for puls in ['Ruhepuls', 'Erhöht']:
    for licht in ['Natürlich', 'Künstlich']:
        data_subset = df[(df['Lichtbedingung'] == licht) & (df['Pulszustand'] == puls)]['Absoluter_Fehler']
        mean = data_subset.mean()
        std = data_subset.std()
        median = data_subset.median()
        q1 = data_subset.quantile(0.25)
        q3 = data_subset.quantile(0.75)
        
        # Statistik-Text erstellen
        stats_text = f'{licht}\nMittelwert: {mean:.2f}\nStd: {std:.2f}\nMedian: {median:.2f}\nQ1: {q1:.2f}\nQ3: {q3:.2f}'
        
        # Text an Position platzieren
        plt.text(positions[(puls, licht)][0], positions[(puls, licht)][1], 
                stats_text, 
                bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'),
                ha='center', va='top', fontsize=10)

# Anpassungen für bessere Lesbarkeit
plt.title('Verteilung des Absoluten Fehlers (DeepPhys PURE)', fontsize=18, pad=20)
plt.ylabel('Absoluter Fehler [BPM]', fontsize=14)
plt.xlabel('Physiologischer Zustand', fontsize=14)
plt.ylim(0, 70)  # Angepasst an die höheren Fehlerwerte
plt.legend(title='Lichtbedingung', fontsize=12)

plt.tight_layout()
plt.savefig('boxplot_deep_pure_analyse.png', dpi=300, bbox_inches='tight')
plt.show()
