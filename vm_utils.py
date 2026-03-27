import subprocess, os

VM="asterior@192.168.56.103"
REMOTE_DIR="/home/asterior/sandbox_run"

def vm_copy(local_path):
    name = os.path.basename(local_path)
    subprocess.run(f"sshpass -p 1253 scp {local_path} {VM}:{REMOTE_DIR}/{name}", shell=True, check=True)
    return name

def vm_execute(name):
    cmd = (
        f"sshpass -p 1253 ssh {VM} "
        f"'{REMOTE_DIR}/behavior_monitor.sh {name}'"
    )
    subprocess.run(cmd, shell=True, check=True)

def vm_pull_logs():
    subprocess.run(
        f"sshpass -p 1253 scp {VM}:{REMOTE_DIR}/*.log logs/",
        shell=True, check=True
    )

