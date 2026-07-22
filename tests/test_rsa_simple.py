import unittest

import rsa_simple as rsa


class TestPrimality(unittest.TestCase):
    def test_known_primes_are_identified(self):
        for p in (2, 3, 5, 97, 7919, 104729):
            self.assertTrue(rsa.is_probable_prime(p))

    def test_known_composites_are_rejected(self):
        for c in (0, 1, 4, 6, 100, 561):  # 561 is a Carmichael number
            self.assertFalse(rsa.is_probable_prime(c))

    def test_generate_prime_has_correct_bit_length(self):
        p = rsa.generate_prime(32)
        self.assertEqual(p.bit_length(), 32)
        self.assertTrue(rsa.is_probable_prime(p))


class TestModularArithmetic(unittest.TestCase):
    def test_extended_gcd_bezout_identity(self):
        a, b = 240, 46
        g, x, y = rsa.extended_gcd(a, b)
        self.assertEqual(g, 2)
        self.assertEqual(a * x + b * y, g)

    def test_mod_inverse_is_correct(self):
        a, m = 17, 3120
        inv = rsa.mod_inverse(a, m)
        self.assertEqual((a * inv) % m, 1)

    def test_mod_inverse_raises_when_not_coprime(self):
        with self.assertRaises(ValueError):
            rsa.mod_inverse(6, 9)


class TestKeypairAndEncryption(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pub, cls.priv = rsa.generate_keypair(bits=256)

    def test_d_is_inverse_of_e_mod_phi(self):
        m = 12345
        c = rsa.encrypt_int(m, self.pub)
        self.assertEqual(rsa.decrypt_int(c, self.priv), m)

    def test_encrypt_int_rejects_out_of_range_message(self):
        n = self.pub[1]
        with self.assertRaises(ValueError):
            rsa.encrypt_int(n, self.pub)

    def test_encrypt_decrypt_bytes_roundtrip(self):
        message = b"Hello, RSA from scratch!"
        cipher_ints, length = rsa.encrypt_bytes(message, self.pub)
        recovered = rsa.decrypt_bytes(cipher_ints, length, self.priv)
        self.assertEqual(recovered, message)

    def test_encrypt_decrypt_bytes_roundtrip_multi_chunk(self):
        message = b"x" * 500  # spans multiple chunks for a 256-bit key
        cipher_ints, length = rsa.encrypt_bytes(message, self.pub)
        self.assertGreater(len(cipher_ints), 1)
        recovered = rsa.decrypt_bytes(cipher_ints, length, self.priv)
        self.assertEqual(recovered, message)

    def test_ciphertext_differs_from_plaintext(self):
        m = 42
        c = rsa.encrypt_int(m, self.pub)
        self.assertNotEqual(c, m)


if __name__ == "__main__":
    unittest.main()
