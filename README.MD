Here’s a clean, professional **`README.md`** for your project. You can copy-paste it directly 👇



# 📊 Sales Prediction Web App (FastAPI + ML)

This project is a **Sales Prediction web application** built using **Machine Learning** and **FastAPI**. A **Linear Regression model** is trained on advertising data to predict product sales based on **TV, Radio, and Newspaper advertising spend**. The application features a **dark neon glowing UI** for an interactive user experience.



## 🚀 Features

* 🔮 Predict sales using ML (Linear Regression)
* 🌑 Dark neon glowing user interface
* 🧠 Trained on real advertising dataset
* ⚡ FastAPI backend for high performance
* 🖥️ User-friendly web form
* 📈 Instant prediction results


## 🧠 Machine Learning Model

* Algorithm: **Linear Regression**
* Dataset: `Advertising.csv`
* Features:

  * TV Advertising
  * Radio Advertising
  * Newspaper Advertising
* Target:

  * Sales



## 📁 Project Structure

```
project/
│── main.py
│── model.pkl
│── Advertising.csv
│── templates/
│   └── index.html
│── static/
│   └── style.css
│── README.md
```



## 🛠️ Technologies Used

* Python
* FastAPI
* Scikit-learn
* Pandas, NumPy
* HTML, CSS (Neon Dark UI)
* Jinja2
* Joblib

---

## ▶️ How to Run the Project

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd project
```

2. **Install dependencies**

```bash
pip install fastapi uvicorn scikit-learn pandas numpy matplotlib seaborn joblib
```

3. **Run the FastAPI server**

```bash
uvicorn main:app --reload
```

4. **Open in browser**

```
http://127.0.0.1:8000
```


## 🎯 Input Recommendations

| Feature   | Recommended Range |
| --------- | ----------------- |
| TV        | 0 – 300           |
| Radio     | 0 – 50            |
| Newspaper | 0 – 120           |

💡 Best results usually come from **high TV + Radio** spend.


## 📌 Future Improvements

* 📊 Add interactive graphs
* 🎚️ Sliders for input values
* 🌐 Deploy on cloud (Render / Railway)
* 🤖 Multiple ML models comparison

