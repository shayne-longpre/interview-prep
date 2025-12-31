#!/usr/bin/env python
"""Download MNIST to data/mnist."""

from core.data.mnist import mnist_loaders


if __name__ == "__main__":
    mnist_loaders("data/mnist", batch_size=1)
    print("MNIST downloaded to data/mnist")
