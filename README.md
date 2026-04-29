# disability-pension-survival-analysis

# Disability Pension Risk Modeling using Survival Analysis and Explainable AI

## 🎯 Objective

This project implements survival analysis and machine learning models to study risk factors associated with disability pension in early adulthood.

The work is inspired by research on the long-term impact of adolescent chronic pain and psychological distress using large-scale registry data.

---

## 🔬 Methods

### Survival Analysis

* Cox Proportional Hazards model
* Kaplan-Meier estimation

### Machine Learning

* Random Survival Forest / Gradient Boosting Survival

### Evaluation

* Concordance Index (C-index)
* Time-dependent performance metrics

### Explainability

* SHAP-based feature importance
* Identification of key risk drivers

---

## 📊 Key Insights

* Demonstrates how early-life health factors influence long-term outcomes
* Highlights differences between statistical and ML approaches
* Shows how explainability methods can support interpretation of survival models

---

## 📄 Related Publication

Gorosito et al., *Disability pension during emerging adulthood: Insights from the Young-HUNT study*, International Journal of Medical Informatics, 2026. 10.1016/j.ijmedinf.2025.106216

---

## ⚠️ Data Availability

Due to privacy restrictions, the original registry data cannot be shared.
Synthetic or user-provided datasets can be used following the expected format.

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
python main.py
```
