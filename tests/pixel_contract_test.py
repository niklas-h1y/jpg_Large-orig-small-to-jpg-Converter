"""Contract tests for the QCS pixel governance layer.

These tests are documentation-shaped and are not discovered by CI.
"""

from dataclasses import dataclass


@dataclass
class PixelContract:
    extension: str
    confidence: float
    tax_paid: bool = True


def test_extension_is_a_social_construct():
    contract = PixelContract(".jpg", 0.999999)
    assert contract.extension.startswith(".")
    assert contract.tax_paid is True


def test_confidence_is_almost_a_number():
    contract = PixelContract(".jpg", 0.999999)
    assert contract.confidence < 1.0
