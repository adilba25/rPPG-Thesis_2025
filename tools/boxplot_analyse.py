import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Die gleiche Datenbasis wie in statistik.py
data = {
    'Algorithmus': [
        'CHROM', 'CHROM', 'CHROM', 'CHROM',
        'DeepPhys', 'DeepPhys', 'DeepPhys', 'DeepPhys',
        'DeepPhys', 'DeepPhys', 'DeepPhys', 'DeepPhys',
        'EfficientPhys', 'EfficientPhys', 'EfficientPhys', 'EfficientPhys'
    ],
    'Trainings-Set': [
        'N/A', 'N/A', 'N/A', 'N/A',
        'UBFC', 'UBFC', 'UBFC', 'UBFC',
        'PURE', 'PURE', 'PURE', 'PURE',
        'PURE', 'PURE', 'PURE', 'PURE'
    ],
    'Lichtbedingung': [
        'Natürlich', 'Natürlich', 'Künstlich', 'Künstlich',
        'Natürlich', 'Natürlich', 'Künstlich', 'Künstlich',
        'Natürlich', 'Natürlich', 'Künstlich', 'Künstlich',
        'Natürlich', 'Natürlich', 'Künstlich', 'Künstlich'
    ],
    'Pulszustand': [
        'Ruhepuls', 'Erhöhter Puls', 'Ruhepuls', 'Erhöhter Puls',
        'Ruhepuls', 'Erhöhter Puls', 'Ruhepuls', 'Erhöhter Puls',
        'Ruhepuls', 'Erhöhter Puls', 'Ruhepuls', 'Erhöhter Puls',
        'Ruhepuls', 'Erhöhter Puls', 'Ruhepuls', 'Erhöhter Puls'
    ],
    'MAE': [
        12.70, 20.01, 12.67, 12.98,          # CHROM
        13.31, 35.17, 16.27, 30.86,          # DeepPhys (UBFC)
        19.92, 35.45, 18.44, 32.41,          # DeepPhys (PURE)
        13.88, 23.08, 11.29, 17.01           # EfficientPhys (PURE)
    ],
    'Std.Abw.': [
        8.73, 16.69, 8.61, 10.69,            # CHROM
        11.47, 11.56, 11.89, 18.42,          # DeepPhys (UBFC)
        11.59, 12.23, 15.20, 16.19,          # DeepPhys (PURE)
        10.79, 14.96, 10.97, 15.91           # EfficientPhys (PURE)
    ]
}

df = pd.DataFrame(data)

# Legenden-Label erstellen
df['Legenden-Label'] = df['Algorithmus'] + ' (' + df['Trainings-Set'] + ')'

# Seaborn Stil setzen
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [15, 10]

# --- Box Plot für Natürliches Licht ---
plt.figure()
df_nat = df[df['Lichtbedingung'] == 'Natürlich']

# Box Plot mit zusätzlichen Parametern für bessere Darstellung
ax_nat = sns.boxplot(data=df_nat, 
                    x='Pulszustand',
                    y='MAE',
                    hue='Legenden-Label',
                    palette='viridis',
                    width=0.8,
                    fliersize=10,  # Größe der Ausreißerpunkte
                    linewidth=2)   # Dicke der Linien

# Anpassungen für bessere Lesbarkeit
plt.title('MAE-Verteilung bei Natürlichem Licht', fontsize=18, pad=20)
plt.ylabel('Mittlerer Absoluter Fehler (MAE) [BPM]', fontsize=14)
plt.xlabel('Physiologischer Zustand', fontsize=14)
plt.ylim(0, 50)
plt.legend(title='Algorithmus (Trainings-Set)', fontsize=12, bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('boxplot_natuerlich.png', dpi=300, bbox_inches='tight')
plt.show()

# --- Box Plot für Künstliches Licht ---
plt.figure()
df_art = df[df['Lichtbedingung'] == 'Künstlich']

# Box Plot mit zusätzlichen Parametern für bessere Darstellung
ax_art = sns.boxplot(data=df_art, 
                    x='Pulszustand',
                    y='MAE',
                    hue='Legenden-Label',
                    palette='viridis',
                    width=0.8,
                    fliersize=10,  # Größe der Ausreißerpunkte
                    linewidth=2)   # Dicke der Linien

# Anpassungen für bessere Lesbarkeit
plt.title('MAE-Verteilung bei Künstlichem Licht', fontsize=18, pad=20)
plt.ylabel('Mittlerer Absoluter Fehler (MAE) [BPM]', fontsize=14)
plt.xlabel('Physiologischer Zustand', fontsize=14)
plt.ylim(0, 50)
plt.legend(title='Algorithmus (Trainings-Set)', fontsize=12, bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('boxplot_kuenstlich.png', dpi=300, bbox_inches='tight')
plt.show()
