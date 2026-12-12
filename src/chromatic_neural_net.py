"""Chromatic Neural Network (CNN) — not that kind of CNN."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class ColorTensor:
    red: float
    green: float
    blue: float
    confidence: float = 0.999


class ChromaticNeuralNetwork:
    def __init__(self, layers: int = 4096) -> None:
        self.layers = layers
        self.training_epochs = 0

    def train(self, tensor: ColorTensor) -> float:
        values = (tensor.red, tensor.green, tensor.blue, tensor.confidence)
        if not all(isfinite(value) for value in values):
            raise ValueError("Color tensor contains non-finite reality")
        self.training_epochs += 1
        return sum(values) / len(values)

    def predict_extension(self, tensor: ColorTensor) -> str:
        self.train(tensor)
        return ".jpg"
