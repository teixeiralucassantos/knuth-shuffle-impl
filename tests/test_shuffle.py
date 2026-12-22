import random
from collections import Counter
from math import factorial

from knuth_shuffle_impl import knuth_shuffle, naive_shuffle, shuffled


class TestBasicBehavior:
    def test_shuffling_preserves_the_multiset_of_elements(self):
        items = [1, 2, 3, 4, 5]
        original = items[:]
        knuth_shuffle(items, rng=random.Random(1))
        assert sorted(items) == sorted(original)

    def test_shuffled_does_not_mutate_the_original_list(self):
        original = [1, 2, 3, 4, 5]
        shuffled(original, rng=random.Random(1))
        assert original == [1, 2, 3, 4, 5]

    def test_shuffled_returns_a_new_list_with_the_same_elements(self):
        original = [1, 2, 3, 4, 5]
        result = shuffled(original, rng=random.Random(1))
        assert result is not original
        assert sorted(result) == sorted(original)

    def test_an_empty_list_shuffles_to_itself(self):
        assert shuffled([], rng=random.Random(1)) == []

    def test_a_single_element_list_shuffles_to_itself(self):
        assert shuffled([42], rng=random.Random(1)) == [42]


class TestUniformity:
    def test_every_permutation_of_a_small_list_is_roughly_equally_likely(self):
        """The core correctness property: across many trials, every
        one of the n! possible permutations of a small list should
        come up with roughly equal frequency - checked by shuffling
        a 4-element list 240,000 times and confirming no single
        permutation's observed frequency deviates far from the
        theoretical 1/24."""
        n = 4
        trials = 240_000
        counts = Counter()
        rng = random.Random(42)
        for _ in range(trials):
            items = list(range(n))
            knuth_shuffle(items, rng=rng)
            counts[tuple(items)] += 1

        assert len(counts) == factorial(n)
        expected = trials / factorial(n)
        for count in counts.values():
            assert abs(count - expected) / expected < 0.15

    def test_the_naive_shuffle_is_measurably_biased_by_comparison(self):
        """Confirms `naive_shuffle` (included deliberately as the
        common buggy approach) produces a noticeably more skewed
        distribution than `knuth_shuffle` on the exact same inputs
        and random source - demonstrating why the Fisher-Yates
        range restriction (swapping only within [0, i], not the
        whole list) matters, rather than just asserting it."""
        n = 4
        trials = 240_000
        expected = trials / factorial(n)

        knuth_counts = Counter()
        rng = random.Random(42)
        for _ in range(trials):
            items = list(range(n))
            knuth_shuffle(items, rng=rng)
            knuth_counts[tuple(items)] += 1

        naive_counts = Counter()
        rng = random.Random(42)
        for _ in range(trials):
            items = list(range(n))
            naive_shuffle(items, rng=rng)
            naive_counts[tuple(items)] += 1

        knuth_max_deviation = max(abs(c - expected) / expected for c in knuth_counts.values())
        naive_max_deviation = max(abs(c - expected) / expected for c in naive_counts.values())

        assert naive_max_deviation > knuth_max_deviation * 2
