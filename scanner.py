import socket
import requests

def check_site(url):
    print("[+] Vérification du site...")
    try:
        r = requests.get(url, timeout=5)
        print(f"[+] Site en ligne - Status code: {r.status_code}")
    except:
        print("[-] Site inaccessible")

def scan_ports(host):
    print("\n[+] Scan des ports courants")
    ports = [21, 22, 80, 443, 3306]
    for port in ports:
        s = socket.socket()
        s.settimeout(1)
        try:
            s.connect((host, port))
            print(f"[OPEN] Port {port}")
        except:
            pass
        s.close()

def dir_scan(url):
    print("\n[+] Scan de dossiers")
    dirs = ["admin", "login", "uploads", "images"]
    for d in dirs:
        full_url = f"{url}/{d}"
        try:
            r = requests.get(full_url, timeout=3)
            if r.status_code == 200:
                print(f"[FOUND] {full_url}")
        except:
            pass

if __name__ == "__main__":
    target = input("URL cible (ex: http://example.com): ")
    host = target.replace("http://", "").replace("https://", "").split("/")[0]

    check_site(target)
    scan_ports(host)
    dir_scan(target)
