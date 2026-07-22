import unittest

from rsa_simple import (
    decrypt_bytes,
    decrypt_int,
    encrypt_bytes,
    encrypt_int,
    extended_gcd,
    generate_keypair,
    generate_prime,
    is_probable_prime,
    mod_inverse,
)


class TestExtendedEuclidean(unittest.TestCase):
    def test_extended_gcd_basic(self):
        for a, b in [(240, 46), (17, 5), (1071, 462), (7, 7)]:
            g, x, y = extended_gcd(a, b)
            self.assertEqual(g, a * x + b * y)

    def test_mod_inverse_correctness(self):
        cases = [(3, 11), (17, 3120), (65537, 3126535660)]
        for a, m in cases:
            inv = mod_inverse(a, m)
            self.assertEqual((a * inv) % m, 1)

    def test_mod_inverse_no_inverse_raises(self):
        with self.assertRaises(ValueError):
            mod_inverse(6, 9)  # gcd(6, 9) = 3, not invertible


class TestMillerRabin(unittest.TestCase):
    def test_is_probable_prime_known_primes(self):
        known_primes = [2, 3, 5, 7, 11, 97, 7919, 104729, (1 << 61) - 1]
        for p in known_primes:
            self.assertTrue(is_probable_prime(p), f"{p} should be prime")

    def test_is_probable_prime_known_composites(self):
        known_composites = [0, 1, 4, 6, 9, 100, 561, 41041, 10403]
        for c in known_composites:
            self.assertFalse(is_probable_prime(c), f"{c} should be composite")

    def test_generate_prime_returns_prime(self):
        for _ in range(5):
            p = generate_prime(64)
            self.assertTrue(is_probable_prime(p))

    def test_generate_prime_bit_length(self):
        for _ in range(5):
            p = generate_prime(128)
            self.assertEqual(p.bit_length(), 128)
            self.assertEqual(p % 2, 1)


class TestKeyGeneration(unittest.TestCase):
    def test_generate_keypair_n_matches_bit_length(self):
        (e, n), (d, _) = generate_keypair(bits=256)
        self.assertGreaterEqual(n.bit_length(), 255)
        self.assertLessEqual(n.bit_length(), 256)
        self.assertEqual(e, 65537)


class TestEncryptDecrypt(unittest.TestCase):
    def setUp(self):
        self.pub, self.priv = generate_keypair(bits=256)

    def test_encrypt_decrypt_int_roundtrip(self):
        for m in [0, 1, 42, 12345, self.pub[1] - 1]:
            c = encrypt_int(m, self.pub)
            self.assertEqual(decrypt_int(c, self.priv), m)

    def test_encrypt_decrypt_bytes_roundtrip(self):
        messages = [
            b"",
            b"hi",
            b"The quick brown fox jumps over the lazy dog.",
            b"\x00\x00leading zero bytes\x00",
        ]
        for msg in messages:
            cipher_ints, length = encrypt_bytes(msg, self.pub)
            plain = decrypt_bytes(cipher_ints, length, self.priv)
            self.assertEqual(plain, msg)

    def test_wrong_key_fails_to_decrypt_correctly(self):
        other_pub, other_priv = generate_keypair(bits=256)
        m = 12345
        c = encrypt_int(m, self.pub)
        self.assertNotEqual(decrypt_int(c, other_priv), m)


if __name__ == "__main__":
    unittest.main()
