# Text Encryption Tool

A beginner-friendly Python application for encrypting and decrypting text messages using the **Caesar Cipher** method.

---

## What it does

- **Encrypt** any text message with a shift key (1–25)
- **Decrypt** encrypted text back to the original message using the same key
- **Save** every encrypted message automatically to a file
- **View** all stored encrypted messages
- **Log** all activity with timestamps

---

## Project Structure

```
text-encryption-tool/
│
├── main.py                ← all application code
├── encrypted_data.txt     ← stores encrypted messages (auto-created)
├── activity_log.txt       ← stores activity log (auto-created)
└── README.md              ← this file
```

---

## How to Run

```bash
cd text-encryption-tool
python main.py
```

No installation required. Works on Windows, Mac, and Linux with Python 3.x.

---

## How It Works — Caesar Cipher

The Caesar Cipher shifts each letter in the message by a fixed number (the **key**).

| Original | Key | Encrypted |
|----------|-----|-----------|
| Hello    | 3   | Khoor     |
| World    | 3   | Zruog     |

- **Encryption**: shift letters forward by the key value
- **Decryption**: shift letters backward by the same key value
- Non-letter characters (spaces, digits, punctuation) are not changed

> ⚠️ Both encryption and decryption require the **same key**. Using the wrong key will not reveal the original text.

---

## How Data is Stored

Each encrypted message is appended to `encrypted_data.txt` in this format:

```
[ENCRYPTED] | 2026-06-22 10:30 | Key: 3 | Message: Khoor Zruog
```

Original messages are **never** stored in plain text.

---

## Menu Options

```
1. Encrypt a message
2. Decrypt a message
3. View saved encrypted messages
4. View activity log
5. Exit
```

---

## Requirements

- Python 3.x
- No external libraries needed

---

## Learning Goals

- Understand how encryption protects information
- Practice key-based cryptography
- Learn the Caesar Cipher algorithm
- See how cybersecurity systems use cryptography to secure data
