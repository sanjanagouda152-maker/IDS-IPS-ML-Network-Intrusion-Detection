# Intrusion Detection and Prevention System (IDS/IPS) using Machine Learning

## Project Overview
An Intrusion Detection and Prevention System (IDS/IPS) is used to monitor network traffic and identify malicious activities such as unauthorized access, attacks, or misuse.
Traditional IDS/IPS systems depend on signature-based detection, which can only detect known threats. This project uses Machine Learning (ML) techniques to build an intelligent system that can detect both known and unknown attacks by analyzing patterns in network traffic data.

## Technologies Used
-NumPy
-Pandas
-Scikit-learn
-Dataset: KDD Cup 99 / NSL-KDD dataset
-Platform: Jupyter Notebook / VS Code
-Machine Learning Algorithms:
-Decision Tree
-Random Forest
-Logistic Regression

## Features
-Detects malicious and normal network traffic
-Classifies different types of attacks (DoS, Probe, R2L, U2R)
-Uses ML models for accurate prediction
-Real-time or batch data analysis
-Alerts user when intrusion is detected
-Can block suspicious activity (basic IPS functionality)
-High accuracy compared to traditional systems

## Project Structure
Intrusion Detection and Prevention System (IDS/IPS) using Machine Learning

dataset-kdd.csv

src-model.py

README.md

screenshots

PROJECT_REPORT.md

## How to run the Project
Step 1: Install Python
Make sure Python is installed on your system.
Step 2: Install Required Libraries
Open terminal or command prompt and run:

pip install -r requirements.txt
Step 3: Run the Project
Execute the main file:

python main.py
Step 4: Input Data
Provide network traffic data (CSV file)
The system processes the data and predicts whether it is normal or an attack

## Output
Displays whether the traffic is:
Normal or Malicious
Shows type of attack (if detected)
Accuracy of the model (e.g., 95%+)
Example Output:

Input Data: [network features]
Prediction: Attack Detected (DoS)
Action: Alert Generated / IP Blocked

## Team Members
- Samiksha Naik, 
- Sanjana Gouda, 
- Akshata Gunagi, 
- Deepashree Gunagi, 
- Krutika Naik,
- Renuka Gadiga.