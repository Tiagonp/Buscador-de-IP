from scapy.all import ARP, Ether, srp, conf

conf.verb = 0

INTERFACE = "en0"  # ajuste se necessário

def scan(ip_range):
    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp

    result = srp(packet, timeout=3, iface=INTERFACE)[0]

    for sent, received in result:
        print(received.psrc, received.hwsrc)


scan("192.168.1.1/24")