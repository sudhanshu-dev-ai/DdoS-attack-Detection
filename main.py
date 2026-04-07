import socket
import pandas as pd
import joblib
from scapy.all import sniff, IP
import os
import platform
from flask import Flask, render_template

# Load AI model
model = joblib.load("ddos_model.pkl")

# Log file
BLOCKED_IPS_FILE = "logs/attack_logs.txt"

# Function to block an IP
def block_ip(ip):
    if platform.system() == "Windows":
        os.system(f'netsh advfirewall firewall add rule name="BLOCK {ip}" dir=in action=block remoteip={ip}')
    else:
        os.system(f'sudo iptables -A INPUT -s {ip} -j DROP')
    with open(BLOCKED_IPS_FILE, "a") as f:
        f.write(f"Blocked IP: {ip}\n")
    print(f"🚫 IP Blocked: {ip}")

# Extract features from packet
def extract_features(packet):
    try:
        if packet.haslayer(IP):
            src_ip = packet[IP].src
            dst_ip = packet[IP].dst
            proto = packet[IP].proto
            pkt_length = len(packet)
            return [src_ip, dst_ip, proto, pkt_length]
    except Exception as e:
        print(f"Error extracting features: {e}")
    return None

# Process packet for prediction
def process_packet_data(packet):
    features = extract_features(packet)
    if features:
        df = pd.DataFrame([features], columns=["src_ip", "dst_ip", "protocol", "packet_length"])
        df["protocol"] = df["protocol"].astype(int)
        df["packet_length"] = df["packet_length"].astype(int)
        return df
    return None

# Detect DDoS attacks
def detect_ddos(packet):
    data = process_packet_data(packet)
    if data is not None:
        src_ip = data["src_ip"][0]
        data = data.drop(columns=["src_ip", "dst_ip"], errors="ignore")
        prediction = model.predict(data)
        if prediction == 1:
            print(f"🚨 DDoS Attack Detected from {src_ip}! 🚨")
            block_ip(src_ip)
        else:
            print("✅ Normal Traffic")

# Start real-time monitoring
print("🔍 Monitoring network traffic in real-time...")
sniff(filter="ip", prn=detect_ddos, store=0)
