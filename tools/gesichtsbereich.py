"""
This script visualizes the Region of Interest (ROI) variations across different subjects
and frames from preprocessed data. It helps to demonstrate limitations in the preprocessing
pipeline by showing how ROIs can vary between subjects and over time.

The script loads .npy files containing preprocessed face data and creates a visualization
showing multiple frames for each subject, allowing comparison of ROI consistency.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
from glob import glob

# Define paths to the specific .npy files we want to analyze
subject3_path = '/home/s-abenah/BA_Arbeit/datasets/ADIL/subject3/PreprocessedData/ADIL_SizeW72_SizeH72_ClipLength180_DataTypeDiffNormalized_Standardized_DataAugNone_LabelTypeDiffNormalized_Crop_faceTrue_BackendHC_Large_boxTrue_Large_size1.5_Dyamic_DetFalse_det_len30_Median_face_boxFalse'
subject4_path = '/home/s-abenah/BA_Arbeit/datasets/ADIL/subject4/PreprocessedData/ADIL_SizeW72_SizeH72_ClipLength180_DataTypeStandardized_DataAugNone_LabelTypeDiffNormalized_Crop_faceTrue_BackendHC_Large_boxTrue_Large_size1.5_Dyamic_DetFalse_det_len30_Median_face_boxFalse'

base_paths = [subject3_path, subject4_path]

# Search for and collect NPY files from the PreprocessedData folders
subject_paths = []
for base_path in base_paths:
    # Suche nach NPY-Dateien in dem Preprocessing-Ordner
    npy_pattern = os.path.join(base_path, '1_0_180_72_72.npy')
    npy_files = glob(npy_pattern)
    if npy_files:
        # Nimm die erste gefundene Datei für jeden Probanden
        subject_paths.extend(sorted(npy_files)[:1])
    else:
        print(f"Keine .npy Dateien gefunden in: {base_path}")

def normalize_frame(frame):
    """
    Normalizes a frame for display purposes by scaling pixel values to the range [0,1].
    This improves visualization by ensuring consistent brightness and contrast across frames.
    
    Args:
        frame (np.ndarray): Input frame to normalize
        
    Returns:
        np.ndarray: Normalized frame with values scaled to [0,1]
        
    Note:
        If the frame contains all zeros, it is returned as-is to avoid division by zero
    """
    if np.all(frame == 0):
        return frame  # Return as is if all values are 0
    return (frame - frame.min()) / (frame.max() - frame.min())

def highlight_facial_regions(frame):
    """
    Markiert verschiedene Gesichtsbereiche in unterschiedlichen Farben
    Args:
        frame (np.ndarray): Normalisiertes Frame-Bild
    Returns:
        np.ndarray: Farbig markiertes Frame-Bild
    """
    height, width = frame.shape[:2]
    
    # Definiere Bereiche (vereinfacht)
    forehead_region = frame[0:height//3, :]
    eyes_region = frame[height//3:2*height//3, :]
    mouth_region = frame[2*height//3:, :]
    
    # Erstelle RGB Bild
    colored_frame = np.stack([frame]*3, axis=-1)
    
    # Färbe Bereiche ein (subtle tinting)
    colored_frame[:height//3, :, 0] *= 1.2  # Stirn rötlich
    colored_frame[height//3:2*height//3, :, 1] *= 1.2  # Augen grünlich
    colored_frame[2*height//3:, :, 2] *= 1.2  # Mund bläulich
    
    return np.clip(colored_frame, 0, 1)

def visualize_rois(subject_paths, frames_to_show=3):
    """
    Creates a visualization showing ROI variations across different subjects and frames.
    This function is crucial for demonstrating preprocessing limitations and ROI inconsistencies.
    
    Args:
        subject_paths (list): List of paths to the .npy files containing subject data
        frames_to_show (int): Number of frames to display for each subject (default: 3)
    
    The visualization creates a grid where:
    - Each row represents a different subject
    - Each column shows a different frame (start, middle, end)
    - All frames are normalized for consistent visualization
    """
    num_subjects = len(subject_paths)
    
    # Create a figure with subplots arranged in a grid
    # Each row corresponds to a subject, each column to a frame
    fig, axes = plt.subplots(num_subjects, frames_to_show, 
                            figsize=(15, 4*num_subjects))
    # Ensure axes is 2D even with single subject
    if num_subjects == 1:
        axes = axes[np.newaxis, :]
    
    plt.suptitle('ROI Variation Across Subjects and Frames', fontsize=16, y=1.02)
    
    for subject_idx, subject_path in enumerate(subject_paths):
        try:
            # Load the numpy file and extract data
            # The files contain preprocessed face ROIs stored in a specific format
            roi_data = np.load(subject_path, allow_pickle=True)
            print(f"\nDebug Info für {subject_path}:")
            print(f"Datentyp: {type(roi_data)}")
            
            # Handle object arrays by extracting the stored data
            # The preprocessing pipeline saves data as object arrays containing dictionaries
            if roi_data.dtype == np.dtype('O'):
                roi_data = roi_data.item()  # Extract the stored object
                print("Extrahierte Daten:")
                print(f"Typ: {type(roi_data)}")
                # Print available information about the data structure
                if isinstance(roi_data, dict):
                    print("Verfügbare Keys:", roi_data.keys())
                elif isinstance(roi_data, np.ndarray):
                    print("Array Shape:", roi_data.shape)
                
            # Extract subject name from the path for display
            subject_name = f'Subject {os.path.basename(os.path.dirname(os.path.dirname(subject_path)))}'
            
            # Extract frame data from the numpy array
            # For ADIL dataset, data is stored in a dictionary with 'frames' key
            if isinstance(roi_data, dict) and 'frames' in roi_data:
                data_array = roi_data['frames']
                total_frames = data_array.shape[0]
                print(f"Array Shape: {data_array.shape}")
                print(f"Data Type: {data_array.dtype}")
                print(f"Value Range: {data_array.min()} to {data_array.max()}")
            elif isinstance(roi_data, np.ndarray):
                if len(roi_data.shape) >= 4:  # [frames, height, width, channels] oder ähnlich
                    data_array = roi_data
                    total_frames = roi_data.shape[0]
                    print(f"Array Shape: {roi_data.shape}")
                    print(f"Data Type: {roi_data.dtype}")
                    print(f"Value Range: {roi_data.min()} to {roi_data.max()}")
                else:
                    print(f"Unerwartete Array-Form: {roi_data.shape}")
                    continue
            else:
                print("Unerwartetes Datenformat - kein NumPy Array")
                continue

            # Select frames to display: beginning, middle, and end of sequence
            # This helps visualize ROI consistency throughout the recording
            frame_indices = [0, total_frames//2, total_frames-1]
            
            # Process and display each selected frame
            for frame_idx, frame_num in enumerate(frame_indices):
                # Extract frame directly from the array
                frame = data_array[frame_num]
                # If frame has multiple channels, convert to grayscale by taking mean
                if len(frame.shape) > 2:
                    frame = frame.mean(axis=-1)
                
                try:
                    # Normalize and display the frame with highlighted regions
                    normalized_frame = normalize_frame(frame)
                    colored_frame = highlight_facial_regions(normalized_frame)
                    axes[subject_idx, frame_idx].imshow(colored_frame)
                    axes[subject_idx, frame_idx].axis('off')  # Remove axes for cleaner visualization
                    
                    # Add titles to help identify frames
                    if frame_idx == 0:
                        # For first frame, include subject identifier
                        axes[subject_idx, frame_idx].set_title(f'{subject_name}\nFrame {frame_num}')
                    else:
                        # For other frames, just show frame number
                        axes[subject_idx, frame_idx].set_title(f'Frame {frame_num}')
                except Exception as e:
                    # Detailed error reporting for debugging
                    print(f"Fehler beim Anzeigen von Frame {frame_num}: {str(e)}")
                    print(f"Frame Typ: {type(frame)}")
                    if isinstance(frame, np.ndarray):
                        print(f"Frame Shape: {frame.shape}")
                        print(f"Frame Min/Max: {frame.min()}/{frame.max()}")
                
        except Exception as e:
            print(f"Fehler beim Verarbeiten von {subject_path}: {str(e)}")
            import traceback
            traceback.print_exc()
    
    # Adjust layout and save the visualization
    plt.tight_layout()  # Adjust spacing between subplots
    plt.savefig('roi_variation.png', dpi=300, bbox_inches='tight')  # Save high-resolution image
    print(f"Bild 'roi_variation.png' wurde gespeichert.")
    plt.close()  # Close the figure to free memory

# Main execution block
if subject_paths:
    # If valid paths were found, create the visualization
    visualize_rois(subject_paths)
    print(f"ROIs von {len(subject_paths)} Subjects wurden visualisiert.")
    print("Gefundene Dateien:")
    for path in subject_paths:
        print(f"- {path}")
else:
    # No valid files found - inform the user
    print("Keine .npy Dateien in den angegebenen Verzeichnissen gefunden.")