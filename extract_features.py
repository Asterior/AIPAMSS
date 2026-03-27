import re
import hashlib
from collections import Counter
from scapy.all import rdpcap

def extract_features(strace_file, files_file, pcap_file):
    with open(strace_file, "r", errors="ignore") as f:
        strace_data = f.read()

    # Syscall extraction
    syscalls = re.findall(r"([a-zA-Z_][a-zA-Z0-9_]*)\(", strace_data)
    syscall_count = len(syscalls)
    unique_syscalls = len(set(syscalls))

    counter = Counter(syscalls)
    write_ops = counter.get("write", 0)
    read_ops = counter.get("read", 0)
    open_ops = counter.get("openat", 0)

    # Simple entropy
    import math
    freq = counter.values()
    total = sum(freq)
    entropy = 0
    for c in freq:
        p = c / total
        entropy -= p * math.log2(p)

    # File operations
    file_creations = 0
    file_modifications = 0

    try:
        with open(files_file, "r") as f:
            for line in f:
                if "CREATE" in line:
                    file_creations += 1
                if "MODIFY" in line or "CLOSE_WRITE" in line:
                    file_modifications += 1
    except:
        pass

    # Network packets
    try:
        packets = rdpcap(pcap_file)
        net_packets = len(packets)
    except:
        net_packets = 0

    return {
        "syscall_count": syscall_count,
        "unique_syscalls": unique_syscalls,
        "write_ops": write_ops,
        "read_ops": read_ops,
        "open_ops": open_ops,
        "entropy": entropy,
        "file_creations": file_creations,
        "file_modifications": file_modifications,
        "net_packets": net_packets
    }


if __name__ == "__main__":
    f = extract_features(
        "logs/strace.log",
        "logs/files.log",
        "logs/net.pcap"
    )
    print(f)
