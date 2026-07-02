# 🔒 Password Strength Checker - Cyber Security Project 1

## 📌 Project Overview
Welcome to **Project 1 (Defensive Logic Phase)** of my Cybersecurity Internship at **Decode Labs** (Batch: 2026). 

This project tackles fundamental data validation and entropy by implementing a robust script
that analyzes user passwords against standard enterprise security criteria. 
It evaluates risk through linear string handling and conditional logic to prevent automated authentication traffic attacks.

> **Why this matters:** According to the Verizon DBIR, **81% of hacking-related breaches** leverage weak or stolen passwords. This program acts as a "gatekeeper," ensuring validation occurs securely before data encryption.

---

## 🛠️ Key Security Features & Logic

* **The Zero-Point Policy:** Immediately rejects any password shorter than 8 characters to prevent exponential brute-force vulnerabilities.
* **Linear Execution Time ($O(n)$):** Utilizes Pythonic short-circuiting built-ins (`any()`) to ensure validation processing grows linearly, not exponentially.
* **Multi-Criteria Complexity Scan:** Cross-references strings for mandatory character types:
    * Uppercase letters `[A-Z]`
    * Numeric digits `[0-9]`
    * Special symbols/punctuation `[!@#$...]`

---

## 💻 Tech Stack & Requirements
* **Language:** Python 3.x
* **Libraries used:** `string` (Standard Library)



