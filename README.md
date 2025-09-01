# 🧪 NMR Spectrum Predictor

This project allows you to **predict ¹H and ¹³C NMR signals** for simple molecules based on a JSON database of functional groups. It also simulates **1H multiplicities** visually using matplotlib.

---

## 📁 Project Structure

src/
│── NMR_utils.py # Prediction and plotting functions
│── nmr_data.json # JSON with chemical groups and NMR data
│── NMR_generator.ipynb # Jupyter notebook with explanations and plots


---

## 🔧 How to Use

1. Open the `NMR_generator.ipynb` notebook in Jupyter.  
2. Run the cells sequentially.  
3. Enter the molecule formula in the format:

CH3-CH2-OH
CH3-CH2-CH2-OH
CH3-CO-CH3


4. The notebook will show:
   - A list of predicted ¹H signals with chemical shifts, multiplicity, and proton count
   - A simulated ¹H NMR spectrum with realistic multiplicity heights
   - A list of predicted ¹³C signals with chemical shifts
   - A simplified ¹³C NMR spectrum

---

## ⚡ Features

- Predicts ¹H and ¹³C NMR signals based on a JSON of functional groups
- Simulates **multiplets** using Pascal's triangle for ¹H signals
- Handles:
  - Singlets (s)
  - Doublets (d)
  - Triplets (t)
  - Quartets (q)
  - Multiplets (m)
- Fully modular: parsing, prediction, and plotting are separated in `NMR_utils.py`

---

## 📦 Requirements

- Python 3.8+
- Jupyter Notebook
- matplotlib

Install the requirements with:

```bash
pip install -r requirements.txt
