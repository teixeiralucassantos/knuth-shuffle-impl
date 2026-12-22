# knuth-shuffle-impl

The Fisher-Yates/Knuth shuffle, built entirely from scratch:
produces a uniformly random permutation of a list in O(n) time and
O(1) extra space - every single one of the n! possible orderings is
equally likely, which is a much stronger guarantee than "looks
sufficiently mixed up."

## Decisions worth knowing

- **Each position i (from the last down to the second) swaps with
  a uniformly random position j chosen from [0, i], inclusive of
  i itself.** That inclusive range is the entire algorithm - it's
  what guarantees every permutation is reachable with equal
  probability. Restricting the random choice to only *earlier*
  positions (excluding i) is a common variant that actually breaks
  uniformity in a subtler way, and choosing from the *whole* list
  every time (ignoring the shrinking range entirely) is an even
  more common mistake, demonstrated directly below.
- **`naive_shuffle` is included on purpose, as a documented wrong
  answer, not a competing feature.** It swaps each position with a
  partner chosen from the entire list every time, rather than
  restricting the choice to the shrinking range Fisher-Yates uses.
  This is the single most common bug in hand-written shuffle
  implementations - it still produces a permutation and passes a
  quick "does this look shuffled?" glance, but it is measurably
  biased, confirmed directly in both the tests and the demo by
  comparing its output distribution against the correct algorithm's
  over 240,000 trials with the exact same random source.
- **Uniformity is checked statistically, not just "it returns a
  permutation."** A function that always reverses a list, or
  always performs the same fixed rotation, also returns a valid
  permutation every time - the property that actually matters here
  is that *every* permutation is equally likely, which can only be
  confirmed by running many trials and checking the resulting
  distribution.

## Usage

```python
from knuth_shuffle_impl import knuth_shuffle, shuffled

items = [1, 2, 3, 4, 5]
knuth_shuffle(items)   # shuffles in place
shuffled([1, 2, 3])    # returns a new shuffled list, original untouched
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a card-deck shuffling
scenario, confirming the non-mutating `shuffled` wrapper leaves the
original list untouched, a 240,000-trial uniformity check across
every one of a 4-element list's 24 possible permutations, and a
direct side-by-side comparison showing `naive_shuffle`'s bias is
more than double `knuth_shuffle`'s deviation from uniform on the
exact same trials.

- `test_every_permutation_of_a_small_list_is_roughly_equally_likely`
  and `test_the_naive_shuffle_is_measurably_biased_by_comparison`
  are the strongest available correctness checks - the second one
  especially, since it doesn't just assert the correct algorithm is
  "good enough," it demonstrates concretely what going wrong would
  actually look like.

## Known limitations

- The statistical uniformity checks use a generous tolerance (15%)
  to avoid flaky failures from ordinary sampling variance on a
  denominator of only 24 possible outcomes; they would need many
  more trials (or a smaller tolerance) to detect a very subtle bias.
- `naive_shuffle` is deliberately biased and is provided only for
  comparison in tests and demos - it should never be used for
  anything where fairness matters.
