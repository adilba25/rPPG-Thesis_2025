import numpy as np
from scipy import stats
import math


# Data from your table
data = {
    'condition': ['Ruhepuls', 'Erhöhter_P'] * 5,
    'subject': ['Proband 1-R', 'Proband 1-E', 'Proband 2-R', 'Proband 2-E', 'Proband 3-R', 'Proband 3-E', 'Proband 4-R', 'Proband 4-E', 'Proband 5-R', 'Proband 5-E'],
    'ground_truth': [65, 85, 73, 84, 77, 85, 101, 110, 74, 91],
    'estimated': [65.92, 80.86, 90.53, 78.22, 60.64, 72.07, 77.34, 72.07, 72.95, 64.16]
}

def calculate_metrics(y_true, y_pred):
    # MAE
    mae = np.mean(np.abs(y_true - y_pred))
    mae_std = np.std(np.abs(y_true - y_pred))
    
    # RMSE
    rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
    
    # Pearson correlation
    pearson_corr, _ = stats.pearsonr(y_true, y_pred)
    
    # SNR
    signal_power = np.mean(y_true ** 2)
    noise_power = np.mean((y_true - y_pred) ** 2)
    snr = 10 * math.log10(signal_power / noise_power) if noise_power != 0 else float('inf')
    
    return {
        'MAE': mae,
        'MAE_STD': mae_std,
        'RMSE': rmse,
        'Pearson': pearson_corr,
        'SNR': snr
    }

# Convert to numpy arrays
ground_truth = np.array(data['ground_truth'])
estimated = np.array(data['estimated'])

# Separate resting and leg raised conditions
resting_indices = [i for i, cond in enumerate(data['condition']) if cond == 'Ruhepuls']
leg_raised_indices = [i for i, cond in enumerate(data['condition']) if cond == 'Erhöhter_P']

# Calculate metrics for all data
print("\n deepphys trained on PURE, tested on ADIL lablight")
print("\nMetrics for ALL measurements:")
metrics_all = calculate_metrics(ground_truth, estimated)
print(f"MAE ± STD: {metrics_all['MAE']:.2f} ± {metrics_all['MAE_STD']:.2f} BPM")
print(f"RMSE: {metrics_all['RMSE']:.2f} BPM")
print(f"Pearson Correlation: {metrics_all['Pearson']:.3f}")
print(f"SNR: {metrics_all['SNR']:.2f} dB")

# Calculate metrics for resting condition
print("\nMetrics for RESTING condition:")
metrics_resting = calculate_metrics(ground_truth[resting_indices], estimated[resting_indices])
print(f"MAE ± STD: {metrics_resting['MAE']:.2f} ± {metrics_resting['MAE_STD']:.2f} BPM")
print(f"RMSE: {metrics_resting['RMSE']:.2f} BPM")
print(f"Pearson Correlation: {metrics_resting['Pearson']:.3f}")
print(f"SNR: {metrics_resting['SNR']:.2f} dB")

# Calculate metrics for leg raised condition
print("\nMetrics for LEG RAISED condition:")
metrics_leg = calculate_metrics(ground_truth[leg_raised_indices], estimated[leg_raised_indices])
print(f"MAE ± STD: {metrics_leg['MAE']:.2f} ± {metrics_leg['MAE_STD']:.2f} BPM")
print(f"RMSE: {metrics_leg['RMSE']:.2f} BPM")
print(f"Pearson Correlation: {metrics_leg['Pearson']:.3f}")
print(f"SNR: {metrics_leg['SNR']:.2f} dB")

# Print individual errors for each measurement
print("\nIndividual absolute errors:")
print("Subject    | Condition  | Ground Truth | Estimated | Error")
print("-" * 60)
for i in range(len(data['subject'])):
    error = abs(data['ground_truth'][i] - data['estimated'][i])
    print(f"{data['subject'][i]:<10} | {data['condition'][i]:<10} | {data['ground_truth'][i]:<12} | {data['estimated'][i]:<9.2f} | {error:.2f}")
