"""
Text Encryption Tool
A beginner-friendly Python application for encrypting and decrypting text
using the Caesar Cipher method with a user-provided key (shift value).
"""

import os
import datetime

# ──────────────────────────────────────────────
# File paths
# ──────────────────────────────────────────────
ENCRYPTED_FILE = "encrypted_data.txt"
LOG_FILE = "activity_log.txt"


# ──────────────────────────────────────────────
# Encryption / Decryption (Caesar Cipher)
# ──────────────────────────────────────────────

def caesar_encrypt(text: str, shift: int) -> str:
    """Encrypt text using Caesar Cipher with the given shift key."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(encrypted_char)
        else:
            result.append(char)   # keep spaces, digits, punctuation as-is
    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """Decrypt text encrypted with Caesar Cipher using the given shift key."""
    return caesar_encrypt(text, -shift)   # decryption = reverse shift


# ──────────────────────────────────────────────
# File helpers
# ──────────────────────────────────────────────

def save_encrypted_message(encrypted_text: str, shift: int) -> None:
    """Append an encrypted message with timestamp and key to the data file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f"[ENCRYPTED] | {timestamp} | Key: {shift} | Message: {encrypted_text}\n"
    with open(ENCRYPTED_FILE, "a", encoding="utf-8") as f:
        f.write(entry)


def view_saved_messages() -> None:
    """Display all saved encrypted messages from the data file."""
    if not os.path.exists(ENCRYPTED_FILE):
        print("\n  No saved messages found.")
        return

    with open(ENCRYPTED_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if not lines:
        print("\n  The file is empty. No messages saved yet.")
        return

    print("\n  ── Saved Encrypted Messages ──")
    for i, line in enumerate(lines, 1):
        print(f"  {i}. {line.strip()}")


# ──────────────────────────────────────────────
# Activity Log
# ──────────────────────────────────────────────

def log_activity(action: str, detail: str = "") -> None:
    """Write an activity entry with timestamp to the log file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {action}"
    if detail:
        entry += f" | {detail}"
    entry += "\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)


# ──────────────────────────────────────────────
# Input helpers
# ──────────────────────────────────────────────

def get_shift_key() -> int:
    """Prompt the user for a valid integer shift key (1–25)."""
    while True:
        try:
            shift = int(input("  Enter shift key (1-25): ").strip())
            if 1 <= shift <= 25:
                return shift
            print("  ⚠  Please enter a number between 1 and 25.")
        except ValueError:
            print("  ⚠  Invalid input. Please enter a whole number.")


# ──────────────────────────────────────────────
# Menu actions
# ──────────────────────────────────────────────

def menu_encrypt() -> None:
    """Handle the Encrypt Text feature (F1 + F3)."""
    print("\n  ── Encrypt Text ──")
    message = input("  Enter the message to encrypt: ").strip()
    if not message:
        print("  ⚠  No message entered.")
        return

    shift = get_shift_key()
    encrypted = caesar_encrypt(message, shift)

    print(f"\n  Original  : {message}")
    print(f"  Encrypted : {encrypted}")
    print(f"  Key used  : {shift}")

    save_encrypted_message(encrypted, shift)
    print(f"\n  [SAVED] Message saved to '{ENCRYPTED_FILE}'.")
    log_activity("ENCRYPT", f"Key={shift}")


def menu_decrypt() -> None:
    """Handle the Decrypt Text feature (F2)."""
    print("\n  ── Decrypt Text ──")
    encrypted = input("  Enter the encrypted text: ").strip()
    if not encrypted:
        print("  ⚠  No text entered.")
        return

    shift = get_shift_key()
    decrypted = caesar_decrypt(encrypted, shift)

    print(f"\n  Encrypted : {encrypted}")
    print(f"  Decrypted : {decrypted}")
    print(f"  Key used  : {shift}")
    log_activity("DECRYPT", f"Key={shift}")


def menu_view_messages() -> None:
    """Handle the View Saved Messages feature (F4)."""
    view_saved_messages()
    log_activity("VIEW MESSAGES")


def menu_view_log() -> None:
    """Handle the View Activity Log feature (F7)."""
    if not os.path.exists(LOG_FILE):
        print("\n  No activity log found.")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if not lines:
        print("\n  Activity log is empty.")
        return

    print("\n  ── Activity Log ──")
    for line in lines:
        print(f"  {line.strip()}")


# ──────────────────────────────────────────────
# Main menu
# ──────────────────────────────────────────────

MENU = """
╔══════════════════════════════════════╗
║        TEXT ENCRYPTION TOOL         ║
╠══════════════════════════════════════╣
║  1. Encrypt a message                ║
║  2. Decrypt a message                ║
║  3. View saved encrypted messages    ║
║  4. View activity log                ║
║  5. Exit                             ║
╚══════════════════════════════════════╝
"""

ACTIONS = {
    "1": menu_encrypt,
    "2": menu_decrypt,
    "3": menu_view_messages,
    "4": menu_view_log,
}


def main() -> None:
    print("\n  Welcome to the Text Encryption Tool!")
    print("  Uses Caesar Cipher — great for learning cryptography basics.\n")

    while True:
        print(MENU)
        choice = input("  Choose an option (1-5): ").strip()

        if choice == "5":
            print("\n  Goodbye! Stay curious about cybersecurity.\n")
            log_activity("EXIT")
            break
        elif choice in ACTIONS:
            ACTIONS[choice]()
        else:
            print("  ⚠  Invalid choice. Please enter a number from 1 to 5.")

        input("\n  Press Enter to return to the menu...")


if __name__ == "__main__":
    main()
