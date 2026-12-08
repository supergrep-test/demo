# demo

A tiny shopping-cart module used to try out SuperGrep's review on a pull request.

```python
from cart import total
total([{"price": 20.0, "qty": 3}], percent=25)  # -> 45.0
```

Run the tests with `python -m pytest`.
