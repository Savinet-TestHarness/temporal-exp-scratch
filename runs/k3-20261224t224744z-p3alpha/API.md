# mathkit API

## mathkit.numbers

- `mean(values)`: arithmetic mean of a non-empty sequence.

## mathkit.lists

- `flatten(nested)`: flatten a list of lists into a single list.
- `chunk(items, size)`: split items into fixed-size chunks; raises ValueError if size < 1.
- `deduplicate(items)`: remove duplicates while preserving order.
- `compact(items)`: remove None and empty values from a list.
- `first(items, default=None)`: return the first item in a list, or default if empty.
- `last(items, default=None)`: return the last item in a list, or default if empty.
