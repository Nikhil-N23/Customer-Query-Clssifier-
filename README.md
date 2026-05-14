# Customer Query Classifier

A complete Machine Learning mini-project that classifies customer queries into four categories: **Billing**, **Technical**, **Sales**, and **General**.

## 📁 Project Structure

```
customer-query-classifier/
│
├── dataset/             # Contains training and testing data
│   ├── train.csv
│   └── test.csv
│
├── models/              # Saved model files
│   └── classifier.pkl
│
├── src/                 # Source code for model training and prediction
│   ├── train.py
│   ├── predict.py
│   └── preprocess.py
│
├── app/                 # Streamlit web application
│   └── app.py
│
├── notebooks/           # Jupyter notebooks for exploration
│   └── exploration.ipynb
│
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── .gitignore           # Git ignore rules
```

## ⚙️ Requirements

- Python 3.8+
- Pandas, Scikit-learn, Streamlit

## 🚀 Steps to Run

### 1. Set up the Environment

It is recommended to use a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Or on Mac/Linux
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Train the Model

Run the training script to evaluate the model and generate the `classifier.pkl` file:

```bash
python src/train.py
```

This will output the model accuracy and save the trained model into the `models/` directory.

### 3. Test from Command Line (Optional)

You can interact with the trained model directly from the command line:

```bash
python src/predict.py
```

### 4. Launch the Web Application

Run the Streamlit app to use the visual interface:

```bash
streamlit run app/app.py
```

The application will open in your default web browser at `http://localhost:8501`.
