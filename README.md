# Sensor Data Analysis with NumPy

A Python project that simulates sensor readings and performs statistical analysis using **NumPy only**. The project demonstrates data preprocessing, rolling statistics, z-score normalization, and outlier detection without relying on Pandas.

---

## 📌 Project Overview

Sensor data often contains noise, fluctuations, and abnormal readings that can affect analysis. This project processes raw sensor data and identifies unusual observations using statistical techniques.

The analysis includes:

* Rolling Mean Calculation
* Rolling Standard Deviation Calculation
* Z-Score Normalization
* Outlier Detection

All computations are performed using **NumPy**.

---

## 🛠 Technologies Used

* Python 3.x
* NumPy

---

## 📂 Dataset

A synthetic dataset is used to simulate temperature sensor readings:

```python
sensor_data = np.array([
    20, 21, 22, 23, 21,
    22, 24, 25, 23, 22,
    100, 24, 23, 22, 21
])
```

The value **100** is intentionally included as an abnormal sensor reading to test outlier detection.

---

## ⚙️ Features

### 1. Rolling Mean

Computes the moving average over a fixed window size.

Example:

```text
Window Size = 3

[20, 21, 22] → Mean = 21
[21, 22, 23] → Mean = 22
```

---

### 2. Rolling Standard Deviation

Measures local variability within each rolling window.

Higher values indicate greater fluctuations in sensor readings.

---

### 3. Z-Score Normalization

Normalizes sensor values using:

```text
Z = (X - Mean) / Standard Deviation
```

This converts all readings into a common scale.

---

### 4. Outlier Detection

Readings are flagged as outliers if:

```text
|Z-Score| > 2
```

This identifies values significantly different from the rest of the dataset.

---

## 🚀 How to Run

### Clone Repository

```bash
git clone https://github.com/yourusername/sensor-data-analysis.git
```

### Navigate to Project

```bash
cd sensor-data-analysis
```

### Run Program

```bash
python sensor_analysis.py
```

---

## 📊 Sample Output

```text
Rolling Mean:
[21.00 22.00 22.00 22.00 22.33 23.67 24.00
 23.33 48.33 48.67 49.00 23.00 22.00]

Rolling Std:
[0.82 0.82 0.82 0.82 1.25 1.25 0.82
 1.25 36.54 36.31 36.06 0.82 0.82]

Z-Scores:
[-0.39 -0.34 -0.29 -0.23 -0.34 -0.29
 -0.18 -0.13 -0.23 -0.29 3.73 -0.18
 -0.23 -0.29 -0.34]

Outliers:
[100]
```

---

## 🔍 Results

The analysis successfully identifies:

* Normal sensor readings clustered around 20–25.
* An abnormal reading of 100.
* Significant increases in rolling mean and rolling standard deviation when the outlier enters the moving window.
* A z-score of approximately 3.73 for the outlier, exceeding the threshold of 2.

---

## 📈 Applications

Sensor data analysis is commonly used in:

* IoT Systems
* Smart Homes
* Industrial Monitoring
* Predictive Maintenance
* Healthcare Devices
* Environmental Monitoring

---

## 🎯 Learning Outcomes

Through this project, I gained experience with:

* NumPy array operations
* Statistical analysis
* Data normalization
* Rolling window calculations
* Outlier detection techniques
* Data preprocessing workflows

---

## 👩‍💻 Author

**Mehreen Fatima**

Computer Science Student | Python Developer | AI & Data Science Enthusiast
