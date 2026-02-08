from scapy.all import rdpcap, IP, TCP, UDP, ICMP, Raw
import argparse
import string

def ascii_preview(data: bytes, limit: int = 64) -> str:
    """Show printable ASCII; replace others with '.' """
    data = data[:limit]
    printable = set(bytes(string.printable, "ascii"))
    return "".join(chr(b) if b in printable and chr(b) not in "\r\n\t" else "." for b in data)

def hex_preview(data: bytes, limit: int = 64) -> str:
    """Show hex bytes up to limit."""
    data = data[:limit]
    return " ".join(f"{b:02x}" for b in data)

def proto_name(pkt) -> str:
    if pkt.haslayer(TCP):
        return "TCP"
    if pkt.haslayer(UDP):
        return "UDP"
    if pkt.haslayer(ICMP):
        return "ICMP"
    return "OTHER"

def extract_payload(pkt) -> bytes:
    if pkt.haslayer(Raw):
        return bytes(pkt[Raw].load)
    return b""

def summarize_packet(pkt, idx: int, show_payload: bool, payload_limit: int):
    if not pkt.haslayer(IP):
        # Not IPv4 (could be ARP, IPv6, etc.)
        return

    ip = pkt[IP]
    proto = proto_name(pkt)
    src_ip = ip.src
    dst_ip = ip.dst

    src_port = dst_port = "-"
    if pkt.haslayer(TCP):
        src_port = str(pkt[TCP].sport)
        dst_port = str(pkt[TCP].dport)
    elif pkt.haslayer(UDP):
        src_port = str(pkt[UDP].sport)
        dst_port = str(pkt[UDP].dport)

    length = len(pkt)

    print(f"[{idx}] {src_ip}:{src_port} -> {dst_ip}:{dst_port}  |  {proto:<4}  |  len={length}")

    if show_payload:
        payload = extract_payload(pkt)
        if payload:
            hx = hex_preview(payload, payload_limit)
            asc = ascii_preview(payload, payload_limit)
            print(f"     payload(hex)  : {hx}")
            print(f"     payload(ascii): {asc}")
        else:
            print("     payload: <none>")

def main():
    parser = argparse.ArgumentParser(
        description="Offline PCAP Packet Analyzer (ethical: analyze captured files with permission only)"
    )
    parser.add_argument("pcap", help="Path to .pcap/.pcapng file (PCAP recommended)")
    parser.add_argument("--max", type=int, default=50, help="Max packets to display (default: 50)")
    parser.add_argument("--payload", action="store_true", help="Show payload preview (safe, truncated)")
    parser.add_argument("--payload-limit", type=int, default=64, help="Payload bytes to preview (default: 64)")
    parser.add_argument("--filter", choices=["tcp", "udp", "icmp", "ip"], help="Simple protocol filter")
    args = parser.parse_args()

    packets = rdpcap(args.pcap)

    shown = 0
    for i, pkt in enumerate(packets, start=1):
        if args.filter:
            if args.filter == "ip" and not pkt.haslayer(IP):
                continue
            if args.filter == "tcp" and not pkt.haslayer(TCP):
                continue
            if args.filter == "udp" and not pkt.haslayer(UDP):
                continue
            if args.filter == "icmp" and not pkt.haslayer(ICMP):
                continue

        summarize_packet(pkt, i, args.payload, args.payload_limit)
        shown += 1
        if shown >= args.max:
            break

    print(f"\nDisplayed {shown} packet(s).")

if __name__ == "__main__":
    main()
