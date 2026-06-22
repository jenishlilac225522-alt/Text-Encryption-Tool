# Requirements Document

## Introduction

The Text Encryption Tool is a beginner-friendly, pure-Python terminal application that allows users to encrypt and decrypt text messages using the Caesar Cipher algorithm. The tool is designed to help students, general users, and beginner cybersecurity learners understand how encryption protects information. All functionality operates offline using only Python's standard library and plain text files for storage. No internet access, external libraries, or databases are required.

---

## Glossary

- **Tool**: The Text Encryption Tool application (`main.py`), the subject of all requirements.
- **Caesar_Cipher**: A substitution cipher that shifts each alphabetic character in a message by a fixed number of positions in the alphabet; non-alphabetic characters (digits, spaces, punctuation) are left unchanged.
- **Shift_Key**: An integer in the range 1–25 (inclusive) provided by the user that controls the direction and magnitude of the Caesar Cipher shift.
- **Plaintext**: The original, human-readable message provided by the user before encryption.
- **Ciphertext**: The encrypted form of a message produced by applying the Caesar Cipher with a given Shift_Key.
- **Encrypted_Data_File**: The plain text file `encrypted_data.txt` located in the same directory as `main.py`, used to persist all encrypted message entries.
- **Activity_Log_File**: The plain text file `activity_log.txt` located in the same directory as `main.py`, used to record timestamped activity entries.
- **Entry**: A single line written to the Encrypted_Data_File with the format: `[ENCRYPTED] | YYYY-MM-DD HH:MM | Key: <shift> | Message: <ciphertext>`.
- **Log_Record**: A single line written to the Activity_Log_File with the format: `[YYYY-MM-DD HH:MM:SS] <ACTION> | <detail>`.
- **Menu**: The numbered, text-based terminal interface presented to the user at the start of each interaction loop.
- **Session**: A single continuous execution of the Tool from launch to exit.

---

## Requirements

### Requirement 1: Caesar Cipher Encryption

**User Story:** As a user, I want to encrypt a plaintext message using a Shift_Key I provide, so that the message becomes unreadable to anyone who does not know the key.

#### Acceptance Criteria

1. WHEN the user selects the encrypt option and provides a non-empty Plaintext (not consisting solely of whitespace) and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL produce the Ciphertext by shifting each alphabetic character forward in the alphabet by the Shift_Key value modulo 26.
2. WHEN the user selects the encrypt option and provides a non-empty Plaintext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL preserve the case (uppercase or lowercase) of each alphabetic character in the Ciphertext.
3. WHEN the user selects the encrypt option and provides a non-empty Plaintext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL leave all non-alphabetic characters (digits, spaces, punctuation) unchanged in the Ciphertext.
4. WHEN the user selects the encrypt option and provides a non-empty Plaintext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL display the original Plaintext, the resulting Ciphertext, and the Shift_Key used on screen.
5. WHEN the user is prompted for a Shift_Key during encryption and provides a non-integer value or an integer outside the range 1–25, THE Tool SHALL display a warning message indicating the valid range (1–25) or that a whole number is required, and re-prompt for a valid Shift_Key without returning to the Menu.
6. IF the user enters an empty or whitespace-only message during the encrypt flow, THEN THE Tool SHALL display a warning message indicating that no text was entered, and return to the Menu without performing encryption.
7. THE Tool SHALL produce, for any Plaintext and any Shift_Key in the range 1–25, a Ciphertext such that applying the decrypt operation with the same Shift_Key to that Ciphertext yields the original Plaintext unchanged (round-trip property).

---

### Requirement 2: Caesar Cipher Decryption

**User Story:** As a user, I want to decrypt a Ciphertext message using the same Shift_Key that was used to encrypt it, so that I can recover the original Plaintext.

#### Acceptance Criteria

1. WHEN the user selects the decrypt option and provides a non-empty Ciphertext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL produce output by shifting each alphabetic character backward in the alphabet by the Shift_Key value modulo 26.
2. WHEN the user selects the decrypt option and provides a non-empty Ciphertext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL preserve the case of each alphabetic character in the output.
3. WHEN the user selects the decrypt option and provides a non-empty Ciphertext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL leave all non-alphabetic characters unchanged in the output.
4. WHEN the user selects the decrypt option and provides a non-empty Ciphertext and a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL display the Ciphertext, the decrypted output, and the Shift_Key used on screen.
5. WHEN the user provides any Shift_Key value (1–25), THE Tool SHALL display the decrypted output computed using that exact key, regardless of whether the key matches the one used during encryption.
6. IF the user enters an empty or whitespace-only ciphertext during the decrypt flow, THEN THE Tool SHALL display a warning message indicating that no text was entered, and return to the Menu without performing decryption.
7. WHEN the user is prompted for a Shift_Key during decryption and provides a non-integer value or an integer outside the range 1–25, THE Tool SHALL display a warning message indicating the valid range (1–25) or that a whole number is required, and re-prompt for a valid Shift_Key without returning to the Menu.

---

### Requirement 3: Shift Key Validation

**User Story:** As a user, I want to be guided when I enter an invalid shift key, so that I do not accidentally use a key outside the supported range.

#### Acceptance Criteria

1. WHEN the user is prompted for a Shift_Key and provides an integer outside the range 1–25 (inclusive), THE Tool SHALL display a warning message that states the valid range is 1–25, and re-prompt the user for a Shift_Key without returning to the main Menu or exiting the current encrypt or decrypt operation.
2. WHEN the user is prompted for a Shift_Key and provides a non-integer value, THE Tool SHALL display a warning message that states a whole number is required, and re-prompt the user for a Shift_Key without returning to the main Menu or exiting the current encrypt or decrypt operation.
3. WHILE the user has not provided a valid Shift_Key (integer in the range 1–25 inclusive), THE Tool SHALL continue prompting until a valid value is entered, at which point the Tool SHALL proceed with the current encrypt or decrypt operation using that value.

---

### Requirement 4: Save Encrypted Messages

**User Story:** As a user, I want every encrypted message to be automatically saved to a file, so that I can retrieve ciphertext messages later without manually recording them.

#### Acceptance Criteria

1. WHEN the Tool successfully encrypts a message, THE Tool SHALL append one Entry to the Encrypted_Data_File in the format `[ENCRYPTED] | YYYY-MM-DD HH:MM | Key: <shift> | Message: <ciphertext>`.
2. IF the Encrypted_Data_File does not exist at the time of saving, THEN THE Tool SHALL create the file before writing the Entry.
3. THE Tool SHALL NOT overwrite or delete any previously written Entry in the Encrypted_Data_File during a single execution of the Tool.
4. THE Tool SHALL NOT store the original Plaintext in the Encrypted_Data_File or any other file.
5. THE Tool SHALL use UTF-8 encoding when reading from and writing to the Encrypted_Data_File.
6. IF the Encrypted_Data_File cannot be written to (e.g., due to a permissions error), THEN THE Tool SHALL display an error message and continue operating without terminating the session.

---

### Requirement 5: View Saved Encrypted Messages

**User Story:** As a user, I want to view all previously saved encrypted messages, so that I can see my encryption history without needing an external program.

#### Acceptance Criteria

1. WHEN the user selects the view saved messages option and the Encrypted_Data_File exists and contains at least one Entry, THE Tool SHALL display all Entries from the Encrypted_Data_File, numbered sequentially starting from 1.
2. WHEN the user selects the view saved messages option and the Encrypted_Data_File does not exist, THE Tool SHALL display an informational message indicating no saved messages are found.
3. WHEN the user selects the view saved messages option and the Encrypted_Data_File exists but contains zero lines, THE Tool SHALL display an informational message indicating the file is empty.
4. WHILE viewing saved messages, THE Tool SHALL display each Entry in full, including all fields of the stored format (`[ENCRYPTED] | YYYY-MM-DD HH:MM | Key: <shift> | Message: <ciphertext>`), without performing any decryption.
5. IF the Encrypted_Data_File exists but cannot be read (e.g., due to a permissions error), THEN THE Tool SHALL display an error message indicating the file could not be read, and return to the Menu without terminating the session.

---

### Requirement 6: Activity Log

**User Story:** As a user, I want the Tool to record a timestamped log of my encryption, decryption, and navigation actions, so that I can review my activity history within the session and across sessions.

#### Acceptance Criteria

1. WHEN the Tool completes an encrypt operation, THE Tool SHALL append a Log_Record to the Activity_Log_File in the format `[YYYY-MM-DD HH:MM:SS] ENCRYPT | Key=<shift>`.
2. WHEN the Tool completes a decrypt operation, THE Tool SHALL append a Log_Record to the Activity_Log_File in the format `[YYYY-MM-DD HH:MM:SS] DECRYPT | Key=<shift>`.
3. WHEN the user selects the view saved messages option, THE Tool SHALL append a Log_Record to the Activity_Log_File in the format `[YYYY-MM-DD HH:MM:SS] VIEW MESSAGES`.
4. WHEN the user selects the exit option, THE Tool SHALL append a Log_Record to the Activity_Log_File in the format `[YYYY-MM-DD HH:MM:SS] EXIT` before closing.
5. IF the Activity_Log_File does not exist at the time of writing, THEN THE Tool SHALL create the file before writing the Log_Record.
6. THE Tool SHALL use UTF-8 encoding when reading from and writing to the Activity_Log_File.
7. WHEN the user selects the view activity log option and the Activity_Log_File exists and contains at least one Log_Record, THE Tool SHALL display all Log_Records in chronological order, oldest record first.
8. WHEN the user selects the view activity log option and the Activity_Log_File does not exist or contains zero lines, THE Tool SHALL display an informational message indicating no log entries are found.
9. IF the Activity_Log_File cannot be written to (e.g., due to a permissions error), THEN THE Tool SHALL display an error message and continue operation without terminating the session.

---

### Requirement 7: Menu-Driven Terminal Interface

**User Story:** As a beginner user, I want a numbered menu displayed at the start of each action cycle, so that I can navigate the Tool's features without memorising commands.

#### Acceptance Criteria

1. WHEN the Tool starts, THE Tool SHALL display a welcome message that includes the Tool's name and a one-line description of its purpose, followed by the Menu, before accepting user input.
2. THE Tool SHALL present the following menu options: (1) Encrypt a message, (2) Decrypt a message, (3) View saved encrypted messages, (4) View activity log, (5) Exit.
3. WHEN the user enters a choice corresponding to a valid menu option (1–5), THE Tool SHALL execute the associated feature.
4. WHEN the user enters a value that does not correspond to a valid menu option (1–5), THE Tool SHALL display a warning message indicating the input was invalid and stating the valid range (1–5), and re-display the Menu without terminating the Session.
5. WHEN a feature action for menu options 1–4 completes, THE Tool SHALL prompt the user to press Enter before re-displaying the Menu, so the user can read the output at their own pace.

---

### Requirement 8: Offline and Dependency-Free Operation

**User Story:** As a user without internet access or a configured Python environment, I want the Tool to run using only Python's standard library, so that no installation steps are required beyond Python itself.

#### Acceptance Criteria

1. THE Tool SHALL operate without any network access during any part of its execution.
2. THE Tool SHALL NOT import any module that is not part of the Python standard library.
3. THE Tool SHALL function correctly on Windows, macOS, and Linux operating systems using Python 3.6 or any later 3.x interpreter, supporting all five menu operations: encrypt, decrypt, view saved messages, view activity log, and exit.
4. THE Tool SHALL store all persistent data exclusively in plain text files located in the same directory as `main.py`, requiring no external database or storage service.
5. IF a file operation (read or write) fails due to an OS-level error, THEN THE Tool SHALL display an error message describing the failure and continue operating without terminating the session.

---

### Requirement 9: Clean Exit

**User Story:** As a user, I want the Tool to close cleanly when I choose to exit, so that no data is lost and no error messages are shown on termination.

#### Acceptance Criteria

1. WHEN the user selects the exit option from the Menu, THE Tool SHALL write the EXIT Log_Record to the Activity_Log_File before any other exit steps occur.
2. WHEN the user selects the exit option from the Menu, THE Tool SHALL display a farewell message that is visible on the terminal immediately before the process ends.
3. WHEN the user selects the exit option from the Menu, THE Tool SHALL terminate the process only after the EXIT Log_Record has been written and the farewell message has been displayed.
4. THE Tool SHALL NOT delete or modify any Entry in the Encrypted_Data_File or any Log_Record in the Activity_Log_File at any point during the exit sequence.
5. IF writing the EXIT Log_Record fails (e.g., due to a file permissions error), THE Tool SHALL still display the farewell message and terminate cleanly without raising an unhandled exception.
