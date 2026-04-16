# 🚀 SDN Traffic Monitoring using Mininet

## 📌 Project Overview

This project demonstrates **traffic monitoring in a Software Defined Network (SDN)** using **Mininet**, **POX Controller**, and a **Python-based monitoring module**.

The system simulates a network, generates traffic between hosts, and periodically collects **packet and byte statistics** from network interfaces.

---

## 🎯 Objectives

* Simulate a network using Mininet
* Implement a controller using POX
* Monitor network traffic in real-time
* Collect packet and byte statistics
* Generate periodic reports

---

## 🧱 Technologies Used

* 🐧 Linux (Ubuntu)
* 🌐 Mininet
* 🧠 POX Controller
* 🐍 Python 3

---

## 📂 Project Structure

```
mininetproj/
│
├── monitor.py        # Traffic monitoring script
├── stats.txt         # Generated report file
├── pox/              # POX controller
└── .gitignore
```

---

## ⚙️ How to Run the Project

### 🟢 Step 1: Start POX Controller

```
cd ~/mininetproj/pox
./pox.py forwarding.l2_learning
```

---

### 🟦 Step 2: Start Mininet

Open a new terminal:

```
cd ~/mininetproj
sudo mn --topo single,3 --controller=remote
```

---

### 🧪 Step 3: Test Connectivity

Inside Mininet:

```
pingall
```

---

### 🔁 Step 4: Generate Traffic

```
h1 ping h2
```

---

### 🖥️ Step 5: Run Monitoring Script

Open another terminal:

```
cd ~/mininetproj
python3 monitor.py
```

---

### 📊 Step 6: View Report

```
cat stats.txt
```

---

## 📈 Features

* ✔ Real-time traffic monitoring
* ✔ Packet and byte statistics
* ✔ Periodic updates (every 5 seconds)
* ✔ Report generation
* ✔ SDN-based architecture

---

## 🧠 Working Principle

* **Mininet** creates a virtual network with hosts and switches
* **POX Controller** manages packet forwarding decisions
* **Python script** extracts network statistics using system commands
* Data is displayed and stored for analysis

---

## 📌 Notes

* Virtual environments are excluded using `.gitignore`
* POX is included for easy setup and reproducibility

---

## 👨‍💻 Author

**Aryan Mittal**
GitHub: https://github.com/aryanmittal2107

---
