import numpy as np
import joblib

# Load trained model and encoders
model = joblib.load('ddos_model.pkl')
label_encoders = joblib.load('label_encoders.pkl')

# Function to predict DDoS attack
def predict_ddos(protocol, src_ip, dst_ip, packet_length):
    try:
        # Encode categorical inputs
        protocol = label_encoders['protocol'].transform([protocol])[0]
        src_ip = label_encoders['src_ip'].transform([src_ip])[0]
        dst_ip = label_encoders['dst_ip'].transform([dst_ip])[0]

        # Create input array
        input_data = np.array([[protocol, src_ip, dst_ip, packet_length]])

        # Make prediction
        prediction = model.predict(input_data)
        return "🚨 DDoS Attack Detected" if prediction[0] == 1 else "✅ Normal Traffic"

    except Exception as e:
        return f"⚠️ Error: {e}"

# Example Usage
print(predict_ddos(6, '192.168.1.2', '192.168.1.1', 450))
