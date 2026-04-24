import customtkinter as ctk
from scapy.all import ARP, Ether, srp, conf
import socket

# Aparência moderna
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

INTERFACE = "en0"

INTELBRAS_OUIS = [
    "F4:4E:FD",
    "C8:3A:35",
    "00:1A:2B",
]

def scan_network(ip_range):
    conf.verb = 0

    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp

    try:
        result = srp(packet, timeout=2, iface=INTERFACE)[0]
    except:
        return []

    devices = []

    for sent, received in result:
        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc.upper()
        })

    return devices


def is_intelbras(mac):
    return mac[:8] in INTELBRAS_OUIS


def check_http(ip):
    try:
        s = socket.create_connection((ip, 80), timeout=1)
        s.close()
        return "Sim"
    except:
        return "Não"


def start_scan():
    ip_range = entry.get()

    textbox.delete("0.0", "end")
    textbox.insert("end", "🔍 Escaneando...\n")

    devices = scan_network(ip_range)

    encontrados = 0

    for d in devices:
        if is_intelbras(d["mac"]):
            http = check_http(d["ip"])

            textbox.insert("end", f"{d['ip']} | {d['mac']} | HTTP: {http}\n")
            encontrados += 1

    textbox.insert("end", f"\n✅ {encontrados} dispositivos encontrados")


# ==============================
# UI
# ==============================

app = ctk.CTk()
app.title("Scanner Intelbras")
app.geometry("700x500")

# Campo IP
entry = ctk.CTkEntry(app, placeholder_text="192.168.0.1/24", width=300)
entry.pack(pady=20)

# Botão
button = ctk.CTkButton(app, text="Buscar", command=start_scan)
button.pack(pady=10)

# Área de saída
textbox = ctk.CTkTextbox(app, width=600, height=350)
textbox.pack(pady=20)

app.mainloop()