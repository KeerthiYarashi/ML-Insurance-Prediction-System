# ML-Insurance-Prediction-System

Here is a **clean, professional README.md** you can **copy–paste directly into GitHub**.
No errors, no extra text — perfect for your insurance ML project.

---

# 🧠 Insurance Premium Prediction System

This project is an end-to-end machine learning system that predicts **insurance premium categories** using user details such as age, weight, height, income, smoking habits, city, and occupation. It includes **ML model training**, a **FastAPI backend**, and a **Streamlit frontend** for real-time predictions.

---

## 🚀 Project Overview

The system uses advanced feature engineering such as:

- **BMI calculation**
- **Age group classification**
- **Lifestyle risk categorization**
- **City tier classification**
- **Income level mapping**
- **Occupation type encoding**

A `RandomForestClassifier` is trained inside a preprocessing pipeline with:

- OneHotEncoding for categorical variables  
- Numerical feature handling  
- Pipeline → Model serialization using **pickle**

The trained model is deployed using **FastAPI**, and an interactive UI is built in **Streamlit** to send user inputs and display predictions.

---

## 🏗️ Tech Stack

### 🔹 Machine Learning
- Python  
- pandas  
- numpy  
- scikit-learn  
- RandomForestClassifier  

### 🔹 Backend (API)
- FastAPI  
- Pydantic  
- Uvicorn  
- Pickle model loading  

### 🔹 Frontend (UI)
- Streamlit  
- REST API (requests)

---

## 📁 Project Structure

```

.
├── model.pkl                # Trained ML model
├── main.py                  # FastAPI backend
├── app.py                   # Streamlit UI
├── insurance.csv            # Dataset
├── README.md                # Documentation
└── requirements.txt         # Python packages

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/insurance-premium-prediction-ml-fastapi-streamlit.git
cd insurance-premium-prediction-ml-fastapi-streamlit
````

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Run the Backend (FastAPI)

```bash
uvicorn main:app --reload
```

API Docs will be available at:
👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## 🖥️ Run the Frontend (Streamlit)

```bash
streamlit run app.py
```

---

## 📤 Example API Input

```json
{
  "age": 30,
  "weight": 70.5,
  "height": 1.75,
  "income_lpa": 5.5,
  "smoker": true,
  "city": "Surat",
  "occupation": "retired"
}
```

---

## 📥 Example Output

```json
{
  "predicted_premium": "medium"
}
```

---

## 🌱 Future Improvements

* SHAP-based model explainability
* Cloud deployment (Render/AWS/GCP)
* Database integration
* User authentication

---

## 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Acknowledgements

Built with ❤️ using Machine Learning, FastAPI, and Streamlit.

```

---


