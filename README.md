# 📱 Mobile Phone Price Prediction using Machine Learning

![Python](https://shields.io)
![Scikit-Learn](https://shields.io)
![Pandas](https://shields.io)

## 📌 Project Overview
Proyek ini bertujuan untuk membangun model Machine Learning yang dapat memprediksi rentang harga jual ponsel berdasarkan spesifikasi teknisnya (seperti RAM, memori internal, kapasitas baterai, dll). Proyek ini membantu produsen dan pengecer dalam menentukan strategi penetapan harga yang kompetitif di pasar.

## 📊 Dataset Features
Dataset yang digunakan mencakup berbagai spesifikasi teknis ponsel, antara lain:
*   **Battery Power**: Total energi yang dapat disimpan baterai (mAh).
*   **RAM**: Random Access Memory dalam Megabytes.
*   **Internal Memory**: Kapasitas penyimpanan internal (GB).
*   **Mobile Depth/Weight**: Dimensi fisik ponsel.
*   **Processor Cores**: Jumlah inti prosesor.
*   **Camera Pixels**: Resolusi kamera depan dan belakang.
*   **Screen Resolution**: Lebar dan tinggi resolusi layar.

## 🛠️ Workflow & Methodology
1.  **Data Exploratory Analysis (EDA)**: Melakukan analisis korelasi antar fitur untuk melihat faktor paling berpengaruh terhadap harga (misalnya: korelasi kuat antara RAM dan Harga).
2.  **Data Preprocessing**: 
    *   Handling missing values dan outliers.
    *   Feature Scaling menggunakan `StandardScaler` untuk menyeimbangkan rentang nilai antar fitur.
3.  **Model Development**: Menguji beberapa algoritma klasifikasi:
    *   Logistic Regression
    *   Decision Tree Classifier
    *   Random Forest Classifier (Best Performance)
4.  **Evaluation**: Mengukur kinerja model menggunakan **Accuracy Score**, **Precision**, **Recall**, dan **F1-Score**.

## 🚀 Key Results
*   Model **Random Forest** berhasil mencapai akurasi sebesar **92,7%** pada data pengujian.
*   Fitur **RAM** diidentifikasi sebagai prediktor paling signifikan dalam menentukan klasifikasi harga ponsel.

## 📁 Repository Structure
*   `notebooks/`: Jupyter Notebook berisi proses pembersihan data dan pelatihan model.
*   `data/`: Dataset mentah dan dataset yang telah diproses.
*   `models/`: File model yang telah dilatih (format .pkl atau .h5).
*   `requirements.txt`: Daftar library Python yang dibutuhkan.


**Created by Muhammad Fahri Novarian**  
