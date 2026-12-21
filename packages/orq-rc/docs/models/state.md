# State

A failed sandbox cannot resume. You can read its command history and usage until deletion or expiry.

## Example Usage

```python
from orq_ai_sdk.models import State
value: State = "created"
```


## Values

- `"created"`
- `"starting"`
- `"running"`
- `"stopping"`
- `"suspended"`
- `"failed"`
- `"deleting"`
