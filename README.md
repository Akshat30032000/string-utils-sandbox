# string-utils

A tiny collection of string helper functions, written as a sandbox project for
practicing small, well-scoped pull requests.

## Functions

- `slugify(text)` — converts text into a URL-friendly slug.
- `truncate(text, length)` — shortens text to a max length, adding an ellipsis.
- `is_palindrome(text)` — checks whether text reads the same backwards.

## Running tests

```
python -m unittest discover tests
```
