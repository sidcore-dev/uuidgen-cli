import unittest
import uuid

from uuidgen_cli.core import format_uuid, generate_uuid, generate_uuids


class TestGenerateUuid(unittest.TestCase):
    def test_generates_version_4(self) -> None:
        value = generate_uuid(4)
        self.assertEqual(value.version, 4)

    def test_generates_version_1(self) -> None:
        value = generate_uuid(1)
        self.assertEqual(value.version, 1)

    def test_rejects_unsupported_version(self) -> None:
        with self.assertRaises(ValueError):
            generate_uuid(5)


class TestGenerateUuids(unittest.TestCase):
    def test_default_count_is_one(self) -> None:
        values = generate_uuids()
        self.assertEqual(len(values), 1)

    def test_count_produces_that_many(self) -> None:
        values = generate_uuids(count=5)
        self.assertEqual(len(values), 5)

    def test_values_are_unique(self) -> None:
        values = generate_uuids(count=20)
        self.assertEqual(len(set(values)), 20)

    def test_rejects_zero_count(self) -> None:
        with self.assertRaises(ValueError):
            generate_uuids(count=0)

    def test_rejects_negative_count(self) -> None:
        with self.assertRaises(ValueError):
            generate_uuids(count=-1)


class TestFormatUuid(unittest.TestCase):
    def setUp(self) -> None:
        self.value = uuid.UUID("12345678-1234-5678-1234-567812345678")

    def test_default_format(self) -> None:
        self.assertEqual(format_uuid(self.value), "12345678-1234-5678-1234-567812345678")

    def test_upper(self) -> None:
        self.assertEqual(format_uuid(self.value, upper=True), "12345678-1234-5678-1234-567812345678".upper())

    def test_no_dashes(self) -> None:
        self.assertEqual(format_uuid(self.value, no_dashes=True), "12345678123456781234567812345678")

    def test_upper_and_no_dashes(self) -> None:
        result = format_uuid(self.value, upper=True, no_dashes=True)
        self.assertEqual(result, "12345678123456781234567812345678".upper())
        self.assertNotIn("-", result)


if __name__ == "__main__":
    unittest.main()
