# 🎬 Movie Recommendation System — Python 3.14

This project implements a **content-based movie recommendation system** using:

- Python 3.14
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## Project structure

```text
Recommendation_System_Project/
│
├── app.py
├── movies.csv
├── requirements.txt
├── README.md
└── run_app.bat
```

## Why Python 3.14?

This project is specifically prepared for **Python 3.14 (64-bit)**.

Current Streamlit documentation lists Python 3.14 as supported. Pandas 2.3.3 added general Python 3.14 compatibility, and current scikit-learn releases provide Python 3.14 support/wheels. 

## Run in VS Code — Windows

### 1. Open the project

Extract the ZIP and open the `Recommendation_System_Project` folder in VS Code.

### 2. Check Python

Open **Terminal → New Terminal** and run:

```powershell
python --version
```

You should see:

```text
Python 3.14.x
```

If Windows has multiple Python versions, you can check:

```powershell
py -0p
```

### 3. Create a Python 3.14 virtual environment

If `python` already points to Python 3.14:

```powershell
python -m venv venv
```

Or explicitly use the Python launcher:

```powershell
py -3.14 -m venv venv
```

### 4. Activate the environment

```powershell
.env\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then run:

```powershell
.env\Scripts\Activate.ps1
```

You should see:

```text
(venv) PS C:\...\Recommendation_System_Project>
```

### 5. Confirm the virtual environment uses Python 3.14

```powershell
python --version
```

It should show:

```text
Python 3.14.x
```

### 6. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 7. Install all project packages

```powershell
python -m pip install -r requirements.txt
```

### 8. Run the application

```powershell
python -m streamlit run app.py
```

The app normally opens at:

```text
http://localhost:8501
```

If it does not open automatically, copy the Local URL shown in the terminal into your browser.

## One-click Windows option

You can also double-click:

```text
run_app.bat
```

It creates the virtual environment if necessary, installs the dependencies, and starts Streamlit.

## If `streamlit` is not recognized

Use:

```powershell
python -m streamlit run app.py
```

instead of:

```powershell
streamlit run app.py
```

## How the recommendation model works

```text
Movie Dataset
     ↓
Genre + Overview + Keywords + Cast + Director
     ↓
TF-IDF Vectorization
     ↓
Cosine Similarity
     ↓
Most Similar Movies
     ↓
Streamlit Recommendation UI
```

## If pip installation gives a network/DNS error

If you see an error such as:

```text
Temporary failure in name resolution
```

the package index cannot be reached. Check your internet connection and retry:

```powershell
python -m pip install -r requirements.txt
```

Do not install the packages globally when using this project; keep them inside the `venv`.
