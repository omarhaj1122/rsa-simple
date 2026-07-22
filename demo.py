"""Demo: generate a 1024-bit RSA keypair and round-trip a message."""

import time

from rsa_simple import decrypt_bytes, encrypt_bytes, generate_keypair

BITS = 1024
MESSAGE = b"RSA from scratch: Miller-Rabin + Extended Euclidean, no libraries."


def main():
    start = time.perf_counter()
    pub, priv = generate_keypair(bits=BITS)
    keygen_time = time.perf_counter() - start

    e, n = pub
    d, _ = priv

    print(f"Generated {BITS}-bit RSA keypair in {keygen_time:.4f}s")
    print(f"n bit length: {n.bit_length()}")
    print(f"e = {e}")
    print(f"d = {d}")
    print()

    print(f"Plaintext:  {MESSAGE!r}")

    cipher_ints, length = encrypt_bytes(MESSAGE, pub)
    print(f"Ciphertext: {len(cipher_ints)} block(s), first block = {cipher_ints[0]}")

    plaintext = decrypt_bytes(cipher_ints, length, priv)
    print(f"Decrypted:  {plaintext!r}")

    assert plaintext == MESSAGE, "round-trip failed!"
    print("\nRound-trip succeeded.")


if __name__ == "__main__":
    main()
