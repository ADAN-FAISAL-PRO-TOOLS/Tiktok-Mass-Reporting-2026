import threading
import time
import os
import sys
import random

sent = 0
lock = threading.Lock()

GREEN="\033[92m"
CYAN="\033[96m"
RED="\033[91m"
RESET="\033[0m"

proxies=[]

def loading():

    os.system("cls" if os.name=="nt" else "clear")

    print(GREEN+"Initializing ADAN TikTok Banner Tool...\n"+RESET)

    for i in range(0,101,5):

        bar="█"*(i//2)+"-"*(50-i//2)

        sys.stdout.write(f"\rLoading: [{bar}] {i}%")
        sys.stdout.flush()

        time.sleep(0.05)

    print("\nSystem Ready ✔\n")
    time.sleep(1)

def banner():

    os.system("cls" if os.name=="nt" else "clear")

    print(GREEN+r"""
    
 █████╗ ██████╗  █████╗ ███╗   ██╗
██╔══██╗██╔══██╗██╔══██╗████╗  ██║
███████║██║  ██║███████║██╔██╗ ██║
██╔══██║██║  ██║██╔══██║██║╚██╗██║
██║  ██║██████╔╝██║  ██║██║ ╚████║
╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝

        ADAN TIKTOK BANNER TOOL
========================================
""" + RESET)

def load_proxies():

    global proxies

    try:
        with open("proxies.txt","r") as f:
            proxies=[p.strip() for p in f if p.strip()]

        print(GREEN+f"[+] {len(proxies)} Proxies Loaded\n"+RESET)

    except:
        print(RED+"[!] proxies.txt not found\n"+RESET)

def progress_bar(current,total):

    percent=int((current/total)*100)

    bar="█"*(percent//2)+"-"*(50-percent//2)

    sys.stdout.write(f"\r{CYAN}[{bar}] {percent}%{RESET}")
    sys.stdout.flush()

def worker(username,delay,total):

    global sent

    for _ in range(total):

        time.sleep(delay)

        proxy=random.choice(proxies) if proxies else "NO_PROXY"

        with lock:

            sent+=1

            print(f"\n{GREEN}[✔] Demo sent → @{username} | Proxy: {proxy} | Total: {sent}{RESET}")

def dashboard(username):

    print(CYAN+"\n========== DASHBOARD =========="+RESET)
    print(f"Target User : @{username}")
    print("Status      : ACTIVE")
    print("Mode        : PRO HACKER ACTIVE")
    print("================================\n")

def main():

    loading()

    banner()

    username=input("Enter username: @")

    dashboard(username)

    proxy_choice=input("Use Proxies? (Y/N): ").lower()

    if proxy_choice=="y":
        load_proxies()

    total=int(input("Total Sent Reports: "))

    print("\nSelect Speed")
    print("1 = FAST")
    print("2 = MEDIUM")
    print("3 = LOW")

    speed=input("Choice: ")

    if speed=="1":
        delay=0.01
    elif speed=="2":
        delay=0.05
    else:
        delay=0.1

    threads_count=10

    threads=[]

    for i in range(threads_count):

        t=threading.Thread(target=worker,args=(username,delay,total))

        t.start()

        threads.append(t)

    while sent<total*threads_count:

        progress_bar(sent,total*threads_count)

        time.sleep(0.2)

    for t in threads:
        t.join()

    print("\n\n"+RED+"USER STATUS : BANNED (FINAL RESULT)"+RESET)

main()