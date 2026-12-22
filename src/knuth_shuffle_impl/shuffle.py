"""The Fisher-Yates/Knuth shuffle, built from scratch: produces a
uniformly random permutation of a sequence in O(n) time and O(1)
extra space, by walking backward through the sequence and swapping
each position with a uniformly random earlier-or-equal position -
every one of the n! possible orderings is equally likely."""

from __future__ import annotations

import random
from typing import List, TypeVar

__all__ = ["knuth_shuffle", "shuffled", "naive_shuffle"]

T = TypeVar("T")


def knuth_shuffle(items: List[T], rng: random.Random | None = None) -> None:
    """Shuffles `items` in place into a uniformly random
    permutation. For each position i, from the last down to the
    second, a uniformly random position j in [0, i] (inclusive) is
    chosen and items[i] and items[j] are swapped - including the
    possibility that j equals i, a "swap with itself", which is
    essential: without it, the last element could never end up
    back in its own original position, which would make some
    permutations impossible rather than merely unlikely.
    """
    if rng is None:
        rng = random.Random()

    for i in range(len(items) - 1, 0, -1):
        j = rng.randint(0, i)
        items[i], items[j] = items[j], items[i]


def shuffled(items: List[T], rng: random.Random | None = None) -> List[T]:
    """A non-mutating convenience wrapper: returns a new list
    containing a uniformly random permutation of `items`, leaving
    the original list untouched."""
    result = list(items)
    knuth_shuffle(result, rng)
    return result


def naive_shuffle(items: List[T], rng: random.Random | None = None) -> None:
    """A deliberately biased "naive" shuffle, included only for
    comparison in the tests and demo: swaps every position with a
    position chosen uniformly at random from the *entire* list,
    not just positions up to and including the current one. This
    is the single most common bug in hand-written shuffle
    implementations - it looks correct and passes casual testing,
    but it does not produce a uniform distribution over all n!
    permutations, because there are n^n possible sequences of
    random choices but n! is not evenly divisible into n^n for
    n > 2, so some permutations are systematically more likely
    than others.
    """
    if rng is None:
        rng = random.Random()

    n = len(items)
    for i in range(n):
        j = rng.randint(0, n - 1)
        items[i], items[j] = items[j], items[i]
