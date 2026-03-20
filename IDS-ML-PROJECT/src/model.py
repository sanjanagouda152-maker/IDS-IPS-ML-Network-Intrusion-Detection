import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("../dataset/kdd.csv")

print("Dataset Loaded Successfully")

# Split features and label
X = data.drop('label', axis=1)
y = data['label']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

# IDS/IPS Output
print("\n--- IDS/IPS Output ---")
for i in y_pred[:10]:
    if i == 1:
        print("⚠️ Attack detected → Blocking traffic")
    else:
        print("✅ Normal traffic")