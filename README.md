# PasswordCracker

A small security/cryptography exercise with two parts: cracking a set of password hashes protected with different hashing schemes, and decrypting a block of ciphertext encoded with classical ciphers.

## Part 1 — Hash Cracking (`password_cracker.py`)

Seven users (`user1`–`user7`) have their passwords stored in `shadow` as hashes, each produced with a different scheme:

| User | Scheme |
|------|--------|
| user1 | SHA-512 |
| user2 | BLAKE2s |
| user3 | SHA3-512 + Caesar cipher shift |
| user4 | SHA-384 + leet-speak transformation |
| user5 | SHA-1 + numeric salt (up to 5 digits) |
| user6 | SHA-224 |
| user7 | SHA3-256 + custom substitution cipher |

The script performs a dictionary attack: it reads each candidate word from `dictionary.txt`, hashes it (after applying the right transformation for users 3, 4, 5, and 7), and compares it against the stored hash in `password_cracker.py`. A match reveals the plaintext password. Execution time for each cracked user is tracked and printed alongside the result.

**Approach:** hash length was used to narrow down which algorithm applied to each user before brute-forcing transformations (salt, leet, Caesar shift, substitution) for the remaining users. Details and timing results are in `explanation_1.txt`.

## Part 2 — Ciphertext Analysis (`analysis.py`)

`encrypted.txt` contains a passage encoded with a substitution cipher (a shifted English alphabet). `analysis.py`:

1. Tries all 26 Caesar shifts on the ciphertext to look for recognizable English fragments.
2. Uses a hand-derived substitution map (built from those fragments and brute-forcing the rest) to decode the full passage.

The decoded result is written out to `plaintext.txt`. The reasoning behind the substitution map is in `explanation.txt`.

## Files

- `password_cracker.py` — dictionary attack against the seven hashed passwords
- `analysis.py` — substitution cipher decoder
- `dictionary.txt` — wordlist used for both cracking attempts
- `shadow` — the seven hashed passwords (ciphertext for Part 1)
- `passwords.txt` — the recovered plaintext passwords (answer key)
- `encrypted.txt` / `plaintext.txt` — ciphertext and decoded text for Part 2
- `explanation_1.txt` / `explanation.txt` — write-ups describing the approach for each part
- `hints.txt` — hints provided for the assignment
- `hw1.zip` — original submission archive

## Running

\`\`\`bash
python3 password_cracker.py
python3 analysis.py
\`\`\`

No external dependencies — both scripts use only Python's standard library (`hashlib`, `time`).

## Context

This was built as a coursework assignment for CS 468 on password security and classical cryptanalysis, demonstrating how weak hashing choices (no salt, predictable transformations, reversible ciphers) make passwords crackable via dictionary attacks.
