#!/usr/bin/env python3
"""
Solver for hiddencipher2 (picoCTF)

The program:
1. Seeds RNG with current time
2. Generates a math question (a op b) where op is +, -, or *
3. If you answer correctly, it encodes the flag by multiplying
   each character's ASCII value by the math answer, then prints them
4. To decode: divide each encoded value by the math answer

Run with: python3 solve.py
"""

import socket
import re

HOST = 'crystal-peak.picoctf.net'
PORT = 58073

def solve():
    s = socket.socket()
    s.connect((HOST, PORT))
    s.settimeout(5)

    # Receive the question
    data = b''
    try:
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            data += chunk
    except:
        pass

    text = data.decode()
    print("[*] Received:", text)

    # Parse: "What is A op B? "
    m = re.search(r'What is (\d+) ([+\-*]) (\d+)\?', text)
    if not m:
        print("[-] Could not parse question!")
        return

    a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
    print(f"[*] Question: {a} {op} {b}")

    if op == '+':
        answer = a + b
    elif op == '-':
        answer = a - b
    elif op == '*':
        answer = a * b

    print(f"[*] Answer: {answer}")

    # Send answer
    s.sendall(f"{answer}\n".encode())

    # Receive encoded flag
    data2 = b''
    try:
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            data2 += chunk
    except:
        pass

    text2 = data2.decode()
    print("[*] Response:", text2)

    # Parse encoded values
    m2 = re.search(r'Encoded flag values:\s*([\d,\s]+)', text2)
    if not m2:
        print("[-] Could not find encoded values!")
        return

    encoded = [int(x.strip()) for x in m2.group(1).split(',')]
    print(f"[*] Encoded: {encoded}")

    # Decode: each value = ord(char) * answer
    flag = ''.join(chr(v // answer) for v in encoded)
    print(f"[+] FLAG: {flag}")

    s.close()

if __name__ == '__main__':
    solve()
