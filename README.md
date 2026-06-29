# 🩺 Diabetes Prediction System Developed Using Deep Learning

A web-based healthcare application that predicts the risk of diabetes using a Deep Learning model built with TensorFlow/Keras. The system provides secure user authentication, prediction history, dashboard analytics, and an admin panel for managing users and predictions.

---

## 📌 Project Overview

The Diabetes Prediction System helps users estimate the likelihood of diabetes based on eight medical parameters. The application uses a trained Deep Learning model to classify users into **High Risk** or **Low Risk** categories and provides a confidence score for each prediction.

> **Note:** This application is intended for educational purposes and should not be considered a substitute for professional medical diagnosis.

---

## ✨ Features

### 👤 User Module

- User Registration
- Secure Login
- Password Hashing
- Dashboard with Analytics
- Diabetes Prediction
- Prediction Confidence Score
- Prediction History
- Profile Management
- Change Password
- Logout

### 🤖 Deep Learning Module

- TensorFlow/Keras Model
- Data Preprocessing using Scaler
- High Risk / Low Risk Prediction
- Confidence Score Generation

### 📊 Dashboard

- Total Predictions
- High Risk Count
- Low Risk Count
- Pie Chart Analytics
- Recent Predictions
- Health Tips

### 👨‍💼 Admin Module

- Admin Login
- Dashboard Statistics
- View All Users
- View All Predictions
- Delete Users
- Delete Predictions

---

## 🛠️ Technology Stack

| Category             | Technology                       |
| -------------------- | -------------------------------- |
| Programming Language | Python                           |
| Backend              | Flask                            |
| Frontend             | HTML, CSS, Bootstrap, JavaScript |
| Database             | MySQL                            |
| Deep Learning        | TensorFlow, Keras                |
| Data Processing      | NumPy, Pandas                    |
| Security             | Werkzeug Password Hashing        |

---

## 📂 Project Structure

```
Diabetes_Prediction-System/
│
├── ai/
│   └── predict.py
│
├── app/
│   ├── static/
│   └── templates/
│
├── database/
│   └── db.py
│
├── dataset/
│
├── models/
│
├── trained_model/
│   ├── diabetes_model.keras
│   └── scaler.pkl
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🧠 Input Parameters

The model uses the following medical parameters:

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Diabetes_Prediction-System.git
```

### 2. Open the Project

```bash
cd Diabetes_Prediction-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Update `database/db.py` with your own MySQL credentials.

### 7. Run the Application

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## 📈 Deep Learning Workflow

```
User Input
      │
      ▼
Data Preprocessing
      │
      ▼
Scaler Transformation
      │
      ▼
TensorFlow/Keras Model
      │
      ▼
Prediction
      │
      ▼
Confidence Score
      │
      ▼
Save to MySQL
      │
      ▼
Dashboard & History
```

---

## 🔮 Future Enhancements

- PDF Report Generation
- Email Notification
- Explainable AI
- Cloud Deployment
- Mobile Application
- Doctor Recommendation Module

---

## 👩‍💻 Author

**Sneha Saldur**

Bachelor Of Engineering(BE.IT)

---

## 📄 License

This project is developed for educational and academic purposes.
