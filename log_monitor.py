import subprocess

cmd = ['tail', '-f', '/var/log/auth.log']

print("Monitoring SSH logs for the failed logins....\n")

process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)

for line in process.stdout:

    print(line.strip(), flush=True)
    
    if 'Failed password' in line:
    
        print("ALERT : Failed login detected", flush=True)
