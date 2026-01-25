
# SSH Failed Login Monitor

A simple Python script to monitor SSH failed login attempts in real-time by watching /var/log/auth.log. This can help system administrators detect brute-force attacks or suspicious login activity on Linux systems.

## 🚀 Features

- Monitors /var/log/auth.log continuously in real-time

- Detects failed SSH login attempts (Failed password)

- Prints alerts immediately when suspicious activity is detected

- Lightweight and easy to run on any Linux distribution

## Implementation

🔹Step 1: Update System sudo apt update && sudo apt upgrade -y 

🔹 Step 2: Install a Simple Service (Apache or SSH)

Option A: Apache Web Server 

sudo apt install apache2 -y 

sudo systemctl start apache2 

sudo systemctl enable apache2 

👉 Now open your browser and go to http://127.0.0.1 — you should see the default Apache page. 

Option B: SSH Server

sudo apt install openssh-server -y 

sudo systemctl start ssh

sudo systemctl enable ssh 

👉 This allows remote login attempts, which will generate logs in /var/log/auth.log. 

🔹 Step 3: Locate Logs Auth logs (login attempts):

sudo tail -f /var/log/auth.log 

System logs:

sudo tail -f /var/log/syslog 

💡 If you try wrong SSH logins (ssh user@localhost with a wrong password), you’ll see “Failed password” messages in auth.log. 

🔹 Step 4: Create a Log Monitoring Script 

## Example in Python

    import subprocess

    cmd = ['tail', '-f', '/var/log/auth.log']

    print("Monitoring SSH logs for the failed logins....\n")

    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)

    for line in process.stdout:

    print(line.strip(), flush=True)
    
    if 'Failed password' in line:
    
        print("ALERT : Failed login detected", flush=True)
        
Save it as log_monitor.py and run: python3 log_monitor.py 

## outputs

1.<img width="1280" height="720" alt="image" src="https://github.com/user-attachments/assets/e3dbb145-ce38-4e84-aa75-b68ba016c11f" />

2.<img width="1280" height="720" alt="image" src="https://github.com/user-attachments/assets/2aa956ef-37d3-4571-b2e1-ca32d2edc6e5" />



## 📌 Future Improvements

Save failed login attempts to a separate log file

Email/Slack/Telegram notifications on repeated failed attempts

Threshold-based alerting (e.g., 5 failed attempts in 1 minute)

Dockerized version for quick deployment

