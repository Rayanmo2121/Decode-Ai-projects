# Decode-Ai-projects
 # 🤖 Rule-Based AI Chatbot

## 📌 Overview
This project is a foundational **Rule-Based AI Chatbot** developed as part of the DecodeLabs Industrial Training[cite: 2]. It focuses on Control Flow, Decision-Making Logic, and building a deterministic "White Box" architecture where the interpreter can always provide straightforward explanations[cite: 2].

## ⚙️ Architecture & IPO Model
The system is built on a strict Input-Process-Output (IPO) framework[cite: 2]:
* **Input & Sanitization:** Captures raw user input in an infinite `while` loop (until a kill command is received) and normalizes the text by handling case and whitespace[cite: 2].
* **Process (The Logic Skeleton):** Avoids the unstable and slow linear complexity $O(n)$ of the `If-Elif` ladder anti-pattern[cite: 2]. Instead, it utilizes a Dictionary (Hash Map) for instant $O(1)$ intent matching and direct access[cite: 2].
* **Output:** Delivers instant, deterministic responses through an atomic `.get()` operation that handles both exact lookup and fallback generation simultaneously[cite: 2].

## 🛠️ Technologies & Core Concepts
* **Language:** Python
* **Concepts:** Control Flow, Data Structures (Hash Maps/Dictionaries), Algorithmic Efficiency, Input Sanitization[cite: 2].
