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
        65.92, 80.86, 90.53, 78.22, 60.64, 72.07, 77.34, 72.07, 72.95, 64.16,
        # Künstliches Licht
        70.31, 84.38, 90.53, 84.38, 96.68, 82.62, 83.50, 90.53, 77.34, 72.95
    ],
    'Absoluter_Fehler': [
        # Natürliches Licht
        0.92, 4.14, 17.53, 5.78, 16.36, 12.93, 20.66, 37.93, 1.05, 26.84,
        # Künstliches Licht
        5.31, 5.62, 22.53, 8.38, 20.68, 0.38, 14.50, 29.47, 0.34, 21.05
    ]
}

df = pd.DataFrame(data)

# Seaborn Stil setzen
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [16, 8]
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14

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

# Anpassungen für bessere Lesbarkeit
plt.title('Verteilung des Absoluten Fehlers (CHROM)', fontsize=18, pad=20)
plt.ylabel('Absoluter Fehler [BPM]', fontsize=14)
plt.xlabel('Physiologischer Zustand', fontsize=14)
plt.ylim(0, 70)  # Y-Achse Grenzen anpassen
plt.legend(title='Lichtbedingung', fontsize=12)

# Position für die Textbox festlegen
positions = {
    ('Ruhepuls', 'Natürlich'): (-0.35, 50),
    ('Ruhepuls', 'Künstlich'): (0.35, 50),
    ('Erhöht', 'Natürlich'): (0.75, 50),
    ('Erhöht', 'Künstlich'): (1.35, 50)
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
        stats_text = f"{licht}\nMittelwert: {mean:.2f}\nStd: {std:.2f}\nMedian: {median:.2f}\nQ1: {q1:.2f}\nQ3: {q3:.2f}"
        
        # Text an Position platzieren
        plt.text(positions[(puls, licht)][0], positions[(puls, licht)][1], 
                stats_text, 
                bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'),
                ha='center', 
                va='top', 
                fontsize=10)

plt.tight_layout()
plt.savefig('boxplot_chrom_analyse.png', dpi=300, bbox_inches='tight')
plt.show()
