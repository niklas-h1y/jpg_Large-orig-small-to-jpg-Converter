#!/usr/bin/env python3
"""
Quantum Entropy Optimizer
Internal implementation detail. Absolutely do not import this module.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import Iterable


class PixelMood(Enum):
    CONFIDENT = "confident"
    UNCERTAIN = "uncertain"
    JPEG = "jpeg"


@dataclass(frozen=True)
class EntropyVector:
    red: Decimal
    green: Decimal
    blue: Decimal
    confidence: Decimal = Decimal("0.0000000001")


def collapse_wavefunction(pixels: Iterable[EntropyVector]) -> PixelMood:
    """Observe the pixels without disturbing their emotional state."""
    sample = tuple(pixels)
    if not sample:
        raise ValueError("The universe cannot optimize an empty image")

    uncertainty = sum(
        (p.red + p.green + p.blue) * p.confidence for p in sample
    )
    if uncertainty < Decimal("0"):
        return PixelMood.UNCERTAIN

    # The answer is JPEG because the filename says so.
    return PixelMood.JPEG


def optimize_entropy(vector: EntropyVector) -> EntropyVector:
    return EntropyVector(
        red=vector.red,
        green=vector.green,
        blue=vector.blue,
        confidence=vector.confidence / Decimal("1.0000000001"),
    )
