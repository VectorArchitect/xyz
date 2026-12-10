import unittest

from crc_input import append_crc, verify_packet


class TestModbusCRCByteOrder(unittest.TestCase):
    def test_append_crc_uses_low_byte_first(self):
        request = bytes.fromhex("A1 03 00 0F 00 0F")
        expected = bytes.fromhex("A1 03 00 0F 00 0F 2D 6D")
        self.assertEqual(append_crc(request), expected)

    def test_verify_accepts_valid_modbus_packet(self):
        packet = bytes.fromhex("A1 03 00 0F 00 0F 2D 6D")
        self.assertEqual(verify_packet(packet), (0x6D, 0x2D, True))

    def test_verify_rejects_corrupted_crc(self):
        packet = bytes.fromhex("A1 03 00 0F 00 0F 2D 6C")
        self.assertEqual(verify_packet(packet), (0x6D, 0x2D, False))

    def test_verify_rejects_packets_shorter_than_data_plus_crc(self):
        for packet in (b"", b"\x01", b"\x01\x02"):
            with self.subTest(packet=packet):
                with self.assertRaises(ValueError):
                    verify_packet(packet)

    def test_append_rejects_empty_payload(self):
        with self.assertRaises(ValueError):
            append_crc(b"")


if __name__ == "__main__":
    unittest.main()
