import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Komplette, aktualisierte Datenbasis erstellen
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
        11.90, 17.52, 12.67, 12.98,          # CHROM
        13.31, 35.17, 16.27, 30.86,          # DeepPhys (UBFC)
        19.92, 35.45, 18.44, 32.41,          # DeepPhys (PURE) - NEUE DATEN
        13.88, 23.08, 11.29, 17.01           # EfficientPhys (PURE)
    ],
    'Std.Abw.': [
        9.25, 12.97, 8.61, 10.69,           # CHROM
        11.47, 11.56, 11.89, 18.42,          # DeepPhys (UBFC)
        11.59, 12.23, 15.20, 16.19,          # DeepPhys (PURE) - NEUE DATEN
        10.79, 14.96, 10.97, 15.91           # EfficientPhys (PURE)
    ]
}
df = pd.DataFrame(data)

# 2. Eine saubere Spalte für die Legende (hue) erstellen
df['Legenden-Label'] = df['Algorithmus'] + ' (' + df['Trainings-Set'] + ')'

# Seaborn Stil setzen
sns.set_theme(style="whitegrid")
palette = "viridis" # Ein konsistentes Farbschema

# --- Plot für Natürliches Licht ---
plt.figure(figsize=(14, 8))
df_nat = df[df['Lichtbedingung'] == 'Natürlich']
ax_nat = sns.barplot(x='Pulszustand', y='MAE', hue='Legenden-Label', data=df_nat,
                       palette=palette, capsize=0.1)

# Fehlerbalken hinzufügen
y_coords_nat = [p.get_height() for p in ax_nat.patches]
x_coords_nat = [p.get_x() + 0.5 * p.get_width() for p in ax_nat.patches]
errors_nat = df_nat['Std.Abw.']
ax_nat.errorbar(y=y_coords_nat[:len(errors_nat)], x=x_coords_nat[:len(errors_nat)], 
                yerr=errors_nat, fmt='none', c='black', capsize=5, capthick=2, elinewidth=2)

# Werte und Standardabweichung über den Balken anzeigen
for i in range(len(df_nat)):
    ax_nat.text(x_coords_nat[i], y_coords_nat[i], 
                f'{y_coords_nat[i]:.1f}\n±{errors_nat.values[i]:.1f}', 
                ha='left', va='bottom')

# Achsen und Titel
plt.title('Algorithmus-Performanz bei Natürlichem Licht', fontsize=18, pad=20)
plt.ylabel('Mittlerer Absoluter Fehler (MAE) [BPM]', fontsize=14)
plt.xlabel('Physiologischer Zustand', fontsize=14)
plt.ylim(0, 50)
plt.legend(title='Algorithmus (Trainings-Set)', fontsize=12)
plt.tight_layout()
plt.savefig('performanz_natuerlich_final.png', dpi=300)
plt.show()


# --- Plot für Künstliches Licht ---
plt.figure(figsize=(14, 8))
df_art = df[df['Lichtbedingung'] == 'Künstlich']
ax_art = sns.barplot(x='Pulszustand', y='MAE', hue='Legenden-Label', data=df_art,
                       palette=palette, capsize=0.1)

# Fehlerbalken hinzufügen
y_coords_art = [p.get_height() for p in ax_art.patches]
x_coords_art = [p.get_x() + 0.5 * p.get_width() for p in ax_art.patches]
errors_art = df_art['Std.Abw.']
ax_art.errorbar(y=y_coords_art[:len(errors_art)], x=x_coords_art[:len(errors_art)], 
                yerr=errors_art, fmt='none', c='black', capsize=5, capthick=2, elinewidth=2)

# Werte und Standardabweichung über den Balken anzeigen
for i in range(len(df_art)):
    ax_art.text(x_coords_art[i], y_coords_art[i], 
                f'{y_coords_art[i]:.1f}\n±{errors_art.values[i]:.1f}', 
                ha='left', va='bottom')

# Achsen und Titel
plt.title('Algorithmus-Performanz bei Künstlichem Licht', fontsize=18, pad=20)
plt.ylabel('Mittlerer Absoluter Fehler (MAE) [BPM]', fontsize=14)
plt.xlabel('Physiologischer Zustand', fontsize=14)
plt.ylim(0, 50)
plt.legend(title='Algorithmus (Trainings-Set)', fontsize=12)
plt.tight_layout()
plt.savefig('performanz_kuenstlich_final.png', dpi=300)
plt.show()