from scapy.all import sniff
import mysql.connector
import datetime

def process_packet(packet):
    try:
        if packet.haslayer("IP"):
            size = len(packet)
            src_ip = packet["IP"].src
            dst_ip = packet["IP"].dst

            if packet.haslayer("TCP"):
                protocol = "TCP"
                protocol_num = 1
            else:
                protocol = "UDP"
                protocol_num = 2

            conn = mysql.connector.connect(
                host="localhost",
                user="root",          # change if needed
                password="P@ssw0rd",   # change if needed
                database="network_monitor"
            )

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO traffic (packet_size, protocol, time, src_ip, dst_ip)
                VALUES (%s, %s, %s, %s, %s)
            """, (size, protocol, str(datetime.datetime.now()), src_ip, dst_ip))

            conn.commit()
            conn.close()

            print(f"{protocol} | {src_ip} → {dst_ip} | Size={size}")

    except Exception as e:
        print("Error:", e)

sniff(prn=process_packet, store=False)