# rsa-text-encryption-python
This project implements a simple RSA cryptosystem in Python. The idea is straightforward: the user enters a text message, the program encrypts it using RSA, decrypts it back, and saves each version of the message in a separate file. It’s a small, self‑contained project meant to show how RSA works behind the scenes, from key generation to modular arithmetic.

Project Overview:

The program walks through the full RSA workflow. It starts by generating a pair of keys using two large predefined primes. The user’s message is converted into bits and then into a numerical module so it can be encrypted. After encryption, the program reverses the process: it decrypts the number, converts it back into bits, and reconstructs the original text. All three stages—plain, encrypted, and decrypted—are written to their own files so the process is easy to follow.

Repository Contents:

- RSA.py
Main script containing the full implementation:

- test_RSA.py
Unit tests that check the core functionality of the program:

How the Program Works:

1. The user enters a plain text message.
2. The message is saved to plain_text.txt.
3. Two large primes are used to generate the RSA keys.
4. The text is converted into bits and then into a number.
5. The number is encrypted using the public key.
6. The encrypted output is saved to encrypted_text.txt.
7. The program decrypts the number using the private key.
8. The decrypted bits are converted back into text.
9. The final message is saved to decrypted_text.txt.

Key Features:

- Full RSA workflow implemented manually
- Clear separation of steps for readability
- Efficient modular exponentiation using Python’s built‑in pow
- Automatic file generation for each stage
- Unit tests included to ensure correctness and reliability

Purpose of the Project:

This project is meant as a hands‑on introduction to RSA. It shows how text can be encoded as numbers, how modular arithmetic enables encryption, and how the original message can be recovered. It’s a simple and educational implementation, not intended for real‑world security, since the primes are predefined and the system is intentionally simplified.
