# Network Intrusion Detection System (NIDS)

A Machine Learning-powered Intrusion Detection System built using the NSL-KDD dataset to identify malicious network traffic and classify potential cyber attacks.

This project started as a machine learning experiment and evolved into a deployable application with a FastAPI backend. Along the way, I explored model evaluation, generalization, threshold tuning, deployment challenges, and real-world tradeoffs between detecting attacks and minimizing false alarms.

---

## Project Overview

Modern networks generate massive amounts of traffic, making manual threat detection impractical.

The goal of this project is to:

* Detect malicious network activity
* Classify traffic as Normal or Attack
* Reduce missed attacks (False Negatives)
* Evaluate models on truly unseen data
* Expose predictions through a FastAPI API

---

## Dataset

Dataset Used: **NSL-KDD**

The NSL-KDD dataset is an improved version of the KDD Cup 1999 dataset and contains multiple categories of network attacks.

### Attack Categories

* DoS (Denial of Service)
* Probe Attacks
* R2L (Remote to Local)
* U2R (User to Root)

For this implementation:

```text
Normal Traffic  → 0
Attack Traffic  → 1
```

---

## Machine Learning Pipeline

### Data Preparation

* Data cleaning and inspection
* Feature analysis
* Binary target creation
* One-Hot Encoding for categorical features
* Feature Scaling for numerical features
* ColumnTransformer + Pipeline architecture

### Models Evaluated

* Logistic Regression
* Random Forest

### Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1 Score
* Confusion Matrix

---

## What Made This Project Interesting

This project was not about achieving the highest possible accuracy.

Several practical machine learning concepts appeared during development:

### Generalization

The model achieved very high validation accuracy during training, but performance dropped on the official NSL-KDD test set.

This demonstrated the difference between:

```text
Performing well on familiar data
vs
Performing well on truly unseen data
```

and highlighted why generalization matters more than training accuracy.

---

### Distribution Shift

The official test dataset contained different attack distributions and attack patterns compared to the training dataset.

This showed how real-world performance can differ significantly from validation performance.

---

### Precision vs Recall Tradeoff

In cybersecurity:

```text
False Positive  = False Alarm
False Negative  = Missed Attacker
```

A missed attacker can be more dangerous than generating additional alerts.

Because of this, model evaluation focused heavily on Recall and False Negatives rather than only Accuracy.

---

### Threshold Tuning

One of the most valuable discoveries during the project was that tuning the classification threshold improved results more effectively than simply switching models.

Instead of accepting the default threshold, multiple thresholds were evaluated to find a better balance between:

* Detecting attacks
* Reducing false alarms

---

### Deployment Challenge

While integrating the model into FastAPI, I discovered that the model had been trained using the `difficulty` feature from the dataset.

Since this feature would not be available in a real production environment, it was removed and the model was retrained.

This was an important lesson in the difference between notebook experiments and production-ready machine learning systems.

---

## Final Model

Model:

```text
Logistic Regression
```

Selected Threshold:

```text
0.04
```

Final Evaluation (Official NSL-KDD Test Set):

| Metric    | Score |
| --------- | ----- |
| Accuracy  | 81%   |
| Precision | 88%   |
| Recall    | 76%   |

The selected threshold provided a balanced tradeoff between attack detection performance and false alarm rate.

---

## Backend API

The trained pipeline was exported using Joblib and integrated into a FastAPI backend.

### Features

* Model loading using Joblib
* Automatic preprocessing through Scikit-Learn Pipeline
* JSON request/response support
* Swagger UI documentation
* Real-time prediction endpoint

Example Response:

```json
{
  "prediction": "Attack",
  "attack_probability": 0.5567,
  "threshold": 0.04
}
```

---

## Tech Stack

### Machine Learning

* Python
* Pandas
* NumPy
* Scikit-Learn

### Backend

* FastAPI
* Uvicorn
* Joblib
* Pydantic

### Development

* Kaggle
* VS Code
* Git
* GitHub

---

## Project Structure

```text
Network-Intrusion-Detection-System/

├── notebooks/
│   └── intrusion_detection.ipynb
│
├── backend/
│   ├── app.py
│   └── nids_model.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Future Improvements

* Multi-class attack classification
* XGBoost implementation
* Real-time packet monitoring
* Docker containerization
* Cloud deployment
* Interactive frontend dashboard
* Live network traffic monitoring

---

## Key Takeaway

This project taught me that machine learning is much more than training a model.

A significant amount of work goes into:

* Understanding the data
* Evaluating generalization
* Handling distribution shifts
* Tuning decision thresholds
* Debugging deployment issues
* Building systems that work outside a notebook

The most important lesson was learning how to think through machine learning problems rather than simply optimizing for accuracy.
