import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load dataset
file_path = "dataset.csv"
df = pd.read_csv(file_path)

# Print first rows to debug dataset issues
print("Dataset Preview:")
print(df.head())

# Updated column names based on your dataset
required_columns = ['protocol', 'src_ip', 'dst_ip', 'packet_length', 'label']
missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    print(f"Error: Missing columns {missing_columns} in the dataset.")
    exit()

# Label encoding for categorical data
categorical_columns = ['protocol', 'src_ip', 'dst_ip']
label_encoders = {}

for col in categorical_columns:
    label_encoders[col] = LabelEncoder()
    df[col] = label_encoders[col].fit_transform(df[col])

# Feature selection
X = df[['protocol', 'src_ip', 'dst_ip', 'packet_length']]
y = df['label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save the model and encoders
joblib.dump(model, 'ddos_model.pkl')
joblib.dump(label_encoders, 'label_encoders.pkl')

print("✅ Model trained and saved successfully!")
