# collect_ips.py - extract unique IPv4 addresses from a log file
import re
from pathlib import Path
def extract_ips_from_log(file_path):
    with open(file_path, "r") as f:
        log_data = f.read()
    ips = re.findall(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', log_data)
    # simple filter to drop obviously invalid octets >255
    def valid(ip):
        return all(0 <= int(x) <= 255 for x in ip.split("."))
    return sorted(list({ip for ip in ips if valid(ip)}))
if __name__ == "__main__":
    path = Path(__file__).parent.parent / "data" / "sample_firewall_logs.txt"
    ips = extract_ips_from_log(path)
    out = Path(__file__).parent.parent / "data" / "extracted_ips.txt"
    out.write_text("\n".join(ips))
    print(f"Extracted {len(ips)} IPs to {out}")
