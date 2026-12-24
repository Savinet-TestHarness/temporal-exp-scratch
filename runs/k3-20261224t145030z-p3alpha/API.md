# mathkit API

## mathkit.numbers

- `mean(values)`: arithmetic mean of a non-empty sequence.
- `clamp(x, lo, hi)`: return x limited to the closed range [lo, hi]; raises ValueError if lo > hi.
- `safe_divide(numerator, denominator, default=0)`: divide numerator by denominator, returning default if denominator is zero.
