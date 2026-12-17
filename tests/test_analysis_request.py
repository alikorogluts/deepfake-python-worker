import unittest
from dataclasses import FrozenInstanceError

from src.domain.entities.analysis_request import AnalysisRequest


class RequestContract(unittest.TestCase):
    def test_supported_identifiers(self):
        for key in ("id", "record_id"):
            with self.subTest(key=key):
                data = {key: 42, "image_url": "https://example.org/file.jpg"}
                self.assertEqual(AnalysisRequest.from_dict(data), AnalysisRequest("42", data["image_url"]))

    def test_missing_fields(self):
        for payload in ({}, {"id": "x"}, {"image_url": "example"}, {"id": "x", "image_url": ""}):
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                AnalysisRequest.from_dict(payload)

    def test_request_is_immutable(self):
        request = AnalysisRequest("42", "https://example.org/image")
        with self.assertRaises(FrozenInstanceError):
            request.record_id = "43"
