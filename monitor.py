import time
import re
import os

def get_stats():
    output = os.popen("ifconfig").read()

    rx_packets = re.findall(r"RX packets (\d+)", output)
    tx_packets = re.findall(r"TX packets (\d+)", output)

    bytes_matches = re.findall(r"bytes (\d+)", output)

    rx_bytes = bytes_matches[::2]
    tx_bytes = bytes_matches[1::2]

    return rx_packets, tx_packets, rx_bytes, tx_bytes


while True:
    rx_p, tx_p, rx_b, tx_b = get_stats()

    print("===== TRAFFIC STATS =====")
    print("RX packets:", rx_p)
    print("TX packets:", tx_p)
    print("RX bytes:", rx_b)
    print("TX bytes:", tx_b)

    with open("stats.txt", "a") as f:
        f.write("===== TRAFFIC STATS =====\n")
        f.write(f"RX packets: {rx_p}\n")
        f.write(f"TX packets: {tx_p}\n")
        f.write(f"RX bytes: {rx_b}\n")
        f.write(f"TX bytes: {tx_b}\n\n")

    time.sleep(5)
