# Import library
import numpy as np
from Perceptron import Perceptron

# Inisialisasi input dan target
X = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
t = np.array([[1], [1], [1], [-1]])

# Pemanggilan model Perceptron
model = Perceptron(alpha=0.1, epoch=10)
model.fit(X, t)
