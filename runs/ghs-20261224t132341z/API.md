# mathkit API

## mathkit.numbers

- `mean(values)`: arithmetic mean of a non-empty sequence.
- `variance(values)`: population variance of a non-empty sequence.
- `stdev(values)`: population standard deviation of a non-empty sequence.
- `clamp(x, lo, hi)`: return x limited to the closed range [lo, hi]; raise ValueError if lo > hi.
- `lerp(a, b, t)`: linear interpolation between a and b at parameter t.
- `cube(x)`: return the cube of x.
