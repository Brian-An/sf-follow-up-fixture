# sf-follow-up-fixture

Fixture repository for Software Factory's pull-request follow-up live run (#182).

## Usage

```python
from greeting import greet, initials

greet("Ada")  # "Hello, Ada!"
initials("Ada Lovelace")  # "AL"
```

`initials` splits words on whitespace and returns an empty string for empty or
whitespace-only input.
