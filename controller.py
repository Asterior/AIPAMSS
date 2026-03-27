import serial, time, hashlib
from usb_utils import wait_for_usb, list_usb_files, select_file, stage_file
from vm_utils import vm_copy, vm_execute, vm_pull_logs
from ml_engine import analyze
from logger import log_result

SERIAL_PORT = "/dev/ttyACM0"
BAUD = 115200

def info(m): print(f"[INFO] {m}", flush=True)
def warn(m): print(f"[WARN] {m}", flush=True)

def relay_on(s): s.write(b'1'); time.sleep(0.2)
def relay_off(s): s.write(b'0'); time.sleep(0.2)

def main():
    info("Secure USB Gateway initialized")

    ser = serial.Serial(SERIAL_PORT, BAUD, timeout=2)
    info("STM32F429 detected")
    info("Relay State: LOCKED (Fail-Safe)")

    input("Press STM32 USER button, then ENTER to ARM")
    relay_on(ser)

    info("Waiting for USB device...")
    wait_for_usb()
    info("USB detected")

    files = list_usb_files()
    fname = select_file(files)

    staged = stage_file(fname)
    info(f"[file] {fname}: staged")

    vm_file = vm_copy(staged)
    info("[proc] Executing in sandbox (30s window)")
    vm_execute(vm_file)

    info("[proc] Pulling logs")
    vm_pull_logs()

    verdict, confidence, features = analyze(fname)

    sha = hashlib.sha256(open(staged,"rb").read()).hexdigest()
    log_result(fname, sha, verdict, confidence, features)

    if verdict in ("malware","suspicious"):
        warn(f"{fname} → {verdict.upper()}")
        relay_off(ser)
    else:
        info(f"{fname} → BENIGN")

    info("Analysis complete")

if __name__ == "__main__":
    main()

