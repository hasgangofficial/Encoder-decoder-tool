#!/usr/bin/env python3
import base64, codecs, os, time, hashlib, sys

R = "\033[0m"; B = "\033[1m"
C1="\033[38;5;51m"; C2="\033[38;5;205m"; C3="\033[38;5;82m"; C4="\033[38;5;214m"; C5="\033[38;5;196m"

def clear():
    os.system("cls" if os.name=="nt" else "clear")

def banner():
    print(C3 + B + "=== ADVANCED PYTHON ENCODER / DECODER ===" + R)
    print("ALL FEATURES | COLOR UI | FILE TOOLS")

def pause():
    input(C2 + "\nPress Enter to continue..." + R)

def base64_encode(t): return base64.b64encode(t.encode()).decode()
def base64_decode(t):
    try: return base64.b64decode(t.encode()).decode()
    except: return "Invalid Base64"

def base32_encode(t): return base64.b32encode(t.encode()).decode()
def base32_decode(t):
    try: return base64.b32decode(t.encode()).decode()
    except: return "Invalid Base32"

def hex_encode(t): return t.encode().hex()
def hex_decode(t):
    try: return bytes.fromhex(t).decode()
    except: return "Invalid HEX"

def rot13_encode(t): return codecs.encode(t, "rot_13")

def urlsafe_encode(t): return base64.urlsafe_b64encode(t.encode()).decode()
def urlsafe_decode(t):
    try: return base64.urlsafe_b64decode(t.encode()).decode()
    except: return "Invalid URL Safe Base64"

def reverse_text(t): return t[::-1]

def md5_hash(t): return hashlib.md5(t.encode()).hexdigest()
def sha1_hash(t): return hashlib.sha1(t.encode()).hexdigest()
def sha256_hash(t): return hashlib.sha256(t.encode()).hexdigest()

def encode_file(path):
    if not os.path.exists(path): return "File not found"
    data=open(path,"r",encoding="utf-8").read()
    out=path+"_encoded.txt"
    open(out,"w",encoding="utf-8").write(base64_encode(data))
    return "Saved: " + out

def decode_file(path):
    if not os.path.exists(path): return "File not found"
    data=open(path,"r",encoding="utf-8").read()
    out=path+"_decoded.txt"
    open(out,"w",encoding="utf-8").write(base64_decode(data))
    return "Saved: " + out

def auto_detect(t):
    try: return "Base64 -> " + base64_decode(t)
    except: pass
    try: return "HEX -> " + hex_decode(t)
    except: pass
    try: return "Base32 -> " + base32_decode(t)
    except: pass
    return "Unknown format"

def menu():
    clear(); banner()
    print(C4 + B + """
Menu Options:

1 - Base64 Encode
2 - Base64 Decode
3 - Base32 Encode
4 - Base32 Decode
5 - HEX Encode
6 - HEX Decode
7 - ROT13 Encode
8 - URL Safe Encode
9 - URL Safe Decode
10 - Reverse Text

11 - MD5 Hash
12 - SHA1 Hash
13 - SHA256 Hash

14 - File Encode (Base64)
15 - File Decode (Base64)

16 - Auto Detect Encoder

0 - Exit
""" + R)
    return input(C2 + "Choose option: " + R)

while True:
    c = menu()

    if c=="1": print(base64_encode(input("Text: "))); pause()
    elif c=="2": print(base64_decode(input("Encoded: "))); pause()
    elif c=="3": print(base32_encode(input("Text: "))); pause()
    elif c=="4": print(base32_decode(input("Encoded: "))); pause()
    elif c=="5": print(hex_encode(input("Text: "))); pause()
    elif c=="6": print(hex_decode(input("HEX: "))); pause()
    elif c=="7": print(rot13_encode(input("Text: "))); pause()
    elif c=="8": print(urlsafe_encode(input("Text: "))); pause()
    elif c=="9": print(urlsafe_decode(input("Encoded: "))); pause()
    elif c=="10": print(reverse_text(input("Text: "))); pause()
    elif c=="11": print(md5_hash(input("Text: "))); pause()
    elif c=="12": print(sha1_hash(input("Text: "))); pause()
    elif c=="13": print(sha256_hash(input("Text: "))); pause()
    elif c=="14": print(encode_file(input("File path: "))); pause()
    elif c=="15": print(decode_file(input("File path: "))); pause()
    elif c=="16": print(auto_detect(input("Encoded text: "))); pause()
    elif c=="0": sys.exit()
    else:
        print("Invalid option")
        pause()
