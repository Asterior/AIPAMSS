import os
import time
import shutil

USB_MOUNT_BASE = "/media/wedney"
STAGING_DIR = "staging"

def wait_for_usb():
    while True:
        mounts = os.listdir(USB_MOUNT_BASE)
        if mounts:
            return os.path.join(USB_MOUNT_BASE, mounts[0])
        print("[INFO] Waiting for USB device...")
        time.sleep(1)

def list_usb_files():
    usb = wait_for_usb()
    return [
        f for f in os.listdir(usb)
        if os.path.isfile(os.path.join(usb, f))
    ]

def select_file(files):
    if len(files) == 1:
        return files[0]

    print("[INFO] Multiple files detected:")
    for i, f in enumerate(files, 1):
        print(f"  [{i}] {f}")

    idx = int(input("Select file to analyze: "))
    return files[idx - 1]

def stage_file(fname):
    usb = wait_for_usb()
    os.makedirs(STAGING_DIR, exist_ok=True)

    src = os.path.join(usb, fname)
    dst = os.path.join(STAGING_DIR, fname)

    shutil.copy(src, dst)
    os.chmod(dst, 0o755)

    return dst

