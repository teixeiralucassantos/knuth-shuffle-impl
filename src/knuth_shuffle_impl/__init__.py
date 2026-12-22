"""Uniform random shuffling via the Fisher-Yates/Knuth algorithm, built from scratch."""

from .shuffle import knuth_shuffle, naive_shuffle, shuffled

__version__ = "0.1.0"

__all__ = ["knuth_shuffle", "shuffled", "naive_shuffle"]
