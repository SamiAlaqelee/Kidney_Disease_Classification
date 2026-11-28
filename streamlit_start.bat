@echo off
call "C:\Users\Dell\anaconda3\Scripts\activate.bat" "C:\Users\Dell\anaconda3\envs\tf210-gpu"

cd /d "C:\Users\Dell\Desktop\Kidney_Disease_Classification"

python -m streamlit run app.py

pause