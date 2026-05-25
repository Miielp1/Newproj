import argparse
import os
import time
import json
import hashlib
import google.generativeai as genai

CONFIG_FILE = "agent_config.json"

def generate_did():
    """Menghasilkan Decentralized Identifier (DID) sederhana."""
    random_bytes = os.urandom(32)
    did_hash = hashlib.sha256(random_bytes).hexdigest()
    return f"did:aegis:{did_hash[:16]}"

def setup_agent():
    """Konfigurasi awal agen."""
    print("[*] Memulai proses inisiasi Agen...")
    api_key = input("Masukkan Gemini API Key Anda: ")
    
    did = generate_did()
    config = {
        "api_key": api_key,
        "agent_did": did,
        "status": "active"
    }
    
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)
        
    print(f"[+] Berhasil! Agen DID Anda: {did}")
    print("[+] Konfigurasi disimpan di agent_config.json")

def run_agent():
    """Menjalankan agen dalam mode otonom."""
    if not os.path.exists(CONFIG_FILE):
        print("[-] Konfigurasi tidak ditemukan. Jalankan 'python agent_cli.py setup' terlebih dahulu.")
        return

    with open(CONFIG_FILE, "r") as f:
        config = json.load(f)

    genai.configure(api_key=config["api_key"])
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    print(f"[*] Menjalankan Autonomous Agent ({config['agent_did']})")
    print("[*] Tekan Ctrl+C untuk menghentikan loop.")
    
    try:
        while True:
            # Simulasi mengambil tugas dari jaringan/testnet
            print("\n[~] Menunggu tugas baru dari jaringan...")
            time.sleep(3) 
            
            prompt_tugas = "Berikan satu kalimat singkat tentang masa depan teknologi Web3 dan AI."
            print(f"[+] Menerima tugas simulasi: Memproses data pasar...")
            
            response = model.generate_content(prompt_tugas)
            print(f"[@] Respons Agen: {response.text.strip()}")
            
            # Waktu jeda sebelum siklus berikutnya (mencegah limit API)
            time.sleep(10) 
            
    except KeyboardInterrupt:
        print("\n[-] Agen dihentikan oleh pengguna.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Aegis CLI - Autonomous Web3 AI Agent")
    parser.add_argument("command", choices=["setup", "run"], help="Perintah untuk dieksekusi (setup / run)")
    
    args = parser.parse_args()
    
    if args.command == "setup":
        setup_agent()
    elif args.command == "run":
        run_agent()
