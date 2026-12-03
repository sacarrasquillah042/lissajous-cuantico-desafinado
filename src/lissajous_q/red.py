"""Red convolucional para estimar la fase phi a partir de una imagen de detecciones."""
import torch.nn as nn


def red(bins=48):
    lado = bins // 8
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Flatten(), nn.Linear(64 * lado * lado, 128), nn.ReLU(), nn.Linear(128, 1))
