# VirtualWorks Cyber Security Internship

This repository contains my solutions and implementations for the **VirtualWorks Cyber Security Internship** tasks. Each script demonstrates foundational cybersecurity concepts using Python.

---

## 📋 Task Overview

| Task # | Task Name | File Name | Status |
| :--- | :--- | :--- | :--- |
| **Task 1** | Password Strength Checker | `password_strength_checker.py` | ✅ Completed |
| **Task 2** | Port Status Checker | `port_status_checker.py` | ⏳ Pending |
| **Task 3** | Log File Analyzer | `log_file_analyzer.py` | ⏳ Pending |
| **Task 4** | Phishing Link Detector | `phishing_link_detector.py` | ⏳ Pending |
| **Task 5** | File Integrity Checker | `file_integrity_checker.py` | ⏳ Pending |

---

## 🔐 Task 1: Password Strength Checker

### Description
A command-line Python utility that evaluates the strength of a user-entered password against standard security criteria and provides actionable recommendations to improve weak passwords.

### Key Features
* **Length Validation:** Checks for minimum length (8 characters) and awards higher scores for 12+ characters.
* **Character Complexity:** Verifies the presence of uppercase letters (`A–Z`), lowercase letters (`a–z`), numbers (`0–9`), and special characters (`!@#$%^&*`, etc.).
* **Weak Pattern Detection:** Flags common predictable sequences and words (e.g., `1234`, `password`, `qwerty`, `admin`).
* **Strength Classification:** Categorizes passwords into **Weak**, **Moderate**, **Strong**, or **Very Strong** along with a numerical score (`0–6`).

### Prerequisites
* Python 3.x (uses only the built-in `re` module — no external libraries required)

### How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/VirtualWorks-CyberSecurity-Internship.git
   cd VirtualWorks-CyberSecurity-Internship
