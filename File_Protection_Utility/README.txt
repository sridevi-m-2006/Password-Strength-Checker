VirtualWorks Cyber Security internship
Task 4: File Protection Utility
============================================================

Test files with known SHA-256 hashes, a guide to the file format and the key derivation, and
a skeleton with the command line ready.

WHAT IS INSIDE
--------------
- how_it_works.md
    The file layout (salt + Fernet token), why PBKDF2 with 600,000 iterations, handling a
    wrong password, and checking hashes on Windows, macOS and Linux.
- protect_skeleton.py
    A starting point: the encrypt / decrypt command line and a SHA-256 helper are done; key
    derivation, encryption and decryption are TODOs.
- test_files/
    A text file, an image and a CSV to encrypt and decrypt, with SHA256SUMS.txt: the hashes
    your decrypted files must match.

USEFUL LINKS
------------
- cryptography: Fernet: https://cryptography.io/en/latest/fernet/
    Includes the official example of deriving a key from a password

HOW TO USE THESE FILES
----------------------
1. pip install cryptography
2. Read how_it_works.md, then complete protect_skeleton.py.
3. Encrypt and decrypt each file in test_files/ and compare the hashes with SHA256SUMS.txt.
4. Try a wrong password: no output file may be created. Put the hash comparison in your
   README.

GOOD TO KNOW
------------
- Do not upload private files or real passwords. The test files are safe to publish.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
