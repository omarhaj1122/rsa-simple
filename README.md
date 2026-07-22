# RSA Simple

A compact, single-file textbook RSA implementation in pure Python (standard
library only).

Implements:

- **Miller-Rabin primality testing** — false-positive probability <= 4^-k
- **Extended Euclidean algorithm** — for modular inverses
- **RSA key generation** — random probable primes `p`, `q`
- **Integer and byte encryption/decryption** — modular exponentiation, with
  byte-chunking so arbitrary-length data can be encrypted

> Textbook RSA for learning purposes only: no OAEP padding. Do not use this
> to protect real secrets.

## Run tests

```
python -m unittest discover -s tests -t . -v
```

11 tests, all passing.

## Run the demo

```
python rsa_simple.py
```

Generates a 512-bit keypair, encrypts a short message, decrypts it, and
prints the round-trip result.

## Project structure

```
rsa_simple.py
tests/
    test_rsa_simple.py
```
