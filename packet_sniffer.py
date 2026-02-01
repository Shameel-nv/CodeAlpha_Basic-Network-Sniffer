from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP

def packet_analyzer(packet):
    if IP in packet:
        print("\n==============================")
        print("Source IP      :", packet[IP].src)
        print("Destination IP :", packet[IP].dst)

        if TCP in packet:
            print("Protocol       : TCP")
            print("Source Port    :", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)

        elif UDP in packet:
            print("Protocol       : UDP")
            print("Source Port    :", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)

        elif ICMP in packet:
            print("Protocol       : ICMP")

        # Show payload if exists
        payload = bytes(packet[IP].payload)
        if payload:
            print("Payload        :", payload[:50])  # first 50 bytes

print("Starting packet capture... Press Ctrl+C to stop.")
sniff(count=10, prn=packet_analyzer)
