@echo off
echo ==========================================
echo Movie Recommendation System - Python 3.14
echo ==========================================

py -3.14 -m venv venv
call venv\Scripts\activate

python --version
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m streamlit run app.py
pause
