# Decode-Ai-projects
# AI Data Classification - Iris Dataset 🌸

## Overview
This project is a Supervised Learning classification model built using Python and Scikit-Learn. It demonstrates the fundamental architecture of machine learning pipelines: Data Preprocessing, Model Training, and Output Validation.

## Technical Pipeline (IPO Framework)
1. **Input:** Extracted the Iris Benchmark dataset (150 samples, 4 dimensions).
2. **Process:** 
   - Applied an 80/20 Train-Test split.
   - Utilized `StandardScaler` to prevent feature dominance.
   - Implemented `K-Nearest Neighbors (KNN)` classifier with an optimal K=5 to prevent overfitting.
3. **Output Validation:** Overcame the "Accuracy Mirage" on imbalanced data by evaluating the model using `Confusion Matrix` and `F1-Score` to balance Precision and Recall.

## Technologies Used
- Python 3.x
- Pandas, Scikit-Learn
