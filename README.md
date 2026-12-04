# EduPredict – Student Performance Prediction in Online Courses

EduPredict is a machine learning-based web application designed to analyze student performance and predict academic outcomes using student-related data.

## Project Overview

EduPredict helps analyze student performance in online courses using machine learning techniques. The project includes datasets, Jupyter notebooks, static resources, and a Django-based application for managing student performance prediction workflows.

## Features

- Student performance prediction
- Dataset management
- Machine learning model development
- Data preprocessing and analysis
- Performance analysis and visualization
- Downloadable student reports
- Web-based application
- Organized project structure

## Technologies Used

- Python
- Django
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- HTML
- CSS
- Jupyter Notebook

## Project Structure

```text
Student_Performance_Prediction_In_Online/
│
├── data/                       # Project data
├── dataset/                    # Student datasets
├── downloaded_st_reports/      # Downloaded student reports
├── notebook/                   # Jupyter notebooks
├── static/                     # CSS, JavaScript and static assets
├── student_performance/        # Main Django application
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ansarkp100/Student_Performance_Prediction_In_Online.git
cd Student_Performance_Prediction_In_Online
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

Navigate to the directory containing `manage.py` and execute:

```bash
python manage.py migrate
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Machine Learning

The project uses machine learning techniques to analyze student-related datasets and support student performance prediction.

## Repository

GitHub: https://github.com/ansarkp100

## Author

**K ANSAR**

- GitHub: https://github.com/ansarkp100
- Portfolio: https://ansarkp10.github.io/
- Projects Portfolio: https://akprojecthub.github.io/

---

*Developed as a machine learning-based student performance prediction project.*
